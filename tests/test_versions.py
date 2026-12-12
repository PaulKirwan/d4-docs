"""Version consistency across the spec, schema, tools, and manifest."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import yaml

from conftest import COMPILER, REPO_ROOT

sys.path.insert(0, str(REPO_ROOT))
sys.path.insert(0, str(REPO_ROOT / "tools"))

import d4_linter  # noqa: E402
import d4_model  # noqa: E402
import d4_theme  # noqa: E402


def run_compiler(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(COMPILER), *args],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )


def test_compiler_and_linter_versions_agree() -> None:
    assert d4_linter.VERSION == d4_model.VERSION
    assert d4_model.GENERATOR == f"d4-compiler/{d4_model.VERSION}"

    result = run_compiler("--version")
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip() == d4_model.GENERATOR


def test_spec_schema_manifest_and_changelog_versions_agree() -> None:
    spec = (REPO_ROOT / "docs" / "specification.md").read_text(encoding="utf-8")
    assert f"**Status:** Definitive — v{d4_model.VERSION}" in spec

    manifest = yaml.safe_load(
        (REPO_ROOT / "templates" / "d4-manifest.yaml").read_text(encoding="utf-8")
    )
    assert manifest["version"] == d4_model.VERSION

    changelog = (REPO_ROOT / "schema" / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"| {d4_model.SCHEMA_VERSION} |" in changelog
    assert f"v{d4_model.VERSION}" in changelog

    schema = json.loads(
        (REPO_ROOT / "schema" / "d4-arch.schema.json").read_text(encoding="utf-8")
    )
    assert f"schema_version {d4_model.SCHEMA_VERSION}" in schema["title"]
    assert f"v{d4_model.VERSION}" in schema["description"]


def test_linter_help_reports_the_same_version() -> None:
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "d4_linter.py"), "--help"],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0, result.stderr
    assert f"D4 Traceability & Drift Linter v{d4_model.VERSION}" in result.stdout


def test_theme_schema_and_runtime_versions_agree() -> None:
    assert d4_theme.THEME_VERSION == d4_model.SCHEMA_VERSION
    schema = json.loads(
        (REPO_ROOT / "schema" / "d4-theme.schema.json").read_text(encoding="utf-8")
    )
    assert f"theme_version {d4_theme.THEME_VERSION}" in schema["title"]
