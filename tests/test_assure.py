"""Assurance report tests (v1.5)."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from conftest import EXAMPLE, REPO_ROOT, run_tool

ARCH = EXAMPLE / "system.arch.yaml"
CONTRACTS = EXAMPLE / "d4.contracts.yaml"
EWP = EXAMPLE / "payment.ewp.yaml"
EVIDENCE = EXAMPLE / "payment.evidence.yaml"
EXCEPTIONS = REPO_ROOT / "tests" / "fixtures" / "exceptions" / "payment.exceptions.yaml"


def assure(*args: str):
    return run_tool("d4_assure.py", *args, "--json")


def payment_args() -> list[str]:
    return [
        "--arch", str(ARCH),
        "--src", str(EXAMPLE / "src"),
        "--tests", str(EXAMPLE / "tests"),
        "--iac", str(EXAMPLE / "iac"),
        "--contracts", str(CONTRACTS),
        "--ewp", str(EWP),
        "--evidence", str(EVIDENCE),
    ]


def test_payment_assure_passes() -> None:
    result = assure(*payment_args())
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["assurance_version"] == "1.0"
    assert payload["status"] == "pass"
    assert payload["summary"]["errors"] == 0
    assert payload["provenance"]["sidecars"]


def test_missing_annotation_fails(tmp_path: Path) -> None:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(yaml.safe_dump({
        "schema_version": "1.0",
        "system": {
            "id": "SYS-ASSERT",
            "name": "Assure Test",
            "containers": [{
                "id": "SYS-ASSERT.CNT-API", "name": "API",
                "type": "service", "status": "active",
            }],
        },
    }, sort_keys=False), encoding="utf-8")
    src = tmp_path / "src"
    src.mkdir()
    result = assure("--arch", str(arch), "--src", str(src))
    assert result.returncode == 1, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["status"] == "findings"
    assert payload["sections"]["scan"]["status"] == "findings"
    assert any(finding["code"] == "D4-G050"
               for finding in payload["sections"]["scan"]["findings"])


def test_report_is_stable(tmp_path: Path) -> None:
    out = tmp_path / "assure.json"
    args = payment_args() + ["--generated-at", "2026-12-14T00:00:00Z"]
    first = assure(*args, "--out", str(out))
    second = assure(*args)
    assert first.returncode == second.returncode == 0
    assert out.read_text(encoding="utf-8") == second.stdout


def test_exceptions_suppress_warnings() -> None:
    result = assure(*payment_args(), "--exceptions", str(EXCEPTIONS),
                    "--today", "2026-12-14")
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["status"] == "pass"
    assert payload["exceptions"]["accepted"]
    assert all(not item["findings"]
               for item in payload["exceptions"]["findings"])


def test_expired_exception_does_not_suppress(tmp_path: Path) -> None:
    data = yaml.safe_load(EXCEPTIONS.read_text(encoding="utf-8"))
    data["exceptions"][0]["expires"] = "2026-12-13"
    path = tmp_path / "expired.exceptions.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    result = assure(*payment_args(), "--exceptions", str(path),
                    "--today", "2026-12-14")
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    assert payload["status"] == "findings"
    accepted = {item["exception"] for item in payload["exceptions"]["accepted"]}
    assert "EXC-PAY-01" not in accepted
    assert "EXC-PAY-02" in accepted
    assert any(finding["code"] == "D4-G081"
               for finding in payload["exceptions"]["findings"])
