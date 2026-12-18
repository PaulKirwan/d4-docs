"""Portfolio rollup tests (v1.7)."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from conftest import EXAMPLE, EXAMPLE_ARCH, run_d4, run_tool

RUNTIME = EXAMPLE / "runtime.yaml"
NOW = "2026-12-15T23:00:00Z"


def write_registry(tmp_path: Path) -> Path:
    path = tmp_path / "d4.registry.yaml"
    path.write_text(yaml.safe_dump({
        "registry_version": "1.0",
        "systems": [{
            "id": "SYS-PAY",
            "sidecar": str(EXAMPLE_ARCH),
            "version": "1.0.0",
        }],
    }, sort_keys=False), encoding="utf-8")
    return path


def make_report(tmp_path: Path, arch: Path = EXAMPLE_ARCH,
                name: str = "assurance.json") -> Path:
    path = tmp_path / name
    result = run_tool(
        "d4_assure.py", "--arch", str(arch),
        "--generated-at", "2026-12-15T00:00:00Z", "--json", "--out", str(path))
    assert result.returncode == 0, result.stdout + result.stderr
    return path


def portfolio(registry: Path, *args: str):
    return run_tool(
        "d4_portfolio.py", "--registry", str(registry), "--now", NOW,
        *args, "--json")


def write_runtime(tmp_path: Path, data: dict, name: str = "runtime.yaml") -> Path:
    path = tmp_path / name
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def test_clean_registry_report_and_snapshot_passes(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    report = make_report(tmp_path)
    result = portfolio(
        registry, "--assurance", str(report), "--runtime", str(RUNTIME))
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["status"] == "ok"
    assert payload["summary"]["systems"] == 1
    assert payload["summary"]["ok"] == 1
    assert "policy" not in payload
    system = payload["systems"][0]
    assert system["id"] == "SYS-PAY"
    assert system["attention"] == "ok"
    assert system["assurance"]["status"] == "pass"
    assert system["drift"]["status"] == "ok"
    assert "risk" not in system
    assert "conformance" not in system


def test_umbrella_portfolio_delegates(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    report = make_report(tmp_path)
    result = run_d4(
        "portfolio", "--registry", str(registry),
        "--assurance", str(report), "--runtime", str(RUNTIME),
        "--now", NOW, "--json")
    assert result.returncode == 0, result.stdout + result.stderr


def test_drift_marks_system_critical(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    report = make_report(tmp_path)
    data = yaml.safe_load(RUNTIME.read_text(encoding="utf-8"))
    for component in data["components"]:
        if component["id"] == "SYS-PAY.CNT-API.CMP-ROUTER":
            component["technology"] = "Rust"
    snapshot = write_runtime(tmp_path, data)
    result = portfolio(
        registry, "--assurance", str(report), "--runtime", str(snapshot))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["status"] == "attention"
    system = payload["systems"][0]
    assert system["attention"] == "critical"
    assert any(finding["code"] == "D4-G108"
               for finding in system["drift"]["findings"])


def test_assurance_error_marks_system_critical(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    report = make_report(tmp_path)
    data = json.loads(report.read_text(encoding="utf-8"))
    data["status"] = "error"
    data["summary"]["errors"] = 1
    report.write_text(json.dumps(data), encoding="utf-8")
    result = portfolio(registry, "--assurance", str(report))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["systems"][0]["attention"] == "critical"


def test_missing_assurance_marks_system_unassured(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    result = portfolio(registry, "--runtime", str(RUNTIME))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    system = payload["systems"][0]
    assert system["attention"] == "unassured"
    assert system["assurance"] is None
    assert system["drift"]["status"] == "ok"
    assert payload["summary"]["unassured"] == 1


def test_unknown_report_system_fails(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    report = make_report(tmp_path)
    data = json.loads(report.read_text(encoding="utf-8"))
    data["provenance"]["sidecars"][0]["path"] = "/tmp/not-registered.arch.yaml"
    report.write_text(json.dumps(data), encoding="utf-8")
    result = portfolio(registry, "--assurance", str(report))
    assert result.returncode == 2
    assert "D4-G114" in result.stderr
    assert "not in registry" in result.stderr


def test_unknown_runtime_system_fails(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    data = yaml.safe_load(RUNTIME.read_text(encoding="utf-8"))
    data["system"] = "SYS-NOPE"
    snapshot = write_runtime(tmp_path, data)
    result = portfolio(registry, "--runtime", str(snapshot))
    assert result.returncode == 2
    assert "D4-G114" in result.stderr
    assert "unregistered system SYS-NOPE" in result.stderr


def test_portfolio_json_is_stable(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    report = make_report(tmp_path)
    args = ("--assurance", str(report), "--runtime", str(RUNTIME))
    first = portfolio(registry, *args)
    second = portfolio(registry, *args)
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout


def write_policy(tmp_path: Path, data: dict,
                 name: str = "d4.policy.yaml") -> Path:
    path = tmp_path / name
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def policy_data(default_tier: str = "low",
                systems: list[dict] | None = None,
                high_required: list[str] | None = None,
                high_by_code: dict[str, int] | None = None,
                high_by_section: dict[str, int] | None = None) -> dict:
    return {
        "policy_version": "1.0",
        "default_tier": default_tier,
        "tiers": {
            "low": {},
            "medium": {},
            "high": {
                "required_sections": high_required or [],
                **({"max_warnings_by_code": high_by_code}
                   if high_by_code is not None else {}),
                **({"max_section_warnings": high_by_section}
                   if high_by_section is not None else {}),
            },
            "critical": {},
        },
        "systems": systems or [],
    }


def test_policy_run_sets_risk_and_conformance(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    report = make_report(tmp_path)
    policy = write_policy(
        tmp_path, policy_data(
            systems=[{"id": "SYS-PAY", "tier": "high", "owner": "payments"}]))
    result = portfolio(
        registry, "--assurance", str(report), "--runtime", str(RUNTIME),
        "--policy", str(policy))
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["policy"] == {
        "path": str(policy.resolve()),
        "default_tier": "low",
    }
    assert payload["summary"]["conformant"] == 1
    assert payload["summary"]["non_conformant"] == 0
    system = payload["systems"][0]
    assert system["risk"] == {"tier": "high", "source": "explicit"}
    assert system["attention"] == "ok"
    assert system["conformance"]["status"] == "conformant"
    assert system["conformance"]["findings"] == []


def test_policy_non_conformant_marks_system_critical(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    report = make_report(tmp_path)
    policy = write_policy(
        tmp_path, policy_data(
            systems=[{"id": "SYS-PAY", "tier": "high"}],
            high_required=["scan"]))
    result = portfolio(
        registry, "--assurance", str(report), "--runtime", str(RUNTIME),
        "--policy", str(policy))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["status"] == "attention"
    assert payload["summary"]["critical"] == 1
    assert payload["summary"]["non_conformant"] == 1
    system = payload["systems"][0]
    assert system["attention"] == "critical"
    assert system["conformance"]["status"] == "non-conformant"
    assert any(finding["code"] == "D4-G121"
               for finding in system["conformance"]["findings"])


def test_policy_scoped_budget_findings_flow_through(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    report = make_report(tmp_path)
    data = json.loads(report.read_text(encoding="utf-8"))
    data["status"] = "findings"
    data["summary"]["warnings"] = 3
    data["sections"]["scan"] = {
        "status": "findings",
        "summary": {"errors": 0, "warnings": 3},
        "findings": [
            {"code": "D4-G054", "severity": "warning", "message": "a"},
            {"code": "D4-G054", "severity": "warning", "message": "b"},
            {"code": "D4-G054", "severity": "warning", "message": "c"},
        ],
    }
    report.write_text(json.dumps(data, indent=2, sort_keys=True),
                      encoding="utf-8")
    policy = write_policy(
        tmp_path, policy_data(
            systems=[{"id": "SYS-PAY", "tier": "high"}],
            high_by_code={"D4-G054": 1}))
    result = portfolio(
        registry, "--assurance", str(report), "--runtime", str(RUNTIME),
        "--policy", str(policy))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    system = payload["systems"][0]
    assert system["attention"] == "critical"
    assert system["conformance"]["status"] == "non-conformant"
    assert any(finding["code"] == "D4-G126"
               for finding in system["conformance"]["findings"])
    assert payload["summary"]["non_conformant"] == 1


def test_policy_unassigned_system_uses_default_tier(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    report = make_report(tmp_path)
    policy = write_policy(tmp_path, policy_data(default_tier="low"))
    result = portfolio(
        registry, "--assurance", str(report), "--policy", str(policy))
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    system = payload["systems"][0]
    assert system["risk"] == {"tier": "low", "source": "default"}
    assert system["conformance"]["status"] == "conformant"


def test_policy_missing_assurance_stays_unassured(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    policy = write_policy(tmp_path, policy_data())
    result = portfolio(
        registry, "--runtime", str(RUNTIME), "--policy", str(policy))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    system = payload["systems"][0]
    assert system["attention"] == "unassured"
    assert system["conformance"] == {
        "status": "unassured",
        "summary": {"errors": 0, "warnings": 0},
        "findings": [],
    }
    assert payload["summary"]["unassured"] == 1
    assert payload["summary"]["conformant"] == 0
    assert payload["summary"]["non_conformant"] == 0


def test_invalid_policy_fails_portfolio(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    policy = write_policy(tmp_path, {"policy_version": "1.0"})
    result = portfolio(registry, "--policy", str(policy))
    assert result.returncode == 2
    assert "D4-G120" in result.stderr


def test_policy_portfolio_json_is_stable(tmp_path: Path) -> None:
    registry = write_registry(tmp_path)
    report = make_report(tmp_path)
    policy = write_policy(tmp_path, policy_data())
    args = (
        "--assurance", str(report), "--runtime", str(RUNTIME),
        "--policy", str(policy),
    )
    first = portfolio(registry, *args)
    second = portfolio(registry, *args)
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout
