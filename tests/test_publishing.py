"""Tests for the Zensical nav validator."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import yaml

from conftest import REPO_ROOT

SCRIPT = REPO_ROOT / "scripts" / "check-docs-nav.py"

SIDECAR = """schema_version: "1.0"
system:
  id: SYS-DOCS
  name: Docs Test
  render_targets:
    - format: markdown
      output: "{docs}/architecture/L2.md"
      zoom_level: 2
    - format: architecture-index
      output: "{docs}/architecture/index.md"
      zoom_level: 1
  containers:
    - id: SYS-DOCS.CNT-APP
      name: App
      type: service
      status: planned
"""


def run_nav(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True, text=True, cwd=str(REPO_ROOT),
    )


def make_project(tmp_path: Path, docs_dir: str = "docs",
                 nav: list[str] | None = None,
                 zensical_docs: str | None = None) -> tuple[Path, Path]:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    config = tmp_path / "d4.config.yaml"
    config.write_text(
        yaml.safe_dump(
            {"config_version": "1.0", "docs_dir": docs_dir},
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    pages = nav if nav is not None else [
        "architecture/L2.md", "architecture/index.md"
    ]
    z_docs = zensical_docs or docs_dir
    nav_toml = ",\n".join(f'    "{page}"' for page in pages)
    zensical = tmp_path / "zensical.toml"
    zensical.write_text(
        "[project]\n"
        'site_name = "Test"\n'
        f'docs_dir = "{z_docs}"\n'
        "nav = [\n"
        '  { "Architecture" = [\n'
        f"{nav_toml}\n"
        "  ] },\n"
        "]\n",
        encoding="utf-8",
    )
    for page in pages:
        path = tmp_path / z_docs / page
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# Page\n", encoding="utf-8")
    return arch, zensical


def test_nav_validator_passes(tmp_path: Path) -> None:
    arch, zensical = make_project(tmp_path)
    result = run_nav(
        "--arch", str(arch), "--zensical", str(zensical),
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "OK docs_dir=docs" in result.stdout


def test_nav_validator_supports_hidden_docs_dir(tmp_path: Path) -> None:
    arch, zensical = make_project(tmp_path, docs_dir=".d4-docs")
    result = run_nav(
        "--arch", str(arch), "--zensical", str(zensical),
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_nav_validator_reports_missing_page(tmp_path: Path) -> None:
    arch, zensical = make_project(
        tmp_path, nav=["architecture/index.md"]
    )
    result = run_nav(
        "--arch", str(arch), "--zensical", str(zensical),
    )
    assert result.returncode == 1
    assert "D4 page missing from nav: architecture/L2.md" in result.stdout


def test_nav_validator_reports_docs_dir_mismatch(tmp_path: Path) -> None:
    arch, zensical = make_project(tmp_path, zensical_docs="other")
    result = run_nav(
        "--arch", str(arch), "--zensical", str(zensical),
    )
    assert result.returncode == 1
    assert "docs_dir mismatch" in result.stdout


def test_nav_validator_reports_missing_nav_file(tmp_path: Path) -> None:
    arch, zensical = make_project(tmp_path)
    (tmp_path / "docs" / "architecture" / "L2.md").unlink()
    result = run_nav(
        "--arch", str(arch), "--zensical", str(zensical),
    )
    assert result.returncode == 1
    assert "nav entry does not resolve" in result.stdout
