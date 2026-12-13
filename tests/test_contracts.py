"""Contract reference validation tests (v1.4)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import EXAMPLE, REPO_ROOT, run_tool

CONTRACTS = EXAMPLE / "d4.contracts.yaml"
ARCH = EXAMPLE / "system.arch.yaml"


def write_contracts(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "d4.contracts.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def validate(contracts: Path, *args: str):
    return run_tool(
        "d4_contracts.py", "validate", "--contracts", str(contracts),
        *args, "--json",
    )


def test_payment_contracts_validate() -> None:
    result = validate(CONTRACTS, "--arch", str(ARCH))
    assert result.returncode == 0, result.stdout + result.stderr
    payload = yaml.safe_load(result.stdout)
    assert payload["status"] == "ok"
    assert payload["contracts"] == 5


def test_missing_contract_file_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(CONTRACTS.read_text(encoding="utf-8"))
    data["contracts"][0]["path"] = "contracts/missing.openapi.yaml"
    path = write_contracts(tmp_path, data)
    result = validate(path, "--arch", str(ARCH))
    assert result.returncode == 1
    assert "D4-G011" in result.stdout


def test_unknown_applies_to_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(CONTRACTS.read_text(encoding="utf-8"))
    data["contracts"][0]["applies_to"] = ["SYS-PAY.CNT-NOPE"]
    path = write_contracts(tmp_path, data)
    result = validate(path, "--arch", str(ARCH))
    assert result.returncode == 1
    assert "D4-G012" in result.stdout


def test_duplicate_contract_id_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(CONTRACTS.read_text(encoding="utf-8"))
    data["contracts"].append(dict(data["contracts"][0]))
    path = write_contracts(tmp_path, data)
    result = validate(path, "--arch", str(ARCH))
    assert result.returncode == 2
    assert "duplicate contract id" in result.stderr


def test_external_uri_is_accepted_without_fetching() -> None:
    result = validate(CONTRACTS, "--arch", str(ARCH))
    assert result.returncode == 0
    assert "CONTRACT-STRIPE-API" in CONTRACTS.read_text(encoding="utf-8")
