"""Assurance drift-section tests (v1.7)."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from conftest import EXAMPLE, EXAMPLE_ARCH, run_tool

RUNTIME = EXAMPLE / "runtime.yaml"
CONTRACTS = EXAMPLE / "d4.contracts.yaml"
EWP = EXAMPLE / "payment.ewp.yaml"
EVIDENCE = EXAMPLE / "payment.evidence.yaml"
AGENTS = EXAMPLE / "d4.agents.yaml"
EXECUTION = EXAMPLE / "payment.execution.yaml"
NOW = "2026-12-15T23:00:00Z"


def write_runtime(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "runtime.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def assure(snapshot: Path, *args: str):
    return run_tool(
        "d4_assure.py", "--arch", str(EXAMPLE_ARCH),
        "--contracts", str(CONTRACTS), "--snapshot", str(snapshot),
        "--snapshot-now", NOW, "--generated-at", "2026-12-15T23:00:00Z",
        *args, "--json",
    )


def test_clean_snapshot_passes_assurance() -> None:
    result = assure(RUNTIME)
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["assurance_version"] == "1.0"
    assert payload["status"] == "pass"
    section = payload["sections"]["drift"]
    assert section["status"] == "ok"
    assert section["components"] == 5
    assert section["findings"] == []


def test_full_assurance_with_snapshot_passes() -> None:
    result = run_tool(
        "d4_assure.py", "--arch", str(EXAMPLE_ARCH),
        "--src", str(EXAMPLE / "src"),
        "--tests", str(EXAMPLE / "tests"),
        "--iac", str(EXAMPLE / "iac"),
        "--contracts", str(CONTRACTS),
        "--ewp", str(EWP),
        "--evidence", str(EVIDENCE),
        "--agents", str(AGENTS),
        "--execution", str(EXECUTION),
        "--snapshot", str(RUNTIME),
        "--snapshot-now", NOW,
        "--generated-at", "2026-12-15T23:00:00Z",
        "--today", "2026-12-15",
        "--json",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["status"] == "pass"
    assert payload["sections"]["drift"]["status"] == "ok"


def test_drifted_snapshot_fails_assurance(tmp_path: Path) -> None:
    data = yaml.safe_load(RUNTIME.read_text(encoding="utf-8"))
    for component in data["components"]:
        if component["id"] == "SYS-PAY.CNT-API.CMP-ROUTER":
            component["technology"] = "Rust"
    result = assure(write_runtime(tmp_path, data))
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["status"] == "findings"
    section = payload["sections"]["drift"]
    assert section["status"] == "findings"
    assert any(finding["code"] == "D4-G108"
               for finding in section["findings"])


def test_missing_snapshot_is_an_error_section(tmp_path: Path) -> None:
    result = assure(tmp_path / "missing.runtime.yaml")
    assert result.returncode == 2
    payload = json.loads(result.stdout)
    assert payload["status"] == "error"
    assert payload["sections"]["drift"]["status"] == "error"


def test_drift_report_is_stable() -> None:
    first = assure(RUNTIME)
    second = assure(RUNTIME)
    assert first.returncode == second.returncode == 0
    assert first.stdout == second.stdout
