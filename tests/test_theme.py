"""Tests for the v1.1 diagram theme model."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from conftest import EXAMPLE_ARCH, REPO_ROOT, run_compile, run_linter

import sys

sys.path.insert(0, str(REPO_ROOT / "tools"))

from d4_config import load_config  # noqa: E402
from d4_theme import (  # noqa: E402
    DEFAULT_THEME,
    ThemeError,
    default_theme,
    is_default_theme,
    load_theme,
    resolve_theme_path,
    theme_name,
    theme_sha256,
)


def write_theme(tmp_path: Path, data: dict) -> Path:
    path = tmp_path / "acme.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def test_default_theme_matches_the_v2_1_palette() -> None:
    theme = default_theme()
    assert theme["palette"]["container"]["fill"] == "#EFF6FF"
    assert theme["palette"]["component"]["border_width"] == 1.25
    assert theme["palette"]["cross_boundary"]["stroke"] == "#DC2626"
    assert theme["typography"]["font_family"][0] == "Inter"
    assert theme["canvas"]["background"] == "#F8FAFC"
    assert theme["shapes"]["component"] == "rounded_rectangle"
    assert theme["edges"]["async_arrow"] == "open"
    assert is_default_theme(theme)
    assert theme_name(theme) == "default"


def test_partial_theme_merges_over_default(tmp_path: Path) -> None:
    path = write_theme(
        tmp_path,
        {
            "theme_version": "1.0",
            "name": "acme",
            "palette": {"container": {"fill": "#FFFFFF"}},
        },
    )
    theme = load_theme(path)
    assert theme["palette"]["container"]["fill"] == "#FFFFFF"
    assert theme["palette"]["container"]["stroke"] == (
        DEFAULT_THEME["palette"]["container"]["stroke"]
    )
    assert theme_name(theme) == "acme"
    assert not is_default_theme(theme)


def test_theme_hash_is_stable_and_changes_with_overrides(tmp_path: Path) -> None:
    assert theme_sha256(default_theme()) == theme_sha256(default_theme())
    path = write_theme(
        tmp_path,
        {
            "theme_version": "1.0",
            "name": "acme",
            "palette": {"container": {"fill": "#FFFFFF"}},
        },
    )
    assert theme_sha256(load_theme(path)) != theme_sha256(default_theme())


def test_unknown_theme_key_fails(tmp_path: Path) -> None:
    path = write_theme(
        tmp_path,
        {"theme_version": "1.0", "name": "bad", "bogus": True},
    )
    with pytest.raises(ThemeError, match="Additional properties"):
        load_theme(path)


def test_invalid_color_fails(tmp_path: Path) -> None:
    path = write_theme(
        tmp_path,
        {"theme_version": "1.0", "name": "bad", "palette": {"container": {"fill": "red"}}},
    )
    with pytest.raises(ThemeError):
        load_theme(path)


def test_unsupported_extends_fails(tmp_path: Path) -> None:
    path = write_theme(
        tmp_path,
        {"theme_version": "1.0", "name": "bad", "extends": "other"},
    )
    with pytest.raises(ThemeError, match="extends"):
        load_theme(path)


def test_missing_theme_file_fails(tmp_path: Path) -> None:
    with pytest.raises(ThemeError, match="not found"):
        load_theme(tmp_path / "missing.yaml")


def test_low_contrast_theme_fails(tmp_path: Path) -> None:
    path = write_theme(
        tmp_path,
        {
            "theme_version": "1.0",
            "name": "low-contrast",
            "palette": {
                "container": {"fill": "#000000", "text": "#010101"},
            },
        },
    )
    with pytest.raises(ThemeError, match="contrast"):
        load_theme(path)


def test_locked_semantic_token_fails(tmp_path: Path) -> None:
    path = write_theme(
        tmp_path,
        {
            "theme_version": "1.0",
            "name": "bad-arrow",
            "edges": {"async_arrow": "filled"},
        },
    )
    with pytest.raises(ThemeError, match="async_arrow"):
        load_theme(path)


def test_cli_theme_overrides_config_theme() -> None:
    assert resolve_theme_path("./config.yaml", "./cli.yaml") == "./cli.yaml"
    assert resolve_theme_path("./config.yaml", None) == "./config.yaml"
    assert resolve_theme_path(None, None) is None


def test_config_loads_theme_path(tmp_path: Path) -> None:
    theme = write_theme(
        tmp_path,
        {"theme_version": "1.0", "name": "acme"},
    )
    config_path = tmp_path / "d4.config.yaml"
    config_path.write_text(
        yaml.safe_dump(
            {
                "config_version": "1.0",
                "theme": "acme.yaml",
                "src": ["src"],
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    config = load_config(config_path)
    assert config.theme == str(theme.resolve())


def test_default_theme_file_matches_builtin() -> None:
    path = REPO_ROOT / "templates" / "project" / "themes" / "default.yaml"
    assert theme_sha256(load_theme(path)) == theme_sha256(default_theme())


def test_default_theme_typography_and_canvas_are_applied(tmp_path: Path) -> None:
    out_mmd = tmp_path / "L2.mmd"
    out_drawio = tmp_path / "L2.drawio"
    out_puml = tmp_path / "L2.puml"
    assert run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "mermaid",
        "--level", "2", "--out", str(out_mmd),
    ).returncode == 0
    mermaid = out_mmd.read_text(encoding="utf-8")
    assert "font-family:Inter,Segoe UI" in mermaid
    assert run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "drawio",
        "--level", "2", "--out", str(out_drawio),
    ).returncode == 0
    drawio = out_drawio.read_text(encoding="utf-8")
    assert "fontFamily=Inter,Segoe UI" in drawio
    assert 'background="#F8FAFC"' in drawio
    assert run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "plantuml",
        "--level", "2", "--out", str(out_puml),
    ).returncode == 0
    puml = out_puml.read_text(encoding="utf-8")
    assert "skinparam defaultFontName Inter" in puml
    assert "skinparam backgroundColor #F8FAFC" in puml


def test_compiler_accepts_theme_and_reports_it(tmp_path: Path) -> None:
    theme = write_theme(
        tmp_path,
        {
            "theme_version": "1.0",
            "name": "acme",
            "palette": {"container": {"fill": "#FFFFFF"}},
        },
    )
    out = tmp_path / "L1.mmd"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "mermaid",
        "--level", "1", "--out", str(out), "--theme", str(theme), "--json",
    )
    assert result.returncode == 0, result.stderr
    assert '"theme": "acme"' in result.stdout


def test_compiler_rejects_missing_theme(tmp_path: Path) -> None:
    out = tmp_path / "L1.mmd"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "mermaid",
        "--level", "1", "--out", str(out),
        "--theme", str(tmp_path / "missing.yaml"),
    )
    assert result.returncode == 2
    assert "theme file not found" in result.stderr


def test_linter_rejects_missing_theme(tmp_path: Path) -> None:
    result = run_linter(
        "--arch", str(EXAMPLE_ARCH),
        "--theme", str(tmp_path / "missing.yaml"),
        "--json",
    )
    assert result.returncode == 2
    assert "theme file not found" in result.stderr
