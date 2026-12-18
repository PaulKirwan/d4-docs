"""Operational conformance evaluation tests (v2.0)."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from conftest import EXAMPLE, EXAMPLE_ARCH, run_d4, run_tool

POLICY = EXAMPLE / "d4.policy.yaml"
NOW = "2026-12-15T23:00:00Z"


def clean_report() -> dict:
    return {
        "assurance_version": "1.0",
        "status": "pass",
        "summary": {"errors": 0, "warnings": 2, "checks": 6},
        "sections": {
            "scan": {"status": "ok", "summary": {"errors": 0, "warnings": 2}},
            "contracts": {"status": "ok", "summary": {"errors": 0, "warnings": 0}},
            "ewp": {"status": "ok", "summary": {"errors": 0, "warnings": 0}},
            "evidence": {"status": "ok", "summary": {"errors": 0, "warnings": 0}},
            "execution": {"status": "ok", "summary": {"errors": 0, "warnings": 0}},
            "drift": {
                "status": "ok",
                "summary": {"errors": 0, "warnings": 0},
                "collected_at": "2026-12-15T12:00:00Z",
            },
        },
        "provenance": {
            "sidecars": [{"path": str(EXAMPLE_ARCH), "sha256": "0" * 64}],
        },
    }


def write_report(tmp_path: Path, data: dict, name: str = "assurance.json") -> Path:
    path = tmp_path / name
    path.write_text(json.dumps(data, indent=2, sort_keys=True), encoding="utf-8")
    return path


def write_policy(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "d4.policy.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def load_policy_data() -> dict:
    return yaml.safe_load(POLICY.read_text(encoding="utf-8"))


def conformance(report: Path, *args: str, policy: Path = POLICY):
    return run_tool(
        "d4_conformance.py", "--policy", str(policy),
        "--assurance", str(report), "--now", NOW, *args, "--json",
    )


def test_clean_report_explicit_system(tmp_path: Path) -> None:
    report = write_report(tmp_path, clean_report())
    result = conformance(report, "--system", "SYS-PAY")
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["conformance_version"] == "1.0"
    assert payload["status"] == "conformant"
    assert payload["system"] == {
        "id": "SYS-PAY", "tier": "high", "tier_source": "explicit",
    }
    assert payload["requirements"] == {
        "required_sections": [
            "contracts", "drift", "evidence", "ewp", "execution", "scan",
        ],
        "max_errors": 0,
        "max_warnings": 5,
        "max_warnings_by_code": {"D4-G054": 2},
        "max_section_warnings": {"contracts": 2},
        "max_snapshot_age_hours": 24.0,
    }
    assert payload["assurance"]["summary"]["warnings_by_code"] == {}
    assert payload["assurance"]["summary"]["warnings_by_section"] == {}
    assert payload["findings"] == []
    assert payload["summary"] == {"errors": 0, "warnings": 0}


def test_system_is_inferred_from_single_sidecar(tmp_path: Path) -> None:
    report = write_report(tmp_path, clean_report())
    result = conformance(report)
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["system"]["id"] == "SYS-PAY"


def test_unassigned_system_uses_default_tier(tmp_path: Path) -> None:
    report = write_report(tmp_path, clean_report())
    result = conformance(report, "--system", "SYS-OTHER")
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["system"] == {
        "id": "SYS-OTHER", "tier": "low", "tier_source": "default",
    }


def test_missing_required_section_is_non_conformant(tmp_path: Path) -> None:
    data = clean_report()
    del data["sections"]["ewp"]
    result = conformance(write_report(tmp_path, data), "--system", "SYS-PAY")
    assert result.returncode == 1, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["status"] == "non-conformant"
    assert any(finding["code"] == "D4-G121"
               and "ewp" in finding["message"]
               for finding in payload["findings"])


def test_error_section_is_non_conformant(tmp_path: Path) -> None:
    data = clean_report()
    data["sections"]["contracts"]["status"] = "error"
    result = conformance(write_report(tmp_path, data), "--system", "SYS-PAY")
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G121"
               for finding in payload["findings"])


def test_error_budget_is_enforced(tmp_path: Path) -> None:
    data = clean_report()
    data["summary"]["errors"] = 1
    result = conformance(write_report(tmp_path, data), "--system", "SYS-PAY")
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G122"
               for finding in payload["findings"])


def test_report_error_status_is_enforced(tmp_path: Path) -> None:
    data = clean_report()
    data["status"] = "error"
    result = conformance(write_report(tmp_path, data), "--system", "SYS-PAY")
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G122"
               for finding in payload["findings"])


def test_warning_budget_is_enforced(tmp_path: Path) -> None:
    data = clean_report()
    data["summary"]["warnings"] = 6
    result = conformance(write_report(tmp_path, data), "--system", "SYS-PAY")
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G123"
               for finding in payload["findings"])


def test_null_warning_budget_allows_warnings(tmp_path: Path) -> None:
    report = write_report(tmp_path, clean_report())
    result = conformance(report, "--system", "SYS-OTHER")
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["system"]["tier"] == "low"
    assert payload["status"] == "conformant"


def findings_report() -> dict:
    """Report with warning findings of two codes across two sections."""
    return {
        "assurance_version": "1.0",
        "status": "findings",
        "summary": {"errors": 0, "warnings": 4, "checks": 6},
        "sections": {
            "scan": {
                "status": "findings",
                "summary": {"errors": 0, "warnings": 3},
                "findings": [
                    {"code": "D4-G054", "severity": "warning", "message": "a"},
                    {"code": "D4-G054", "severity": "warning", "message": "b"},
                    {"code": "D4-G054", "severity": "warning", "message": "c"},
                ],
            },
            "contracts": {
                "status": "findings",
                "summary": {"errors": 0, "warnings": 1},
                "findings": [
                    {"code": "D4-G077", "severity": "warning", "message": "d"},
                ],
            },
            "ewp": {"status": "ok", "summary": {"errors": 0, "warnings": 0}},
            "evidence": {"status": "ok", "summary": {"errors": 0, "warnings": 0}},
            "execution": {"status": "ok", "summary": {"errors": 0, "warnings": 0}},
            "drift": {
                "status": "ok",
                "summary": {"errors": 0, "warnings": 0},
                "collected_at": "2026-12-15T12:00:00Z",
            },
        },
        "provenance": {
            "sidecars": [{"path": str(EXAMPLE_ARCH), "sha256": "0" * 64}],
        },
    }


def test_observed_warning_counts_are_reported(tmp_path: Path) -> None:
    policy_data = load_policy_data()
    for tier in policy_data["tiers"].values():
        tier.pop("max_warnings_by_code", None)
        tier.pop("max_section_warnings", None)
    policy = write_policy(tmp_path, policy_data)
    report = write_report(tmp_path, findings_report())
    result = conformance(report, "--system", "SYS-PAY", policy=policy)
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    summary = payload["assurance"]["summary"]
    assert summary["warnings_by_code"] == {"D4-G054": 3, "D4-G077": 1}
    assert summary["warnings_by_section"] == {"contracts": 1, "scan": 3}


def test_code_budget_within_budget_is_conformant(tmp_path: Path) -> None:
    policy_data = load_policy_data()
    policy_data["tiers"]["high"]["max_warnings_by_code"] = {"D4-G054": 3}
    policy = write_policy(tmp_path, policy_data)
    report = write_report(tmp_path, findings_report())
    result = conformance(report, "--system", "SYS-PAY", policy=policy)
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["status"] == "conformant"


def test_code_budget_exceeded_emits_g126(tmp_path: Path) -> None:
    policy_data = load_policy_data()
    policy_data["tiers"]["high"]["max_warnings_by_code"] = {"D4-G054": 2}
    policy = write_policy(tmp_path, policy_data)
    report = write_report(tmp_path, findings_report())
    result = conformance(report, "--system", "SYS-PAY", policy=policy)
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    finding = next(f for f in payload["findings"] if f["code"] == "D4-G126")
    assert "D4-G054" in finding["message"]
    assert "exceed max_warnings_by_code budget 2" in finding["message"]


def test_section_budget_exceeded_emits_g127(tmp_path: Path) -> None:
    policy_data = load_policy_data()
    policy_data["tiers"]["high"]["max_section_warnings"] = {"scan": 1}
    policy = write_policy(tmp_path, policy_data)
    report = write_report(tmp_path, findings_report())
    result = conformance(report, "--system", "SYS-PAY", policy=policy)
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    finding = next(f for f in payload["findings"] if f["code"] == "D4-G127")
    assert "'scan'" in finding["message"]
    assert "exceed max_section_warnings budget 1" in finding["message"]


def test_scoped_budgets_keep_total_budget(tmp_path: Path) -> None:
    """A scoped budget does not relax the total max_warnings."""
    policy_data = load_policy_data()
    policy_data["tiers"]["high"]["max_warnings_by_code"] = {"D4-G054": 99}
    policy_data["tiers"]["high"]["max_section_warnings"] = {"scan": 99}
    policy = write_policy(tmp_path, policy_data)
    data = findings_report()
    data["summary"]["warnings"] = 6  # above the total budget of 5
    result = conformance(write_report(tmp_path, data), "--system", "SYS-PAY",
                         policy=policy)
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    codes = [f["code"] for f in payload["findings"]]
    assert codes == ["D4-G123"]  # only the total budget fires


def test_scoped_budgets_without_fields_unchanged(tmp_path: Path) -> None:
    policy_data = load_policy_data()
    for tier in policy_data["tiers"].values():
        tier.pop("max_warnings_by_code", None)
        tier.pop("max_section_warnings", None)
    policy = write_policy(tmp_path, policy_data)
    report = write_report(tmp_path, findings_report())
    result = conformance(report, "--system", "SYS-PAY", policy=policy)
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["requirements"]["max_warnings_by_code"] == {}
    assert payload["requirements"]["max_section_warnings"] == {}
    assert payload["status"] == "conformant"


def test_stale_snapshot_is_non_conformant(tmp_path: Path) -> None:
    data = clean_report()
    data["sections"]["drift"]["collected_at"] = "2026-12-13T12:00:00Z"
    result = conformance(write_report(tmp_path, data), "--system", "SYS-PAY")
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert any(finding["code"] == "D4-G124"
               for finding in payload["findings"])


def test_missing_drift_section_fails_freshness(tmp_path: Path) -> None:
    data = clean_report()
    del data["sections"]["drift"]
    result = conformance(write_report(tmp_path, data), "--system", "SYS-PAY")
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    codes = [finding["code"] for finding in payload["findings"]]
    assert "D4-G121" in codes
    assert "D4-G124" in codes


def test_invalid_assurance_report_fails(tmp_path: Path) -> None:
    path = tmp_path / "assurance.json"
    path.write_text("{not json", encoding="utf-8")
    result = conformance(path, "--system", "SYS-PAY")
    assert result.returncode == 2
    assert "D4-G125" in result.stderr


def test_inference_requires_single_system(tmp_path: Path) -> None:
    data = clean_report()
    data["provenance"]["sidecars"] = []
    result = conformance(write_report(tmp_path, data))
    assert result.returncode == 2
    assert "D4-G125" in result.stderr
    assert "--system" in result.stderr


def test_invalid_policy_fails(tmp_path: Path) -> None:
    report = write_report(tmp_path, clean_report())
    policy_data = load_policy_data()
    policy_data["unexpected"] = True
    policy = write_policy(tmp_path, policy_data)
    result = conformance(report, "--system", "SYS-PAY", policy=policy)
    assert result.returncode == 2
    assert "D4-G120" in result.stderr


def test_conformance_json_is_stable(tmp_path: Path) -> None:
    report = write_report(tmp_path, clean_report())
    first = conformance(report, "--system", "SYS-PAY")
    second = conformance(report, "--system", "SYS-PAY")
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout


def test_umbrella_conformance_delegates(tmp_path: Path) -> None:
    report = write_report(tmp_path, clean_report())
    result = run_d4(
        "conformance", "--policy", str(POLICY), "--assurance", str(report),
        "--system", "SYS-PAY", "--now", NOW, "--json")
    assert result.returncode == 0, result.stdout + result.stderr
