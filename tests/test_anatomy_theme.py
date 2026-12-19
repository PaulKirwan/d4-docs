"""Anatomy candidate tokens and theme (v2.11)."""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from conftest import EXAMPLE_ARCH, run_compile  # noqa: E402

from d4_theme import (  # noqa: E402
    ThemeError,
    load_theme,
    theme_support_warnings,
    validate_theme_semantics,
)

ROOT = Path(__file__).resolve().parent.parent
CANDIDATE = ROOT / "themes" / "anatomy-candidate.yaml"


def _cells(path: Path) -> dict[str, ET.Element]:
    return {c.get("id"): c for c in ET.parse(path).iter("mxCell")}


def test_candidate_theme_loads_and_validates() -> None:
    theme = load_theme(CANDIDATE)
    validate_theme_semantics(theme)
    assert theme["name"] == "anatomy-candidate"
    assert theme["typography"]["id_size"] == 10
    assert theme["palette"]["id_text"] == "#64748B"
    assert theme["layout"]["label_align"] == "left"
    assert theme["edges"]["stroke"] == "#64748B"


def test_candidate_render_applies_anatomy_tokens(tmp_path: Path) -> None:
    out = tmp_path / "L2.drawio"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "drawio",
        "--level", "2", "--out", str(out), "--theme", str(CANDIDATE),
    )
    assert result.returncode == 0, result.stderr
    cells = _cells(out)
    value = cells["n-SYS_PAY_CNT_API"].get("value", "")
    # Small muted monospace ID, larger bold title, muted stereotype.
    assert 'font-family:monospace;font-size:10px;color:#64748B' in value
    assert "font-size:15px;font-weight:700" in value
    assert "[SYS-PAY.CNT-API]" in value
    style = cells["n-SYS_PAY_CNT_API"].get("style", "")
    assert "fillColor=#FFFFFF;strokeColor=#2563EB" in style
    assert "align=left;spacingLeft=12;spacingRight=12" in style
    edge_style = cells["e-rel-operator-api-01"].get("style", "")
    assert "strokeColor=#64748B;strokeWidth=1.25" in edge_style
    label_style = cells["e-rel-operator-api-01-label"].get("style", "")
    assert "labelBorderColor=#CBD5E1;labelBorderWidth=1" in label_style
    assert "background=\"#F1F5F9\"" in out.read_text(encoding="utf-8")


def test_default_theme_render_has_no_anatomy_spans() -> None:
    # The committed default-theme artifact continues to use plain labels.
    text = (ROOT / "examples/payment/diagrams/architecture-L2.drawio").read_text(
        encoding="utf-8")
    assert "<span" not in text


def test_unsupported_anatomy_tokens_warn_for_plantuml() -> None:
    theme = load_theme(CANDIDATE)
    warnings = theme_support_warnings(theme, "plantuml")
    assert any("anatomy tokens" in w for w in warnings), warnings


def test_id_text_contrast_is_validated() -> None:
    theme = load_theme(CANDIDATE)
    theme["palette"]["id_text"] = "#F1F5F9"  # same as the canvas
    try:
        validate_theme_semantics(theme)
    except ThemeError as exc:
        assert "id_text" in str(exc)
    else:
        raise AssertionError("low-contrast id_text should be rejected")
