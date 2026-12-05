"""Smoke tests for the deterministic repository scripts."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = REPO_ROOT / "scripts"


def run(script: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script), *args],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )


def test_doc_link_checker_passes():
    result = run("check-doc-links.py")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "broken links: 0" in result.stdout


def test_compile_all_check_passes():
    result = run("compile-all.py", "--arch",
                 "examples/payment/system.arch.yaml", "--check")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "STALE" not in result.stdout
    assert "FAIL" not in result.stdout


def test_compile_all_dry_run_lists_all_targets():
    result = run("compile-all.py", "--arch",
                 "examples/payment/system.arch.yaml", "--dry-run")
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.count("WOULD") == 16
