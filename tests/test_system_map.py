"""Registry-level system map tests."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import REPO_ROOT, lint_json, run_compile, run_linter


def make_registry(tmp_path: Path) -> tuple[Path, Path, Path]:
    a = tmp_path / "a" / "system.arch.yaml"
    b = tmp_path / "b" / "system.arch.yaml"
    a.parent.mkdir()
    b.parent.mkdir()
    a.write_text(
        """schema_version: "1.0"
system:
  id: SYS-A
  name: Alpha
  containers:
    - id: SYS-A.CNT-API
      name: API
      type: service
      status: planned
  relationships:
    - id: REL-API-INVOICE-01
      source: SYS-A.CNT-API
      target: SYS-B.CNT-INVOICE
      label: Request invoice
      status: planned
""",
        encoding="utf-8",
    )
    b.write_text(
        """schema_version: "1.0"
system:
  id: SYS-B
  name: Beta
  containers:
    - id: SYS-B.CNT-INVOICE
      name: Invoice
      type: service
      status: planned
""",
        encoding="utf-8",
    )
    registry = tmp_path / "d4.registry.yaml"
    registry.write_text(
        yaml.safe_dump(
            {
                "registry_version": "1.0",
                "systems": [
                    {"id": "SYS-A", "sidecar": "a/system.arch.yaml"},
                    {"id": "SYS-B", "sidecar": "b/system.arch.yaml"},
                ],
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    return a, b, registry


def test_system_map_renders_cross_system_edges(tmp_path: Path) -> None:
    _, _, registry = make_registry(tmp_path)
    out = tmp_path / "system-map.mmd"
    result = run_compile(
        "system-map", "--registry", str(registry), "--target", "mermaid",
        "--out", str(out),
    )
    assert result.returncode == 0, result.stderr
    text = out.read_text(encoding="utf-8")
    assert "registry-sha256=" in text.splitlines()[0]
    assert "systems=2" in text.splitlines()[0]
    assert "edges=1" in text.splitlines()[0]
    assert "target=system-map" in text.splitlines()[0]
    assert "[SYS-A] Alpha" in text
    assert "[SYS-B] Beta" in text
    assert "SYS-A/REL-API-INVOICE-01" in text
    assert "Request invoice" in text


def test_system_map_is_deterministic(tmp_path: Path) -> None:
    _, _, registry = make_registry(tmp_path)
    first = tmp_path / "a.mmd"
    second = tmp_path / "b.mmd"
    for out in (first, second):
        result = run_compile(
            "system-map", "--registry", str(registry), "--target", "mermaid",
            "--out", str(out),
        )
        assert result.returncode == 0, result.stderr
    assert first.read_bytes() == second.read_bytes()


def compile_map(tmp_path: Path, registry: Path) -> Path:
    out = tmp_path / "system-map.mmd"
    result = run_compile(
        "system-map", "--registry", str(registry), "--target", "mermaid",
        "--out", str(out),
    )
    assert result.returncode == 0, result.stderr
    return out


def lint_map(tmp_path: Path, registry: Path, system_map: Path):
    a = tmp_path / "a" / "system.arch.yaml"
    b = tmp_path / "b" / "system.arch.yaml"
    return run_linter(
        "--arch", str(a), "--arch", str(b),
        "--registry", str(registry),
        "--system-map", str(system_map),
        "--json",
    )


def test_linter_accepts_matching_system_map(tmp_path: Path) -> None:
    _, _, registry = make_registry(tmp_path)
    system_map = compile_map(tmp_path, registry)
    result = lint_map(tmp_path, registry, system_map)
    assert result.returncode == 0, result.stdout + result.stderr
    assert lint_json(result)["summary"]["errors"] == 0


def test_linter_rejects_missing_system_map_edge(tmp_path: Path) -> None:
    _, _, registry = make_registry(tmp_path)
    system_map = compile_map(tmp_path, registry)
    text = system_map.read_text(encoding="utf-8")
    text = "\n".join(
        line for line in text.splitlines()
        if "SYS-A/REL-API-INVOICE-01" not in line
    ) + "\n"
    system_map.write_text(text, encoding="utf-8")
    result = lint_map(tmp_path, registry, system_map)
    assert result.returncode == 1
    assert "D4-L041" in [d["code"] for d in lint_json(result)["diagnostics"]]


def test_system_map_scale(tmp_path: Path) -> None:
    systems = []
    for index in range(20):
        name = f"s{index}"
        root = tmp_path / name
        root.mkdir()
        target = (
            f"SYS-S{index + 1}.CNT-N" if index < 19 else None
        )
        text = (
            'schema_version: "1.0"\n'
            "system:\n"
            f"  id: SYS-S{index}\n"
            f"  name: System {index}\n"
            "  containers:\n"
            f"    - id: SYS-S{index}.CNT-N\n"
            "      name: Node\n"
            "      type: service\n"
            "      status: planned\n"
        )
        if target:
            text += (
                "  relationships:\n"
                f"    - id: REL-N-N-01\n"
                f"      source: SYS-S{index}.CNT-N\n"
                f"      target: {target}\n"
                "      label: Call\n"
                "      status: planned\n"
            )
        (root / "system.arch.yaml").write_text(text, encoding="utf-8")
        systems.append({"id": f"SYS-S{index}", "sidecar": f"{name}/system.arch.yaml"})
    registry = tmp_path / "d4.registry.yaml"
    registry.write_text(
        yaml.safe_dump(
            {"registry_version": "1.0", "systems": systems},
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    out = tmp_path / "map.mmd"
    result = run_compile(
        "system-map", "--registry", str(registry), "--target", "mermaid",
        "--out", str(out),
    )
    assert result.returncode == 0, result.stderr
    text = out.read_text(encoding="utf-8")
    assert "systems=20" in text.splitlines()[0]
    assert "edges=19" in text.splitlines()[0]


def test_committed_system_map_golden(tmp_path: Path) -> None:
    fixture = REPO_ROOT / "tests" / "fixtures" / "system-map"
    out = tmp_path / "system-map.mmd"
    result = run_compile(
        "system-map", "--registry", str(fixture / "d4.registry.yaml"),
        "--target", "mermaid", "--out", str(out),
    )
    assert result.returncode == 0, result.stderr
    assert out.read_text(encoding="utf-8") == (
        fixture / "expected" / "system-map.mmd"
    ).read_text(encoding="utf-8")


def test_cross_system_audit_warns_and_can_fail(tmp_path: Path) -> None:
    a, _, registry = make_registry(tmp_path)
    changed = tmp_path / "changed.txt"
    changed.write_text(str(a) + "\n", encoding="utf-8")
    args = [
        "--arch", str(a), "--arch", str(tmp_path / "b" / "system.arch.yaml"),
        "--registry", str(registry), "--changed-files", str(changed), "--json",
    ]
    warned = run_linter(*args)
    assert warned.returncode == 0, warned.stdout + warned.stderr
    assert "D4-L055" in [d["code"] for d in lint_json(warned)["diagnostics"]]

    failed = run_linter(*args, "--fail-on-boundary")
    assert failed.returncode == 1
    assert "D4-L056" in [d["code"] for d in lint_json(failed)["diagnostics"]]

    approved = run_linter(
        *args, "--fail-on-boundary",
        env={"D4_PR_LABELS": "security-reviewed"},
    )
    assert approved.returncode == 0, approved.stdout + approved.stderr
    assert "D4-L055" in [d["code"] for d in lint_json(approved)["diagnostics"]]


def test_linter_rejects_stale_registry_hash(tmp_path: Path) -> None:
    _, _, registry = make_registry(tmp_path)
    system_map = compile_map(tmp_path, registry)
    text = system_map.read_text(encoding="utf-8")
    lines = text.splitlines()
    lines[0] = lines[0].replace("registry-sha256=", "registry-sha256=0", 1)
    system_map.write_text("\n".join(lines) + "\n", encoding="utf-8")
    result = lint_map(tmp_path, registry, system_map)
    assert result.returncode == 1
    assert "D4-L020" in [d["code"] for d in lint_json(result)["diagnostics"]]
