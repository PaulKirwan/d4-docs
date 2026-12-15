"""Drift detection tests (v1.7)."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from conftest import EXAMPLE, EXAMPLE_ARCH, run_d4, run_tool

RUNTIME = EXAMPLE / "runtime.yaml"
CONTRACTS = EXAMPLE / "d4.contracts.yaml"
NOW = "2026-12-15T23:00:00Z"


def load_example() -> dict:
    return yaml.safe_load(RUNTIME.read_text(encoding="utf-8"))


def write_runtime(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "runtime.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def drift(path: Path, *args: str):
    return run_tool(
        "d4_drift.py", "--runtime", str(path), "--arch", str(EXAMPLE_ARCH),
        "--contracts", str(CONTRACTS), "--now", NOW, *args, "--json",
    )


def test_clean_snapshot_passes() -> None:
    result = drift(RUNTIME)
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["status"] == "ok"
    assert payload["findings"] == []
    assert payload["declared"]["components"] == 5
    assert payload["observed"]["components"] == 5


def test_umbrella_drift_delegates() -> None:
    result = run_d4(
        "drift", "--runtime", str(RUNTIME), "--arch", str(EXAMPLE_ARCH),
        "--contracts", str(CONTRACTS), "--now", NOW, "--json")
    assert result.returncode == 0, result.stdout + result.stderr


def test_missing_component_is_reported(tmp_path: Path) -> None:
    data = load_example()
    data["components"] = [
        component for component in data["components"]
        if component["id"] != "SYS-PAY.CNT-API.CMP-ROUTER"
    ]
    result = drift(write_runtime(tmp_path, data))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G105"
               for finding in payload["findings"])


def test_undeclared_component_is_reported(tmp_path: Path) -> None:
    data = load_example()
    data["components"].append({
        "id": "SYS-PAY.CNT-API.CMP-GHOST",
        "status": "stopped",
        "instances": 0,
    })
    result = drift(write_runtime(tmp_path, data))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G106"
               for finding in payload["findings"])


def test_status_drift_is_reported(tmp_path: Path) -> None:
    data = load_example()
    data["components"].append({
        "id": "SYS-PAY.CNT-API.CMP-WEBHOOK",
        "status": "running",
        "instances": 1,
        "technology": "Go",
    })
    result = drift(write_runtime(tmp_path, data))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G107"
               for finding in payload["findings"])


def test_technology_drift_is_reported(tmp_path: Path) -> None:
    data = load_example()
    for component in data["components"]:
        if component["id"] == "SYS-PAY.CNT-API.CMP-ROUTER":
            component["technology"] = "Rust"
    result = drift(write_runtime(tmp_path, data))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G108"
               for finding in payload["findings"])


def test_missing_dependency_is_reported(tmp_path: Path) -> None:
    data = load_example()
    data["dependencies"] = [
        dependency for dependency in data["dependencies"]
        if not (dependency["source"] == "SYS-PAY.CNT-API.CMP-ROUTER"
                and dependency["target"] == "SYS-PAY.CNT-LEDGER")
    ]
    result = drift(write_runtime(tmp_path, data))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G109"
               for finding in payload["findings"])


def test_undeclared_dependency_is_reported(tmp_path: Path) -> None:
    data = load_example()
    data["dependencies"].append({
        "source": "SYS-PAY.CNT-API.CMP-ROUTER",
        "target": "SYS-PAY.CNT-CACHE",
        "protocol": "Redis / TLS",
    })
    result = drift(write_runtime(tmp_path, data))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G110"
               for finding in payload["findings"])


def test_contract_version_drift_is_reported(tmp_path: Path) -> None:
    data = load_example()
    for contract in data["contracts"]:
        if contract["id"] == "CONTRACT-PAYMENTS-OPENAPI":
            contract["version"] = "9.9.9"
    result = drift(write_runtime(tmp_path, data))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G111"
               for finding in payload["findings"])


def test_unindexed_contract_is_reported(tmp_path: Path) -> None:
    data = load_example()
    data["contracts"].append({"id": "CONTRACT-NOPE", "version": "1.0.0"})
    result = drift(write_runtime(tmp_path, data))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G112"
               for finding in payload["findings"])


def test_stale_snapshot_is_reported() -> None:
    result = drift(RUNTIME, "--now", "2026-12-17T00:00:00Z")
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["status"] == "drift"
    stale = [finding for finding in payload["findings"]
             if finding["code"] == "D4-G104"]
    assert stale
    assert stale[0]["severity"] == "warning"


def test_drift_json_is_stable() -> None:
    first = drift(RUNTIME)
    second = drift(RUNTIME)
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout


def test_drift_without_arch_exits_2() -> None:
    result = run_tool(
        "d4_drift.py", "--runtime", str(RUNTIME), "--json")
    assert result.returncode == 2
    assert "D4-G113" in result.stderr
