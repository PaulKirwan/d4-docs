"""Evidence record validation tests (v1.4)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import EXAMPLE, run_tool

EVIDENCE = EXAMPLE / "payment.evidence.yaml"
ARCH = EXAMPLE / "system.arch.yaml"
EWP = EXAMPLE / "payment.ewp.yaml"
CONTRACTS = EXAMPLE / "d4.contracts.yaml"


def write_evidence(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "payment.evidence.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def validate(evidence: Path, *args: str):
    return run_tool(
        "d4_evidence.py", "validate", "--evidence", str(evidence),
        *args, "--json",
    )


def full_args() -> list[str]:
    return [
        "--arch", str(ARCH), "--ewp", str(EWP),
        "--contracts", str(CONTRACTS),
    ]


def test_payment_evidence_validates() -> None:
    result = validate(EVIDENCE, *full_args())
    assert result.returncode == 0, result.stdout + result.stderr
    payload = yaml.safe_load(result.stdout)
    assert payload["status"] == "ok"
    assert payload["records"] == 2


def test_unknown_architecture_subject_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(EVIDENCE.read_text(encoding="utf-8"))
    data["records"][0]["subject"]["architecture"] = ["SYS-PAY.CNT-NOPE"]
    path = write_evidence(tmp_path, data)
    result = validate(path, *full_args())
    assert result.returncode == 1
    assert "D4-G021" in result.stdout


def test_hash_mismatch_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(EVIDENCE.read_text(encoding="utf-8"))
    data["records"][0]["artifacts"][0]["sha256"] = "0" * 64
    path = write_evidence(tmp_path, data)
    result = validate(path, *full_args())
    assert result.returncode == 1
    assert "D4-G022" in result.stdout


def test_external_artifact_uri_is_accepted(tmp_path: Path) -> None:
    import shutil
    data = yaml.safe_load(EVIDENCE.read_text(encoding="utf-8"))
    data["records"][0]["artifacts"].append({
        "uri": "https://example.com/proof.xml",
        "sha256": "0" * 64,
        "description": "External proof",
    })
    path = write_evidence(tmp_path, data)
    shutil.copytree(EXAMPLE / "artifacts", tmp_path / "artifacts")
    result = validate(path, *full_args())
    assert result.returncode == 0, result.stdout + result.stderr


def test_architecture_subjects_require_arch() -> None:
    result = validate(EVIDENCE, "--ewp", str(EWP), "--contracts", str(CONTRACTS))
    assert result.returncode == 1
    assert "D4-G021" in result.stdout


def test_duplicate_evidence_id_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(EVIDENCE.read_text(encoding="utf-8"))
    data["records"].append(dict(data["records"][0]))
    path = write_evidence(tmp_path, data)
    result = validate(path, *full_args())
    assert result.returncode == 2
    assert "duplicate evidence id" in result.stderr
