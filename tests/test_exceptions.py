"""Exception artifact tests (v1.5)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import REPO_ROOT, run_tool

FIXTURE = REPO_ROOT / "tests" / "fixtures" / "exceptions" / "payment.exceptions.yaml"


def validate(path: Path):
    return run_tool(
        "d4_exceptions.py", "validate", "--exceptions", str(path), "--json",
    )


def test_fixture_validates() -> None:
    result = validate(FIXTURE)
    assert result.returncode == 0, result.stdout + result.stderr


def test_duplicate_exception_id_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(FIXTURE.read_text(encoding="utf-8"))
    data["exceptions"].append(dict(data["exceptions"][0]))
    path = tmp_path / "dup.exceptions.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    result = validate(path)
    assert result.returncode == 2
    assert "duplicate" in result.stderr


def test_expired_exception_fails(tmp_path: Path) -> None:
    data = yaml.safe_load(FIXTURE.read_text(encoding="utf-8"))
    data["exceptions"][0]["created"] = "2026-01-01"
    data["exceptions"][0]["expires"] = "2026-06-01"
    path = tmp_path / "expired.exceptions.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    result = validate(path)
    assert result.returncode == 1
    assert "D4-G081" in result.stdout
    assert "expired" in result.stdout
