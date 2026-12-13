"""Engineering Work Package validation tests (v1.4)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import EXAMPLE, run_tool

EWP = EXAMPLE / "payment.ewp.yaml"
ARCH = EXAMPLE / "system.arch.yaml"
CONTRACTS = EXAMPLE / "d4.contracts.yaml"
EVIDENCE = EXAMPLE / "payment.evidence.yaml"


def write_ewp(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "payment.ewp.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def write_evidence(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "payment.evidence.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def validate(ewp: Path, *args: str):
    return run_tool(
        "d4_ewp.py", "validate", "--ewp", str(ewp), *args, "--json",
    )


def test_payment_ewp_validates() -> None:
    result = validate(
        EWP, "--arch", str(ARCH), "--contracts", str(CONTRACTS),
    )
    assert result.returncode == 0, result.stdout + result.stderr
    payload = yaml.safe_load(result.stdout)
    assert payload["status"] == "ok"
    assert payload["packages"] == 1


def test_missing_architecture_reference_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(EWP.read_text(encoding="utf-8"))
    data["packages"][0]["architecture"]["containers"] = ["SYS-PAY.CNT-NOPE"]
    path = write_ewp(tmp_path, data)
    result = validate(path, "--arch", str(ARCH), "--contracts", str(CONTRACTS))
    assert result.returncode == 1
    assert "D4-G004" in result.stdout


def test_missing_contract_reference_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(EWP.read_text(encoding="utf-8"))
    data["packages"][0]["contracts"] = ["CONTRACT-NOPE"]
    path = write_ewp(tmp_path, data)
    result = validate(path, "--arch", str(ARCH), "--contracts", str(CONTRACTS))
    assert result.returncode == 1
    assert "D4-G005" in result.stdout


def test_approved_requires_acceptance_criteria(tmp_path: Path) -> None:
    data = yaml.safe_load(EWP.read_text(encoding="utf-8"))
    data["packages"][0]["acceptance_criteria"] = []
    path = write_ewp(tmp_path, data)
    result = validate(path, "--arch", str(ARCH), "--contracts", str(CONTRACTS))
    assert result.returncode == 1
    assert "D4-G003" in result.stdout


def test_rejected_requires_reason(tmp_path: Path) -> None:
    data = yaml.safe_load(EWP.read_text(encoding="utf-8"))
    data["packages"][0]["status"] = "rejected"
    data["packages"][0].pop("rejection_reason", None)
    path = write_ewp(tmp_path, data)
    result = validate(path, "--arch", str(ARCH), "--contracts", str(CONTRACTS))
    assert result.returncode == 2
    assert "rejection_reason" in result.stderr


def test_completed_requires_passing_evidence(tmp_path: Path) -> None:
    data = yaml.safe_load(EWP.read_text(encoding="utf-8"))
    data["packages"][0]["status"] = "completed"
    path = write_ewp(tmp_path, data)
    result = validate(
        path, "--arch", str(ARCH), "--contracts", str(CONTRACTS),
        "--evidence", str(EVIDENCE),
    )
    assert result.returncode == 0, result.stdout + result.stderr

    evidence_data = yaml.safe_load(EVIDENCE.read_text(encoding="utf-8"))
    evidence_data["records"][0]["status"] = "fail"
    failing = write_evidence(tmp_path, evidence_data)
    result = validate(
        path, "--arch", str(ARCH), "--contracts", str(CONTRACTS),
        "--evidence", str(failing),
    )
    assert result.returncode == 1
    assert "D4-G006" in result.stdout


def test_ewp_list_json() -> None:
    result = run_tool("d4_ewp.py", "list", "--ewp", str(EWP), "--json")
    assert result.returncode == 0, result.stderr
    payload = yaml.safe_load(result.stdout)
    assert payload["packages"][0]["id"] == "EWP-PAY-API-01"
    assert payload["packages"][0]["status"] == "approved"
