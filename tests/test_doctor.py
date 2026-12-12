"""Tests for the D4 preflight doctor."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import yaml

from conftest import REPO_ROOT

DOCTOR = REPO_ROOT / "tools" / "d4_doctor.py"

SIDECAR = """schema_version: "1.0"
system:
  id: SYS-DOC
  name: Doctor Test
  render_targets:
    - format: mermaid
      output: "{docs}/architecture/L1.mmd"
      zoom_level: 1
  containers:
    - id: SYS-DOC.CNT-APP
      name: App
      type: service
  externals:
    - id: EXT-DB
      name: Database
      type: external_system
  relationships:
    - id: REL-APP-DB-01
      source: SYS-DOC.CNT-APP
      target: EXT-DB
      label: Query
"""


def run_doctor(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(DOCTOR), *args],
        capture_output=True, text=True, cwd=str(REPO_ROOT),
    )


def make_project(tmp_path: Path, src: str = "apps") -> tuple[Path, Path]:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    config = tmp_path / "d4.config.yaml"
    config.write_text(
        yaml.safe_dump(
            {"config_version": "1.0", "docs_dir": "docs", "src": [src]},
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    app = tmp_path / "apps"
    app.mkdir()
    (app / "app.go").write_text(
        "// @arch-id: SYS-DOC.CNT-APP\n"
        "// @arch-rel: REL-APP-DB-01\n",
        encoding="utf-8",
    )
    return arch, config


def test_doctor_reports_ready(tmp_path: Path) -> None:
    arch, config = make_project(tmp_path)
    (tmp_path / "docs" / "architecture").mkdir(parents=True)
    (tmp_path / "docs" / "architecture" / "L1.mmd").write_text(
        "%% placeholder\n", encoding="utf-8"
    )
    result = run_doctor("--arch", str(arch), "--config", str(config))
    assert result.returncode == 0, result.stdout + result.stderr
    assert "status: ok" in result.stdout


def test_doctor_reports_missing_annotations(tmp_path: Path) -> None:
    arch, config = make_project(tmp_path, src="src")
    (tmp_path / "src").mkdir()
    result = run_doctor("--arch", str(arch), "--config", str(config))
    assert result.returncode == 1
    assert "active entity has no annotation" in result.stdout
    assert "no annotations were found" in result.stdout


def test_doctor_reports_missing_root(tmp_path: Path) -> None:
    arch, config = make_project(tmp_path, src="does-not-exist")
    result = run_doctor("--arch", str(arch), "--config", str(config))
    assert result.returncode == 1
    assert "src root not found" in result.stdout


def test_doctor_reports_missing_artifact(tmp_path: Path) -> None:
    arch, config = make_project(tmp_path)
    result = run_doctor("--arch", str(arch), "--config", str(config))
    assert result.returncode == 1
    assert "render artifact missing" in result.stdout


def test_doctor_json_output(tmp_path: Path) -> None:
    arch, config = make_project(tmp_path)
    result = run_doctor(
        "--arch", str(arch), "--config", str(config), "--json"
    )
    payload = json.loads(result.stdout)
    assert payload["status"] == "issues"
    assert payload["active"] == {"nodes": 1, "relationships": 1}
    assert payload["docs_dir"] == "docs"
    assert payload["theme"] == "default"


def test_doctor_rejects_invalid_config(tmp_path: Path) -> None:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    config = tmp_path / "d4.config.yaml"
    config.write_text(
        'config_version: "1.0"\ndocs_dir: /tmp/out\n', encoding="utf-8"
    )
    result = run_doctor("--arch", str(arch), "--config", str(config))
    assert result.returncode == 2
    assert "docs_dir must be relative" in result.stderr
