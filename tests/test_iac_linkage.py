"""Basic IaC linkage tests (v1.5)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import run_tool


def write_project(tmp_path: Path) -> tuple[Path, Path, Path]:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(yaml.safe_dump({
        "schema_version": "1.0",
        "system": {
            "id": "SYS-IAC",
            "name": "IAC Test",
            "containers": [
                {"id": "SYS-IAC.CNT-API", "name": "API", "type": "service",
                 "status": "active"},
                {"id": "SYS-IAC.CNT-WORKER", "name": "Worker",
                 "type": "service", "status": "active"},
                {"id": "SYS-IAC.CNT-UNLINKED", "name": "Unlinked",
                 "type": "service", "status": "active"},
            ],
        },
    }, sort_keys=False), encoding="utf-8")
    src = tmp_path / "src"
    src.mkdir()
    (src / "ids.go").write_text(
        "// @arch-id: SYS-IAC.CNT-API\n"
        "// @arch-id: SYS-IAC.CNT-WORKER\n"
        "// @arch-id: SYS-IAC.CNT-UNLINKED\n",
        encoding="utf-8",
    )
    iac = tmp_path / "iac"
    iac.mkdir()
    (iac / "k8s.yaml").write_text(
        "metadata:\n  labels:\n    d4.io/arch-id: SYS-IAC.CNT-WORKER\n",
        encoding="utf-8",
    )
    (iac / "compose.yaml").write_text(
        "services:\n  api:\n    labels:\n"
        "      d4.arch-id: SYS-IAC.CNT-API\n",
        encoding="utf-8",
    )
    return arch, src, iac


def test_iac_patterns_are_linked(tmp_path: Path) -> None:
    arch, src, iac = write_project(tmp_path)
    result = run_tool(
        "d4_scan.py", "--arch", str(arch), "--src", str(src),
        "--iac", str(iac), "--json",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    payload = yaml.safe_load(result.stdout)
    assert payload["iac"]["linked"] == 2
    assert payload["iac"]["unlinked"] == ["SYS-IAC.CNT-UNLINKED"]


def test_strict_iac_fails_on_unlinked(tmp_path: Path) -> None:
    arch, src, iac = write_project(tmp_path)
    result = run_tool(
        "d4_scan.py", "--arch", str(arch), "--src", str(src),
        "--iac", str(iac), "--strict-iac", "--json",
    )
    assert result.returncode == 1
    assert "D4-G054" in result.stdout
