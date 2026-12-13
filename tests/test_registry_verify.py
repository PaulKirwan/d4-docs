"""Registry verification tests (v1.4)."""

from __future__ import annotations

import shutil
from pathlib import Path

import yaml

from conftest import REPO_ROOT, run_tool

FIXTURE = REPO_ROOT / "tests" / "fixtures" / "system-map"


def copy_fixture(tmp_path: Path) -> Path:
    target = tmp_path / "registry"
    shutil.copytree(FIXTURE, target)
    return target


def verify(registry: Path):
    return run_tool(
        "d4_registry_verify.py", "--registry", str(registry), "--json",
    )


def test_fixture_registry_passes() -> None:
    result = verify(FIXTURE / "d4.registry.yaml")
    assert result.returncode == 0, result.stdout + result.stderr
    payload = yaml.safe_load(result.stdout)
    assert payload["status"] == "ok"
    assert len(payload["systems"]) == 2


def test_mismatched_system_id_fails(tmp_path: Path) -> None:
    target = copy_fixture(tmp_path)
    registry_path = target / "d4.registry.yaml"
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
    data["systems"][0]["id"] = "SYS-C"
    registry_path.write_text(yaml.safe_dump(data, sort_keys=False),
                             encoding="utf-8")
    result = verify(registry_path)
    assert result.returncode == 1
    assert "D4-G040" in result.stdout


def test_unregistered_cross_system_fails(tmp_path: Path) -> None:
    target = copy_fixture(tmp_path)
    registry_path = target / "d4.registry.yaml"
    data = yaml.safe_load(registry_path.read_text(encoding="utf-8"))
    data["systems"] = [entry for entry in data["systems"]
                       if entry["id"] == "SYS-A"]
    registry_path.write_text(yaml.safe_dump(data, sort_keys=False),
                             encoding="utf-8")
    result = verify(registry_path)
    assert result.returncode == 1
    assert "D4-G042" in result.stdout


def test_unresolved_cross_system_target_fails(tmp_path: Path) -> None:
    target = copy_fixture(tmp_path)
    sidecar = target / "a" / "system.arch.yaml"
    data = yaml.safe_load(sidecar.read_text(encoding="utf-8"))
    data["system"]["relationships"][0]["target"] = "SYS-B.CNT-NOPE"
    sidecar.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    result = verify(target / "d4.registry.yaml")
    assert result.returncode == 1
    assert "D4-G042" in result.stdout
