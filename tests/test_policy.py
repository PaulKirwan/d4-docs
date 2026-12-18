"""Governance policy validation tests (v2.0)."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from conftest import EXAMPLE, run_d4, run_tool

POLICY = EXAMPLE / "d4.policy.yaml"


def load_example() -> dict:
    return yaml.safe_load(POLICY.read_text(encoding="utf-8"))


def write_policy(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "d4.policy.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def validate(path: Path):
    return run_tool(
        "d4_policy.py", "validate", "--policy", str(path), "--json")


def list_policy(path: Path):
    return run_tool(
        "d4_policy.py", "list", "--policy", str(path), "--json")


def test_payment_policy_validates() -> None:
    result = validate(POLICY)
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["status"] == "ok"
    assert payload["policy_version"] == "1.0"
    assert payload["default_tier"] == "low"
    assert payload["systems"] == 1
    tiers = {tier["name"]: tier for tier in payload["tiers"]}
    assert list(tiers) == ["low", "medium", "high", "critical"]
    assert tiers["high"]["required_sections"] == [
        "contracts", "drift", "evidence", "ewp", "execution", "scan",
    ]
    assert tiers["high"]["max_warnings"] == 5
    assert tiers["high"]["max_snapshot_age_hours"] == 24.0


def test_policy_list_reports_assignments() -> None:
    result = list_policy(POLICY)
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert [tier["name"] for tier in payload["tiers"]] == [
        "low", "medium", "high", "critical",
    ]
    assert payload["assignments"] == [{
        "id": "SYS-PAY",
        "tier": "high",
        "owner": "payments-team",
        "rationale": (
            "Handles merchant settlements, ledger accounting, and payment data."
        ),
        "notes": "Reference assignment for the payment example.",
    }]


def test_policy_tier_defaults_apply(tmp_path: Path) -> None:
    data = load_example()
    data["tiers"] = {name: {} for name in
                     ("low", "medium", "high", "critical")}
    data["default_tier"] = "medium"
    data["systems"] = []
    result = validate(write_policy(tmp_path, data))
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    for tier in payload["tiers"]:
        assert tier["required_sections"] == []
        assert tier["max_errors"] == 0
        assert tier["max_warnings"] is None
        assert tier["max_warnings_by_code"] == {}
        assert tier["max_section_warnings"] == {}
        assert tier["max_snapshot_age_hours"] is None
    assert payload["systems"] == 0


def test_scoped_budgets_default_to_empty(tmp_path: Path) -> None:
    data = load_example()
    data["tiers"]["high"].pop("max_warnings_by_code", None)
    data["tiers"]["high"].pop("max_section_warnings", None)
    result = validate(write_policy(tmp_path, data))
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    high = next(t for t in payload["tiers"] if t["name"] == "high")
    assert high["max_warnings_by_code"] == {}
    assert high["max_section_warnings"] == {}


def test_invalid_code_budget_key_fails(tmp_path: Path) -> None:
    data = load_example()
    data["tiers"]["high"]["max_warnings_by_code"] = {"D4-X054": 2}
    result = validate(write_policy(tmp_path, data))
    assert result.returncode == 2
    assert "D4-G120" in result.stderr
    assert "D4-X054" in result.stderr


def test_unknown_section_budget_key_fails(tmp_path: Path) -> None:
    data = load_example()
    data["tiers"]["high"]["max_section_warnings"] = {"governance": 2}
    result = validate(write_policy(tmp_path, data))
    assert result.returncode == 2
    assert "D4-G120" in result.stderr
    assert "'governance'" in result.stderr


def test_negative_scoped_budget_fails(tmp_path: Path) -> None:
    data = load_example()
    data["tiers"]["high"]["max_warnings_by_code"] = {"D4-G054": -1}
    result = validate(write_policy(tmp_path, data))
    assert result.returncode == 2
    assert "D4-G120" in result.stderr


def test_policy_list_includes_scoped_budgets(tmp_path: Path) -> None:
    data = load_example()
    data["tiers"]["high"]["max_section_warnings"] = {"contracts": 2}
    result = run_d4("policy", "list", "--policy",
                    str(write_policy(tmp_path, data)), "--json")
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    high = next(t for t in payload["tiers"] if t["name"] == "high")
    assert high["max_warnings_by_code"] == {"D4-G054": 2}
    assert high["max_section_warnings"] == {"contracts": 2}


def test_unknown_key_fails(tmp_path: Path) -> None:
    data = load_example()
    data["unexpected"] = True
    result = validate(write_policy(tmp_path, data))
    assert result.returncode == 2
    assert "D4-G120" in result.stderr


def test_duplicate_system_assignment_fails(tmp_path: Path) -> None:
    data = load_example()
    data["systems"].append(dict(data["systems"][0]))
    result = validate(write_policy(tmp_path, data))
    assert result.returncode == 2
    assert "D4-G120" in result.stderr
    assert "duplicate system assignment" in result.stderr


def test_missing_tier_definition_fails(tmp_path: Path) -> None:
    data = load_example()
    del data["tiers"]["critical"]
    result = validate(write_policy(tmp_path, data))
    assert result.returncode == 2
    assert "D4-G120" in result.stderr


def test_invalid_policy_version_fails(tmp_path: Path) -> None:
    data = load_example()
    data["policy_version"] = "2.0"
    result = validate(write_policy(tmp_path, data))
    assert result.returncode == 2
    assert "D4-G120" in result.stderr


def test_invalid_default_tier_fails(tmp_path: Path) -> None:
    data = load_example()
    data["default_tier"] = "extreme"
    result = validate(write_policy(tmp_path, data))
    assert result.returncode == 2
    assert "D4-G120" in result.stderr


def test_umbrella_policy_delegates() -> None:
    result = run_d4("policy", "validate", "--policy", str(POLICY), "--json")
    assert result.returncode == 0, result.stdout + result.stderr
    listed = run_d4("policy", "list", "--policy", str(POLICY), "--json")
    assert listed.returncode == 0, listed.stdout + listed.stderr
