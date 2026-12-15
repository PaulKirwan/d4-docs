"""Agent profile tests (v1.6)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import EXAMPLE, run_tool

AGENTS = EXAMPLE / "d4.agents.yaml"


def validate(path: Path):
    return run_tool(
        "d4_agents.py", "validate", "--agents", str(path), "--json")


def write_agents(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "d4.agents.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def test_payment_agents_validate() -> None:
    result = validate(AGENTS)
    assert result.returncode == 0, result.stdout + result.stderr
    payload = yaml.safe_load(result.stdout)
    assert payload["status"] == "ok"
    assert payload["agents"] == 1


def test_duplicate_agent_id_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(AGENTS.read_text(encoding="utf-8"))
    data["agents"].append(dict(data["agents"][0]))
    result = validate(write_agents(tmp_path, data))
    assert result.returncode == 2
    assert "duplicate agent id" in result.stderr


def test_action_not_in_capabilities_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(AGENTS.read_text(encoding="utf-8"))
    data["agents"][0]["actions"]["allow"].append("deploy")
    result = validate(write_agents(tmp_path, data))
    assert result.returncode == 1
    assert "D4-G091" in result.stdout


def test_required_approval_without_approvers_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(AGENTS.read_text(encoding="utf-8"))
    data["agents"][0]["approvals"]["required_for"] = ["deploy"]
    data["agents"][0]["approvals"]["approvers"] = []
    result = validate(write_agents(tmp_path, data))
    assert result.returncode == 1
    assert "D4-G092" in result.stdout
