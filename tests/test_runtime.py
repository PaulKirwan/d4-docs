"""Runtime snapshot validation tests (v1.7)."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from conftest import EXAMPLE, EXAMPLE_ARCH, run_d4, run_tool

RUNTIME = EXAMPLE / "runtime.yaml"
CONTRACTS = EXAMPLE / "d4.contracts.yaml"
NOW = "2026-12-15T23:00:00Z"


def write_runtime(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "runtime.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def load_example() -> dict:
    return yaml.safe_load(RUNTIME.read_text(encoding="utf-8"))


def validate(path: Path, *args: str):
    return run_tool(
        "d4_runtime.py", "validate", "--runtime", str(path), *args, "--json")


def test_payment_runtime_validates() -> None:
    result = validate(
        RUNTIME, "--arch", str(EXAMPLE_ARCH),
        "--contracts", str(CONTRACTS), "--now", NOW)
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["status"] == "ok"
    assert payload["components"] == 5
    assert payload["dependencies"] == 4
    assert payload["contracts"] == 5
    assert payload["summary"] == {"errors": 0, "warnings": 0}


def test_runtime_list_reports_components() -> None:
    result = run_tool(
        "d4_runtime.py", "list", "--runtime", str(RUNTIME), "--json")
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    ids = [item["id"] for item in payload["components"]]
    assert "SYS-PAY.CNT-API.CMP-ROUTER" in ids


def test_umbrella_runtime_delegates() -> None:
    result = run_d4(
        "runtime", "validate", "--runtime", str(RUNTIME),
        "--arch", str(EXAMPLE_ARCH), "--contracts", str(CONTRACTS),
        "--now", NOW, "--json")
    assert result.returncode == 0, result.stdout + result.stderr


def test_duplicate_component_id_fails(tmp_path: Path) -> None:
    data = load_example()
    data["components"].append(dict(data["components"][0]))
    result = validate(write_runtime(tmp_path, data))
    assert result.returncode == 2
    assert "duplicate runtime component" in result.stderr


def test_unknown_component_fails_with_arch(tmp_path: Path) -> None:
    data = load_example()
    data["components"].append({
        "id": "SYS-PAY.CNT-API.CMP-GHOST",
        "status": "stopped",
        "instances": 0,
    })
    result = validate(write_runtime(tmp_path, data), "--arch", str(EXAMPLE_ARCH))
    assert result.returncode == 1
    assert "D4-G101" in result.stdout


def test_unknown_contract_fails_with_contracts(tmp_path: Path) -> None:
    data = load_example()
    data["contracts"].append({"id": "CONTRACT-UNKNOWN", "version": "1.0.0"})
    result = validate(
        write_runtime(tmp_path, data), "--contracts", str(CONTRACTS))
    assert result.returncode == 1
    assert "D4-G102" in result.stdout


def test_invalid_timestamp_fails(tmp_path: Path) -> None:
    data = load_example()
    data["collected_at"] = "not-a-timestamp"
    result = validate(write_runtime(tmp_path, data))
    assert result.returncode == 1
    assert "D4-G103" in result.stdout


def test_unknown_keys_fail(tmp_path: Path) -> None:
    data = load_example()
    data["unexpected"] = True
    result = validate(write_runtime(tmp_path, data))
    assert result.returncode == 2
    assert "D4-G100" in result.stderr


def test_stale_snapshot_warns_and_strict_fails() -> None:
    stale_now = "2026-12-17T00:00:00Z"
    result = validate(
        RUNTIME, "--max-age-hours", "24", "--now", stale_now)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "D4-G104" in result.stdout
    strict = validate(
        RUNTIME, "--max-age-hours", "24", "--now", stale_now, "--strict")
    assert strict.returncode == 1
    assert "D4-G104" in strict.stdout
