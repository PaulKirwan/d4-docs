"""Annotation-aware scan tests (v1.5)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import EXAMPLE, run_tool


def write_model(tmp_path: Path, with_relationship: bool = False) -> Path:
    containers = [
        {"id": "SYS-SCAN.CNT-API", "name": "API", "type": "service",
         "status": "active"},
    ]
    relationships = []
    if with_relationship:
        containers.append({
            "id": "SYS-SCAN.CNT-DB", "name": "DB", "type": "database",
            "status": "active",
        })
        relationships.append({
            "id": "REL-API-DB-01", "source": "SYS-SCAN.CNT-API",
            "target": "SYS-SCAN.CNT-DB", "label": "Read", "status": "active",
        })
    model = {
        "schema_version": "1.0",
        "system": {
            "id": "SYS-SCAN",
            "name": "Scan Test",
            "containers": containers,
            "relationships": relationships,
        },
    }
    path = tmp_path / "system.arch.yaml"
    path.write_text(yaml.safe_dump(model, sort_keys=False), encoding="utf-8")
    return path


def scan(arch: Path, src: Path, *args: str):
    return run_tool(
        "d4_scan.py", "--arch", str(arch), "--src", str(src), *args,
        "--json",
    )


def test_payment_scan_is_clean_for_coverage() -> None:
    result = run_tool(
        "d4_scan.py", "--arch", str(EXAMPLE / "system.arch.yaml"),
        "--src", str(EXAMPLE / "src"), "--tests", str(EXAMPLE / "tests"),
        "--iac", str(EXAMPLE / "iac"), "--json",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    payload = yaml.safe_load(result.stdout)
    assert payload["missing"] == {"nodes": [], "relationships": []}
    assert payload["ghost"] == {"nodes": [], "relationships": []}
    assert payload["iac"]["linked"] >= 1


def test_missing_annotation_fails(tmp_path: Path) -> None:
    arch = write_model(tmp_path, with_relationship=True)
    src = tmp_path / "src"
    src.mkdir()
    (src / "api.go").write_text("// no annotation\n", encoding="utf-8")
    result = scan(arch, src)
    assert result.returncode == 1
    assert "D4-G050" in result.stdout
    assert "SYS-SCAN.CNT-API" in result.stdout


def test_ghost_annotation_fails(tmp_path: Path) -> None:
    arch = write_model(tmp_path)
    src = tmp_path / "src"
    src.mkdir()
    (src / "ghost.go").write_text(
        "// @arch-id: SYS-SCAN.CNT-NOPE\n", encoding="utf-8")
    result = scan(arch, src)
    assert result.returncode == 1
    assert "D4-G053" in result.stdout


def test_scan_is_deterministic(tmp_path: Path) -> None:
    arch = write_model(tmp_path, with_relationship=True)
    src = tmp_path / "src"
    src.mkdir()
    (src / "api.go").write_text(
        "// @arch-id: SYS-SCAN.CNT-API\n"
        "// @arch-id: SYS-SCAN.CNT-DB\n"
        "// @arch-rel: REL-API-DB-01\n", encoding="utf-8")
    first = scan(arch, src)
    second = scan(arch, src)
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout


def test_scan_evidence_record_validates(tmp_path: Path) -> None:
    arch = write_model(tmp_path)
    src = tmp_path / "src"
    src.mkdir()
    (src / "api.go").write_text(
        "// @arch-id: SYS-SCAN.CNT-API\n", encoding="utf-8")
    report = tmp_path / "scan.json"
    evidence = tmp_path / "scan.evidence.yaml"
    result = run_tool(
        "d4_scan.py", "--arch", str(arch), "--src", str(src),
        "--evidence-out", str(evidence), "--evidence-id", "EVD-SCAN-01",
        "--report-out", str(report), "--json",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    validated = run_tool(
        "d4_evidence.py", "validate", "--evidence", str(evidence),
        "--arch", str(arch), "--json",
    )
    assert validated.returncode == 0, validated.stdout + validated.stderr
