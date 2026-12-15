"""Execution request tests (v1.6)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import EXAMPLE, run_tool

from d4_execute import _match_path, _path_allowed

EXECUTION = EXAMPLE / "payment.execution.yaml"
AGENTS = EXAMPLE / "d4.agents.yaml"
EWP = EXAMPLE / "payment.ewp.yaml"
EVIDENCE = EXAMPLE / "payment.evidence.yaml"


def write_execution(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "payment.execution.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def validate(path: Path, *args: str):
    return run_tool(
        "d4_execute.py", "validate", "--execution", str(path),
        "--agents", str(AGENTS), "--ewp", str(EWP), *args, "--json",
    )


def check(path: Path, *args: str):
    return run_tool(
        "d4_execute.py", "check", "--execution", str(path),
        "--agents", str(AGENTS), "--ewp", str(EWP), "--today", "2026-12-15",
        *args, "--json",
    )


def test_payment_execution_validates_and_checks() -> None:
    validated = validate(EXECUTION)
    assert validated.returncode == 0, validated.stdout + validated.stderr
    checked = check(EXECUTION)
    assert checked.returncode == 0, checked.stdout + checked.stderr
    payload = yaml.safe_load(checked.stdout)
    assert payload["status"] == "ok"


def test_unknown_agent_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(EXECUTION.read_text(encoding="utf-8"))
    data["requests"][0]["agent"] = "AGENT-NOPE"
    result = validate(write_execution(tmp_path, data))
    assert result.returncode == 1
    assert "D4-G095" in result.stdout


def test_expired_approval_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(EXECUTION.read_text(encoding="utf-8"))
    data["requests"][0]["approvals"] = [{
        "id": "APR-PAY-01",
        "approver": "architecture",
        "status": "approved",
        "scope": ["write"],
        "created": "2026-01-01",
        "expires": "2026-06-01",
    }]
    result = validate(write_execution(tmp_path, data), "--today", "2026-12-15")
    assert result.returncode == 1
    assert "D4-G095" in result.stdout
    assert "expired" in result.stdout


def test_disallowed_path_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(EXECUTION.read_text(encoding="utf-8"))
    data["requests"][0]["actions"][0]["paths"] = ["secrets/creds.txt"]
    result = check(write_execution(tmp_path, data))
    assert result.returncode == 1
    assert "D4-G097" in result.stdout


def test_dotfile_and_dotprefix_paths_match() -> None:
    assert _match_path(".github/**", ".github/workflows/d4.yml")
    assert _match_path(".github/**", "./.github/workflows/d4.yml")
    assert _match_path("src/**", "./src/app.py")
    assert _match_path("**/.github/**", ".github/workflows/d4.yml")
    assert not _match_path(".github/**", "github/workflows/d4.yml")
    assert _path_allowed([".github/**"], [], ".github/workflows/d4.yml")


def test_dotfile_path_is_allowed_end_to_end(tmp_path: Path) -> None:
    agents = yaml.safe_load(AGENTS.read_text(encoding="utf-8"))
    agents["agents"][0]["paths"]["allow"] = [".github/**"]
    agent_path = tmp_path / "d4.agents.yaml"
    agent_path.write_text(yaml.safe_dump(agents, sort_keys=False),
                          encoding="utf-8")
    ewp = yaml.safe_load(EWP.read_text(encoding="utf-8"))
    ewp["packages"][0]["permissions"]["paths"]["allow"] = [".github/**"]
    ewp_path = tmp_path / "payment.ewp.yaml"
    ewp_path.write_text(yaml.safe_dump(ewp, sort_keys=False), encoding="utf-8")
    execution = yaml.safe_load(EXECUTION.read_text(encoding="utf-8"))
    execution["requests"][0]["actions"] = [{
        "type": "write",
        "paths": [".github/workflows/d4.yml"],
        "status": "pending",
    }]
    execution_path = write_execution(tmp_path, execution)
    result = run_tool(
        "d4_execute.py", "check", "--execution", str(execution_path),
        "--agents", str(agent_path), "--ewp", str(ewp_path),
        "--today", "2026-12-15", "--json",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert yaml.safe_load(result.stdout)["status"] == "ok"


def test_deploy_requires_approval(tmp_path: Path) -> None:
    data = yaml.safe_load(EXECUTION.read_text(encoding="utf-8"))
    data["requests"][0]["actions"].append({"type": "deploy",
                                           "status": "pending"})
    result = check(write_execution(tmp_path, data))
    assert result.returncode == 1
    assert "D4-G098" in result.stdout


def test_completed_without_evidence_warns(tmp_path: Path) -> None:
    data = yaml.safe_load(EXECUTION.read_text(encoding="utf-8"))
    data["requests"][0]["status"] = "completed"
    result = check(write_execution(tmp_path, data))
    assert result.returncode == 0
    assert "D4-G099" in result.stdout
    strict = check(write_execution(tmp_path, data), "--strict")
    assert strict.returncode == 1


def test_draft_ewp_fails(tmp_path: Path) -> None:
    ewp = yaml.safe_load(EWP.read_text(encoding="utf-8"))
    ewp["packages"][0]["status"] = "draft"
    draft = tmp_path / "draft.ewp.yaml"
    draft.write_text(yaml.safe_dump(ewp, sort_keys=False), encoding="utf-8")
    result = run_tool(
        "d4_execute.py", "check", "--execution", str(EXECUTION),
        "--agents", str(AGENTS), "--ewp", str(draft),
        "--today", "2026-12-15", "--json",
    )
    assert result.returncode == 1
    assert "D4-G096" in result.stdout
