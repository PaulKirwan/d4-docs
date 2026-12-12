"""Theme provenance and drift checks."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

from conftest import lint_json, run_compile, run_linter

SIDECAR = """schema_version: "1.0"
system:
  id: SYS-THEME
  name: Theme Test
  render_targets:
    - format: mermaid
      output: diagram.mmd
      zoom_level: 1
  containers:
    - id: SYS-THEME.CNT-APP
      name: App
      type: service
      status: planned
"""


def make_theme(tmp_path: Path, name: str, fill: str) -> Path:
    path = tmp_path / f"{name}.yaml"
    path.write_text(
        yaml.safe_dump(
            {
                "theme_version": "1.0",
                "name": name,
                "palette": {"container": {"fill": fill, "text": "#FFFFFF"}},
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    return path


def make_project(tmp_path: Path) -> tuple[Path, Path]:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    theme = make_theme(tmp_path, "theme-a", "#111111")
    out = tmp_path / "diagram.mmd"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "mermaid",
        "--level", "1", "--out", str(out), "--theme", str(theme),
    )
    assert result.returncode == 0, result.stderr
    return arch, theme


def test_custom_theme_header_has_provenance(tmp_path: Path) -> None:
    _, theme = make_project(tmp_path)
    text = (tmp_path / "diagram.mmd").read_text(encoding="utf-8")
    assert "theme-name=theme-a" in text.splitlines()[0]
    assert re.search(r"theme-sha256=[0-9a-f]{64}", text.splitlines()[0])


def test_linter_accepts_matching_theme(tmp_path: Path) -> None:
    arch, theme = make_project(tmp_path)
    result = run_linter(
        "--arch", str(arch), "--theme", str(theme), "--json"
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "D4-L053" not in [d["code"] for d in lint_json(result)["diagnostics"]]


def test_linter_rejects_missing_theme_context(tmp_path: Path) -> None:
    arch, _ = make_project(tmp_path)
    result = run_linter("--arch", str(arch), "--json")
    assert result.returncode == 1
    assert "D4-L053" in [d["code"] for d in lint_json(result)["diagnostics"]]


def test_linter_rejects_wrong_theme(tmp_path: Path) -> None:
    arch, _ = make_project(tmp_path)
    other = make_theme(tmp_path, "theme-b", "#222222")
    result = run_linter(
        "--arch", str(arch), "--theme", str(other), "--json"
    )
    assert result.returncode == 1
    assert "D4-L053" in [d["code"] for d in lint_json(result)["diagnostics"]]


def test_linter_rejects_missing_theme_fields(tmp_path: Path) -> None:
    arch, theme = make_project(tmp_path)
    artifact = tmp_path / "diagram.mmd"
    text = artifact.read_text(encoding="utf-8")
    text = re.sub(r" theme-name=\S+ theme-sha256=[0-9a-f]{64}", "", text, count=1)
    artifact.write_text(text, encoding="utf-8")

    result = run_linter(
        "--arch", str(arch), "--theme", str(theme), "--json"
    )
    assert result.returncode == 1
    assert "D4-L053" in [d["code"] for d in lint_json(result)["diagnostics"]]


def test_linter_reads_theme_from_config(tmp_path: Path) -> None:
    arch, theme = make_project(tmp_path)
    (tmp_path / "d4.config.yaml").write_text(
        yaml.safe_dump(
            {"config_version": "1.0", "theme": theme.name},
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    result = run_linter("--arch", str(arch), "--json")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "D4-L053" not in [d["code"] for d in lint_json(result)["diagnostics"]]
