"""EWP lifecycle transition tests (v1.6)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import EXAMPLE, run_tool

EWP = EXAMPLE / "payment.ewp.yaml"
ARCH = EXAMPLE / "system.arch.yaml"
CONTRACTS = EXAMPLE / "d4.contracts.yaml"
EVIDENCE = EXAMPLE / "payment.evidence.yaml"


def copy_ewp(tmp_path: Path) -> Path:
    path = tmp_path / "payment.ewp.yaml"
    path.write_text(EWP.read_text(encoding="utf-8"), encoding="utf-8")
    return path


def transition(path: Path, *args: str):
    return run_tool(
        "d4_ewp.py", "transition", "--ewp", str(path),
        "--id", "EWP-PAY-API-01", *args,
    )


def validate(path: Path):
    return run_tool(
        "d4_ewp.py", "validate", "--ewp", str(path),
        "--arch", str(ARCH), "--contracts", str(CONTRACTS),
        "--evidence", str(EVIDENCE), "--json",
    )


def test_valid_lifecycle(tmp_path: Path) -> None:
    path = copy_ewp(tmp_path)
    first = transition(
        path, "--to", "in-progress", "--actor", "AGENT-PAY-BUILDER",
        "--at", "2026-12-15T10:00:00Z",
    )
    assert first.returncode == 0, first.stdout + first.stderr
    second = transition(
        path, "--to", "completed", "--actor", "AGENT-PAY-BUILDER",
        "--evidence", str(EVIDENCE), "--at", "2026-12-15T11:00:00Z",
    )
    assert second.returncode == 0, second.stdout + second.stderr
    validated = validate(path)
    assert validated.returncode == 0, validated.stdout + validated.stderr


def test_invalid_transition_fails(tmp_path: Path) -> None:
    path = copy_ewp(tmp_path)
    result = transition(
        path, "--to", "completed", "--actor", "AGENT-PAY-BUILDER",
        "--evidence", str(EVIDENCE),
    )
    assert result.returncode == 2
    assert "not allowed" in result.stderr


def test_rejected_requires_reason(tmp_path: Path) -> None:
    path = copy_ewp(tmp_path)
    result = transition(
        path, "--to", "rejected", "--actor", "architecture")
    assert result.returncode == 2
    assert "reason" in result.stderr
    ok = transition(
        path, "--to", "rejected", "--actor", "architecture",
        "--reason", "Superseded",
    )
    assert ok.returncode == 0, ok.stdout + ok.stderr


def test_completed_requires_evidence(tmp_path: Path) -> None:
    path = copy_ewp(tmp_path)
    assert transition(
        path, "--to", "in-progress", "--actor", "AGENT-PAY-BUILDER",
        "--at", "2026-12-15T10:00:00Z").returncode == 0
    result = transition(
        path, "--to", "completed", "--actor", "AGENT-PAY-BUILDER")
    assert result.returncode == 2
    assert "evidence" in result.stderr


def test_latest_transition_must_match_status(tmp_path: Path) -> None:
    path = copy_ewp(tmp_path)
    assert transition(
        path, "--to", "in-progress", "--actor", "AGENT-PAY-BUILDER",
        "--at", "2026-12-15T10:00:00Z").returncode == 0
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    data["packages"][0]["status"] = "approved"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    result = validate(path)
    assert result.returncode == 1
    assert "D4-G004" in result.stdout
