"""Tests for the D4 project scaffolder."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from conftest import REPO_ROOT


def run_init(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(REPO_ROOT / "tools" / "d4_init.py"), *args],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )


def test_init_scaffolds_a_working_project(tmp_path: Path) -> None:
    target = tmp_path / "project"
    result = run_init("--target", str(target))
    assert result.returncode == 0, result.stderr

    for relative in [
        "system.arch.yaml",
        "AGENTS.md",
        "tools/d4_compile.py",
        "tools/d4_model.py",
        "d4_linter.py",
        "schema/d4-arch.schema.json",
        "skills/d4/SKILL.md",
        "scripts/compile-all.py",
        "scripts/check-doc-links.py",
        "scripts/check-determinism.py",
        "scripts/check-structurizr.sh",
        ".agents/skills/d4/SKILL.md",
        ".opencode/skills/d4/SKILL.md",
        ".claude/skills/d4/SKILL.md",
        "templates/documents/README.md",
        "docs/architecture/README.md",
        ".github/workflows/d4.yml",
    ]:
        assert (target / relative).exists(), relative

    help_result = subprocess.run(
        [sys.executable, "tools/d4_compile.py", "--help"],
        capture_output=True,
        text=True,
        cwd=str(target),
    )
    assert help_result.returncode == 0


def test_init_preserves_existing_files_without_force(tmp_path: Path) -> None:
    target = tmp_path / "project"
    assert run_init("--target", str(target)).returncode == 0

    marker = target / "system.arch.yaml"
    marker.write_text("do-not-overwrite\n", encoding="utf-8")

    result = run_init("--target", str(target))
    assert result.returncode == 0
    assert marker.read_text(encoding="utf-8") == "do-not-overwrite\n"

    result = run_init("--target", str(target), "--force")
    assert result.returncode == 0
    assert marker.read_text(encoding="utf-8") != "do-not-overwrite\n"


def test_update_refreshes_tooling_but_not_project_files(tmp_path: Path) -> None:
    target = tmp_path / "project"
    assert run_init("--target", str(target)).returncode == 0

    tool = target / "tools" / "d4_compile.py"
    sidecar = target / "system.arch.yaml"
    agents = target / "AGENTS.md"
    tool.write_text("stale tooling\n", encoding="utf-8")
    sidecar.write_text("project sidecar\n", encoding="utf-8")
    agents.write_text("project instructions\n", encoding="utf-8")

    result = run_init("--update", str(target))
    assert result.returncode == 0, result.stderr
    assert tool.read_text(encoding="utf-8") != "stale tooling\n"
    assert sidecar.read_text(encoding="utf-8") == "project sidecar\n"
    assert agents.read_text(encoding="utf-8") == "project instructions\n"
