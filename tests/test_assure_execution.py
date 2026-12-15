"""Assurance execution-section tests (v1.6)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import EXAMPLE, run_tool

ARCH = EXAMPLE / "system.arch.yaml"
AGENTS = EXAMPLE / "d4.agents.yaml"
EXECUTION = EXAMPLE / "payment.execution.yaml"
EWP = EXAMPLE / "payment.ewp.yaml"
CONTRACTS = EXAMPLE / "d4.contracts.yaml"
EVIDENCE = EXAMPLE / "payment.evidence.yaml"


def assure(*args: str):
    return run_tool(
        "d4_assure.py", "--arch", str(ARCH), "--agents", str(AGENTS),
        "--ewp", str(EWP), "--contracts", str(CONTRACTS),
        "--evidence", str(EVIDENCE), *args, "--json",
    )


def test_execution_section_passes() -> None:
    result = assure("--execution", str(EXECUTION))
    assert result.returncode == 0, result.stdout + result.stderr
    payload = yaml.safe_load(result.stdout)
    assert payload["status"] == "pass"
    assert payload["sections"]["execution"]["status"] == "ok"


def test_denied_execution_fails_assurance(tmp_path: Path) -> None:
    data = yaml.safe_load(EXECUTION.read_text(encoding="utf-8"))
    data["requests"][0]["actions"][0]["paths"] = ["secrets/creds.txt"]
    path = tmp_path / "denied.execution.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    result = assure("--execution", str(path), "--today", "2026-12-15")
    assert result.returncode == 1
    payload = yaml.safe_load(result.stdout)
    assert payload["status"] == "findings"
    assert any(finding["code"] == "D4-G097"
               for finding in payload["sections"]["execution"]["findings"])


def test_execution_report_is_stable() -> None:
    first = assure("--execution", str(EXECUTION),
                   "--generated-at", "2026-12-15T00:00:00Z")
    second = assure("--execution", str(EXECUTION),
                    "--generated-at", "2026-12-15T00:00:00Z")
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout
