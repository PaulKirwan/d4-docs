"""Tests for the configurable documentation root and `{docs}` token."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import yaml

from conftest import REPO_ROOT, lint_json, run_linter

SIDECAR = """schema_version: "1.0"
system:
  id: SYS-DOCS
  name: Docs Test
  render_targets:
    - format: mermaid
      output: "{docs}/architecture/L1.mmd"
      zoom_level: 1
  containers:
    - id: SYS-DOCS.CNT-APP
      name: App
      type: service
      status: planned
"""


def make_project(tmp_path: Path, docs_dir: str | None = ".d4-docs") -> tuple[Path, Path]:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    config_data = {"config_version": "1.0"}
    if docs_dir is not None:
        config_data["docs_dir"] = docs_dir
    config = tmp_path / "d4.config.yaml"
    config.write_text(
        yaml.safe_dump(config_data, sort_keys=False), encoding="utf-8"
    )
    return arch, config


def run_compile_all(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "compile-all.py"), *args],
        capture_output=True, text=True, cwd=str(REPO_ROOT),
    )


def test_compile_all_resolves_docs_token(tmp_path: Path) -> None:
    arch, config = make_project(tmp_path)
    result = run_compile_all(
        "--arch", str(arch), "--config", str(config)
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert (tmp_path / ".d4-docs" / "architecture" / "L1.mmd").exists()
    assert not (tmp_path / "docs").exists()


def test_compile_all_check_uses_resolved_path(tmp_path: Path) -> None:
    arch, config = make_project(tmp_path)
    first = run_compile_all("--arch", str(arch), "--config", str(config))
    assert first.returncode == 0, first.stdout + first.stderr
    check = run_compile_all(
        "--arch", str(arch), "--config", str(config), "--check"
    )
    assert check.returncode == 0, check.stdout + check.stderr
    assert "FRESH" in check.stdout


def test_default_docs_dir_is_docs(tmp_path: Path) -> None:
    arch, config = make_project(tmp_path, docs_dir=None)
    result = run_compile_all(
        "--arch", str(arch), "--config", str(config)
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert (tmp_path / "docs" / "architecture" / "L1.mmd").exists()


def test_linter_resolves_docs_token(tmp_path: Path) -> None:
    arch, config = make_project(tmp_path)
    result = run_compile_all(
        "--arch", str(arch), "--config", str(config)
    )
    assert result.returncode == 0, result.stdout + result.stderr
    linted = run_linter(
        "--arch", str(arch), "--config", str(config), "--json"
    )
    assert linted.returncode == 0, linted.stdout + linted.stderr
    assert lint_json(linted)["summary"]["errors"] == 0


def test_docs_dir_cannot_be_absolute(tmp_path: Path) -> None:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    config = tmp_path / "d4.config.yaml"
    config.write_text(
        'config_version: "1.0"\ndocs_dir: /tmp/docs\n', encoding="utf-8"
    )
    result = run_linter("--arch", str(arch), "--config", str(config), "--json")
    assert result.returncode == 2
    assert "docs_dir must be relative" in result.stderr


def test_docs_dir_cannot_escape_project(tmp_path: Path) -> None:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    config = tmp_path / "d4.config.yaml"
    config.write_text(
        'config_version: "1.0"\ndocs_dir: ../outside\n', encoding="utf-8"
    )
    result = run_linter("--arch", str(arch), "--config", str(config), "--json")
    assert result.returncode == 2
    assert "docs_dir must stay inside" in result.stderr
