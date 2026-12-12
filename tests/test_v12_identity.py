"""v1.2 Phase 1: system-scoped EXT/PER identity and qualified annotations."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import lint_json, run_linter

SIDECAR = """schema_version: "1.0"
system:
  id: {system}
  name: {system}
  containers:
    - id: {system}.CNT-APP
      name: App
      type: service
  externals:
    - id: EXT-SHARED
      name: Shared External
      type: external_system
  relationships:
    - id: REL-APP-SHARED-01
      source: {system}.CNT-APP
      target: EXT-SHARED
      label: Call
"""


def write_project(tmp_path: Path, per_sidecar_roots: bool = True) -> tuple[Path, Path]:
    for system, name in (("SYS-A", "a"), ("SYS-B", "b")):
        root = tmp_path / name
        root.mkdir()
        (root / "system.arch.yaml").write_text(
            SIDECAR.format(system=system), encoding="utf-8"
        )
        src = root / "src"
        src.mkdir()
        (src / "app.go").write_text(
            f"// @arch-id: {system}.CNT-APP\n"
            "// @arch-id: EXT-SHARED\n"
            "// @arch-rel: REL-APP-SHARED-01\n",
            encoding="utf-8",
        )
        tests = root / "tests"
        tests.mkdir()
        (tests / "test_flow.py").write_text(
            "def Test_REL_APP_SHARED_01_flow():\n    pass\n",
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
    config_data = {"config_version": "1.0"}
    if per_sidecar_roots:
        config_data["sidecars"] = [
            {
                "path": "a/system.arch.yaml",
                "src": ["a/src"],
                "tests": ["a/tests"],
            },
            {
                "path": "b/system.arch.yaml",
                "src": ["b/src"],
                "tests": ["b/tests"],
            },
        ]
    else:
        shared = tmp_path / "src"
        shared.mkdir()
        config_data["src"] = ["src"]
        config_data["tests"] = ["tests"]
    config = tmp_path / "d4.config.yaml"
    config.write_text(
        yaml.safe_dump(config_data, sort_keys=False), encoding="utf-8"
    )
    return registry, config


def lint_pair(registry: Path, config: Path):
    return run_linter(
        "--arch", str(registry.parent / "a" / "system.arch.yaml"),
        "--arch", str(registry.parent / "b" / "system.arch.yaml"),
        "--registry", str(registry),
        "--config", str(config),
        "--json",
    )


def test_shared_ext_and_rel_ids_across_systems_are_allowed(tmp_path: Path) -> None:
    registry, config = write_project(tmp_path)
    result = lint_pair(registry, config)
    assert result.returncode == 0, result.stdout + result.stderr
    payload = lint_json(result)
    codes = [d["code"] for d in payload["diagnostics"]]
    assert "D4-L001" not in codes
    assert "D4-L054" not in codes


def test_ambiguous_short_annotation_requires_qualification(tmp_path: Path) -> None:
    registry, config = write_project(tmp_path, per_sidecar_roots=False)
    shared_src = tmp_path / "src"
    (shared_src / "shared.go").write_text(
        "// @arch-id: EXT-SHARED\n", encoding="utf-8"
    )
    # Make the main entities planned so only the ambiguous annotation is active.
    for name in ("a", "b"):
        sidecar = tmp_path / name / "system.arch.yaml"
        data = yaml.safe_load(sidecar.read_text(encoding="utf-8"))
        data["system"]["containers"][0]["status"] = "planned"
        data["system"]["relationships"][0]["status"] = "planned"
        sidecar.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")

    result = lint_pair(registry, config)
    assert result.returncode == 1
    assert "D4-L054" in [d["code"] for d in lint_json(result)["diagnostics"]]


def test_qualified_annotation_resolves_shared_external(tmp_path: Path) -> None:
    registry, config = write_project(tmp_path, per_sidecar_roots=False)
    shared_src = tmp_path / "src"
    (shared_src / "shared.go").write_text(
        "// @arch-id: SYS-A/EXT-SHARED\n", encoding="utf-8"
    )
    for name in ("a", "b"):
        sidecar = tmp_path / name / "system.arch.yaml"
        data = yaml.safe_load(sidecar.read_text(encoding="utf-8"))
        data["system"]["containers"][0]["status"] = "planned"
        data["system"]["relationships"][0]["status"] = "planned"
        sidecar.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")

    result = lint_pair(registry, config)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "D4-L054" not in [d["code"] for d in lint_json(result)["diagnostics"]]


def test_test_names_resolve_through_sidecar_test_roots(tmp_path: Path) -> None:
    registry, config = write_project(tmp_path)
    result = lint_pair(registry, config)
    payload = lint_json(result)
    assert payload["summary"]["errors"] == 0
