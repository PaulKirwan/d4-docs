"""Semantic diff tests (v1.4)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import EXAMPLE, run_tool

ARCH = EXAMPLE / "system.arch.yaml"


def write_model(tmp_path: Path, model: dict, name: str = "system.arch.yaml") -> Path:
    path = tmp_path / name
    path.write_text(yaml.safe_dump(model, sort_keys=False), encoding="utf-8")
    return path


def diff(before: Path, after: Path, *args: str):
    return run_tool(
        "d4_diff.py", "--before", str(before), "--after", str(after),
        *args,
    )


def test_unchanged_model_is_clean() -> None:
    result = diff(ARCH, ARCH)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "changed: 0" in result.stdout


def test_status_change_is_reported(tmp_path: Path) -> None:
    data = yaml.safe_load(ARCH.read_text(encoding="utf-8"))
    for container in data["system"]["containers"]:
        if container["id"] == "SYS-PAY.CNT-API":
            container["status"] = "deprecated"
    after = write_model(tmp_path, data)
    result = diff(ARCH, after, "--json")
    assert result.returncode == 1, result.stdout + result.stderr
    payload = yaml.safe_load(result.stdout)
    assert payload["summary"]["changed"] == 1
    change = payload["changes"][0]
    assert change["id"] == "SYS-PAY.CNT-API"
    assert change["fields"]["status"]["after"] == "deprecated"


def test_added_container_is_reported(tmp_path: Path) -> None:
    data = yaml.safe_load(ARCH.read_text(encoding="utf-8"))
    data["system"]["containers"].append({
        "id": "SYS-PAY.CNT-NEW",
        "name": "New",
        "type": "service",
        "status": "planned",
    })
    after = write_model(tmp_path, data)
    result = diff(ARCH, after, "--json")
    assert result.returncode == 1
    payload = yaml.safe_load(result.stdout)
    assert payload["summary"]["added"] == 1
    assert payload["changes"][0]["id"] == "SYS-PAY.CNT-NEW"


def test_removed_relationship_is_reported(tmp_path: Path) -> None:
    data = yaml.safe_load(ARCH.read_text(encoding="utf-8"))
    data["system"]["relationships"].pop()
    after = write_model(tmp_path, data)
    result = diff(ARCH, after, "--json")
    assert result.returncode == 1
    payload = yaml.safe_load(result.stdout)
    assert payload["summary"]["removed"] == 1


def test_json_output_is_stable(tmp_path: Path) -> None:
    data = yaml.safe_load(ARCH.read_text(encoding="utf-8"))
    data["system"]["name"] = "Changed"
    after = write_model(tmp_path, data)
    first = diff(ARCH, after, "--json")
    second = diff(ARCH, after, "--json")
    assert first.returncode == second.returncode == 1
    assert first.stdout == second.stdout


def test_invalid_sidecar_exits_2(tmp_path: Path) -> None:
    broken = tmp_path / "broken.arch.yaml"
    broken.write_text("schema_version: '1.0'\nsystem: {}\n", encoding="utf-8")
    result = diff(ARCH, broken)
    assert result.returncode == 2
