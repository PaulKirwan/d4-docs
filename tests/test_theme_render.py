"""Custom theme rendering across every adapter."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import EXAMPLE_ARCH, run_compile

CUSTOM_THEME = {
    "theme_version": "1.0",
    "name": "acme",
    "palette": {
        "container": {
            "fill": "#111111",
            "stroke": "#222222",
            "text": "#FFFFFF",
        },
        "cross_boundary": {
            "stroke": "#0055AA",
            "text": "#0055AA",
        },
    },
    "layout": {
        "node_width": 300,
        "node_height": 120,
    },
    "typography": {
        "font_family": ["TestFont", "sans-serif"],
    },
    "canvas": {
        "background": "#FAFAFA",
    },
}


def write_theme(tmp_path: Path) -> Path:
    path = tmp_path / "acme.yaml"
    path.write_text(yaml.safe_dump(CUSTOM_THEME, sort_keys=False), encoding="utf-8")
    return path


def render(tmp_path: Path, target: str, level: int = 2) -> str:
    theme = write_theme(tmp_path)
    out = tmp_path / f"out-{target}"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", target,
        "--level", str(level), "--out", str(out), "--theme", str(theme),
    )
    assert result.returncode == 0, result.stderr
    return out.read_text(encoding="utf-8")


def test_mermaid_applies_palette_and_cross_boundary_theme(tmp_path: Path) -> None:
    text = render(tmp_path, "mermaid")
    assert "fill:#111111" in text
    assert "stroke:#222222" in text
    assert "color:#FFFFFF" in text
    assert "stroke:#0055AA" in text
    assert "font-family:TestFont,sans-serif" in text


def test_drawio_applies_palette_layout_and_canvas(tmp_path: Path) -> None:
    text = render(tmp_path, "drawio")
    assert "fillColor=#111111" in text
    assert "strokeColor=#222222" in text
    assert "fontColor=#FFFFFF" in text
    assert "strokeColor=#0055AA" in text
    assert 'width="300"' in text
    assert 'height="120"' in text
    assert 'background="#FAFAFA"' in text
    assert "fontFamily=TestFont,sans-serif" in text


def test_plantuml_applies_palette_and_cross_boundary_theme(tmp_path: Path) -> None:
    text = render(tmp_path, "plantuml")
    assert '$bgColor="#111111"' in text
    assert '$borderColor="#222222"' in text
    assert '$fontColor="#FFFFFF"' in text
    assert '$lineColor="#0055AA"' in text
    assert "skinparam defaultFontName TestFont" in text
    assert "skinparam backgroundColor #FAFAFA" in text


def test_structurizr_applies_palette_and_cross_boundary_theme(tmp_path: Path) -> None:
    text = render(tmp_path, "structurizr")
    assert 'background "#111111"' in text
    assert 'stroke "#222222"' in text
    assert 'color "#FFFFFF"' in text
    assert 'color "#0055AA"' in text


def test_markdown_embeds_themed_mermaid(tmp_path: Path) -> None:
    text = render(tmp_path, "markdown")
    assert "fill:#111111" in text
    assert "stroke:#0055AA" in text


def test_architecture_index_embeds_themed_mermaid(tmp_path: Path) -> None:
    text = render(tmp_path, "architecture-index", level=1)
    assert "fill:#111111" in text
    assert "font-family:TestFont,sans-serif" in text


def test_unsupported_theme_tokens_warn_instead_of_failing_silently(
    tmp_path: Path,
) -> None:
    theme = write_theme(tmp_path)
    out = tmp_path / "warn.mmd"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "mermaid",
        "--level", "2", "--out", str(out), "--theme", str(theme),
    )
    assert result.returncode == 0, result.stderr
    assert "warning: layout tokens are not applied to Mermaid" in result.stderr
    assert "warning: canvas background is not applied to Mermaid" in result.stderr


def test_drawio_does_not_warn_for_supported_layout(tmp_path: Path) -> None:
    theme = write_theme(tmp_path)
    out = tmp_path / "drawio.drawio"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "drawio",
        "--level", "2", "--out", str(out), "--theme", str(theme),
    )
    assert result.returncode == 0, result.stderr
    assert "layout tokens are not applied" not in result.stderr


def test_structurizr_rounds_relationship_thickness(tmp_path: Path) -> None:
    text = render(tmp_path, "structurizr")
    assert "thickness 2" in text
    assert "thickness 1.5" not in text


def test_default_theme_still_matches_committed_goldens(tmp_path: Path) -> None:
    out = tmp_path / "default.mmd"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "mermaid",
        "--level", "2", "--out", str(out),
    )
    assert result.returncode == 0, result.stderr
    golden = EXAMPLE_ARCH.parent / "diagrams" / "architecture-L2.mmd"
    assert out.read_text(encoding="utf-8") == golden.read_text(encoding="utf-8")
