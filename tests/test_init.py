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
        "d4.config.yaml",
        "d4.contracts.yaml",
        "docs/planning/example.ewp.yaml",
        "docs/planning/example.evidence.yaml",
        "docs/planning/example.exceptions.yaml",
        "docs/planning/example.execution.yaml",
        "d4.agents.yaml",
        "d4.policy.yaml",
        "runtime.yaml",
        "AGENTS.md",
        "tools/d4_compile.py",
        "tools/d4_model.py",
        "tools/d4_config.py",
        "tools/d4_registry.py",
        "tools/d4_theme.py",
        "tools/d4_doctor.py",
        "tools/d4_system_map.py",
        "tools/d4_readability.py",
        "tools/d4_views.py",
        "tools/d4_layout.py",
        "tools/d4_geometry.py",
        "tools/d4.py",
        "tools/d4_governed.py",
        "tools/d4_ewp.py",
        "tools/d4_contracts.py",
        "tools/d4_evidence.py",
        "tools/d4_diff.py",
        "tools/d4_registry_verify.py",
        "tools/d4_scan.py",
        "tools/d4_assure.py",
        "tools/d4_contract_adapters.py",
        "tools/d4_exceptions.py",
        "tools/d4_agents.py",
        "tools/d4_execute.py",
        "tools/d4_runtime.py",
        "tools/d4_drift.py",
        "tools/d4_portfolio.py",
        "tools/d4_policy.py",
        "tools/d4_conformance.py",
        "d4_linter.py",
        "schema/d4-arch.schema.json",
        "schema/d4-theme.schema.json",
        "schema/d4-views.schema.json",
        "schema/d4-ewp.schema.json",
        "schema/d4-contracts.schema.json",
        "schema/d4-evidence.schema.json",
        "schema/d4-exceptions.schema.json",
        "schema/d4-agents.schema.json",
        "schema/d4-execution.schema.json",
        "schema/d4-runtime.schema.json",
        "schema/d4-policy.schema.json",
        "themes/default.yaml",
        "skills/d4/SKILL.md",
        "scripts/compile-all.py",
        "scripts/check-doc-links.py",
        "scripts/check-docs-nav.py",
        "scripts/check-determinism.py",
        "scripts/check-structurizr.sh",
        ".agents/skills/d4/SKILL.md",
        ".agents/rules/d4.md",
        ".cursor/rules/d4.mdc",
        ".opencode/skills/d4/SKILL.md",
        ".claude/skills/d4/SKILL.md",
        "templates/documents/README.md",
        "templates/documents/ewp-template.yaml",
        "templates/documents/contracts-template.yaml",
        "templates/documents/evidence-record-template.yaml",
        "templates/documents/exceptions-template.yaml",
        "templates/documents/agent-profile-template.yaml",
        "templates/documents/execution-template.yaml",
        "templates/documents/runtime-snapshot-template.yaml",
        "templates/documents/policy-template.yaml",
        "docs/architecture/README.md",
        ".github/workflows/d4.yml",
    ]:
        assert (target / relative).exists(), relative

    assert not (target / ".windsurf" / "rules" / "d4.md").exists()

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


def test_docs_dir_scaffolds_into_isolated_folder(tmp_path: Path) -> None:
    target = tmp_path / "project"
    result = run_init("--target", str(target), "--docs-dir", ".d4-docs")
    assert result.returncode == 0, result.stderr

    assert (target / ".d4-docs" / "architecture" / "README.md").exists()
    assert not (target / "docs").exists()
    config = (target / "d4.config.yaml").read_text(encoding="utf-8")
    assert "docs_dir: .d4-docs" in config
    sidecar = (target / "system.arch.yaml").read_text(encoding="utf-8")
    assert "{docs}/architecture/L1.mmd" in sidecar
    readme = (target / "README.md").read_text(encoding="utf-8")
    assert ".d4-docs/architecture/" in readme


def test_all_harnesses_installs_optional_rules(tmp_path: Path) -> None:
    target = tmp_path / "project"
    result = run_init("--target", str(target), "--all-harnesses")
    assert result.returncode == 0, result.stderr

    for relative in [
        ".windsurf/rules/d4.md",
        ".clinerules/d4.md",
        ".roo/rules/d4.md",
        ".continue/rules/d4.md",
        ".junie/guidelines.md",
        ".amazonq/rules/d4.md",
        ".kilocode/rules/d4.md",
    ]:
        assert (target / relative).exists(), relative


def test_no_skill_skips_skill_wrappers(tmp_path: Path) -> None:
    target = tmp_path / "project"
    result = run_init("--target", str(target), "--no-skill")
    assert result.returncode == 0, result.stderr

    assert not (target / "skills" / "d4" / "SKILL.md").exists()
    assert not (target / ".agents" / "skills" / "d4" / "SKILL.md").exists()
    assert (target / ".agents" / "rules" / "d4.md").exists()


def test_update_refreshes_tooling_but_not_project_files(tmp_path: Path) -> None:
    target = tmp_path / "project"
    assert run_init("--target", str(target)).returncode == 0

    tool = target / "tools" / "d4_compile.py"
    sidecar = target / "system.arch.yaml"
    agents = target / "AGENTS.md"
    harness = target / ".agents" / "rules" / "d4.md"
    tool.write_text("stale tooling\n", encoding="utf-8")
    sidecar.write_text("project sidecar\n", encoding="utf-8")
    agents.write_text("project instructions\n", encoding="utf-8")
    harness.write_text("stale harness\n", encoding="utf-8")

    result = run_init("--update", str(target))
    assert result.returncode == 0, result.stderr
    assert tool.read_text(encoding="utf-8") != "stale tooling\n"
    assert sidecar.read_text(encoding="utf-8") == "project sidecar\n"
    assert agents.read_text(encoding="utf-8") == "project instructions\n"
    assert harness.read_text(encoding="utf-8") != "stale harness\n"
