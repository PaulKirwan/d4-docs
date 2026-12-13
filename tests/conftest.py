"""Shared fixtures for the D4 v1.0 test suite."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

EXAMPLE = REPO_ROOT / "examples" / "payment"
EXAMPLE_ARCH = EXAMPLE / "system.arch.yaml"
SCHEMA = REPO_ROOT / "schema" / "d4-arch.schema.json"
NEGATIVE = REPO_ROOT / "tests" / "fixtures" / "negative"
LINTER = REPO_ROOT / "d4_linter.py"
COMPILER = REPO_ROOT / "tools" / "d4_compile.py"
D4 = REPO_ROOT / "tools" / "d4.py"


def run_tool(name: str, *args: str) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "tools")
    return subprocess.run(
        [sys.executable, str(REPO_ROOT / "tools" / name), *args],
        capture_output=True, text=True, env=env, cwd=str(REPO_ROOT))


def run_d4(*args: str) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "tools")
    return subprocess.run(
        [sys.executable, str(D4), *args],
        capture_output=True, text=True, env=env, cwd=str(REPO_ROOT))


def run_linter(*args: str, env: dict | None = None) -> subprocess.CompletedProcess:
    env_vars = os.environ.copy()
    env_vars["PYTHONPATH"] = str(REPO_ROOT / "tools")
    if env:
        env_vars.update(env)
    return subprocess.run(
        [sys.executable, str(LINTER), *args],
        capture_output=True, text=True, env=env_vars, cwd=str(REPO_ROOT))


def run_compile(*args: str) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(REPO_ROOT / "tools")
    return subprocess.run(
        [sys.executable, str(COMPILER), *args],
        capture_output=True, text=True, env=env, cwd=str(REPO_ROOT))


def lint_json(result: subprocess.CompletedProcess) -> dict:
    """Parse the linter's --json stdout."""
    return json.loads(result.stdout)


def codes(result: subprocess.CompletedProcess) -> list:
    payload = lint_json(result)
    return [d["code"] for d in payload["diagnostics"]]


def error_codes(result: subprocess.CompletedProcess) -> list:
    payload = lint_json(result)
    return [d["code"] for d in payload["diagnostics"] if d["severity"] == "error"]


def annotation_dir(tmp_path: Path, node_ids: list, rel_ids: list = None) -> str:
    """Create a --src style annotation dir declaring the given IDs."""
    src = tmp_path / f"src-{abs(hash(tuple(node_ids))) & 0xFFFFFF:x}"
    src.mkdir(exist_ok=True)
    lines = [f"// @arch-id: {nid}" for nid in node_ids]
    lines += [f"// @arch-rel: {rid}" for rid in (rel_ids or [])]
    (src / "annot.go").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return str(src)


def header_hash_swapped(arch_text: str, artifact_text: str) -> str:
    """Return artifact text with a stale (wrong) model-sha256."""
    match = re.search(r"model-sha256=([0-9a-f]{64})", artifact_text)
    assert match, "artifact under test must carry a provenance header"
    wrong = "0" * 64 if match.group(1) != "0" * 64 else "1" * 64
    return artifact_text.replace(match.group(1), wrong, 1)
