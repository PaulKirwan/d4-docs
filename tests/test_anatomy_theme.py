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
    assert theme["layout"]["display_width"] == 688
    assert theme["layout"]["auto_node_height"] is True
    assert theme["layout"]["max_node_height"] == 136
    assert theme["edges"]["stroke"] == "#64748B"
    # v2.15 shape-level P2 items.
    assert theme["shapes"]["person"] == "avatar"
    assert theme["shapes"]["system_boundary"] == "header_band"
    assert theme["shapes"]["datastore"] == "rounded_rectangle"
    assert theme["shapes"]["cache"] == "rounded_rectangle"
    assert theme["shapes"]["corner_radius"] == 10
    assert theme["palette"]["system_boundary"]["band_fill"] == "#E2E8F0"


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
    assert "fillColor=#DBEAFE;strokeColor=#2563EB" in style
    assert "align=left;spacingLeft=12;spacingRight=12" in style
    edge_style = cells["e-rel-operator-api-01"].get("style", "")
    assert "strokeColor=#64748B;strokeWidth=1.25" in edge_style
    label_style = cells["e-rel-operator-api-01-label"].get("style", "")
    assert "labelBorderColor=#CBD5E1;labelBorderWidth=1" in label_style
    text = out.read_text(encoding="utf-8")
    assert "background=\"#F1F5F9\"" in text
    assert "display-width=688" in text
    # v2.15: swimlane boundary header band + padded title chip.
    boundary = cells["b-SYS_PAY"]
    bstyle = boundary.get("style", "")
    assert "shape=swimlane;" in bstyle
    assert "startSize=36;" in bstyle
    assert "fillColor=#E2E8F0;swimlaneFillColor=#FFFFFF" in bstyle
    assert "absoluteArcSize=1;arcSize=10;" in bstyle
    assert "border-radius:10px" in boundary.get("value", "")
    assert "[SYS-PAY] Payment Processing Platform" in boundary.get("value", "")
    # v2.15: shared radius on cards and flat datastore/cache cards.
    assert "rounded=1;absoluteArcSize=1;arcSize=10;" in style
    assert "shape=cylinder3" not in cells["n-SYS_PAY_CNT_LEDGER"].get(
        "style", "")
    assert "shape=cylinder3" not in cells["n-SYS_PAY_CNT_CACHE"].get(
        "style", "")
    # v2.15: avatar person renders as an inline-SVG image glyph.
    actor = cells["n-PER_OPERATOR"]
    assert actor.get("value", "") == ""
    assert "shape=image;" in actor.get("style", "")
    assert "image=data:image/svg+xml," in actor.get("style", "")
    assert "l-PER_OPERATOR" in cells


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


def test_candidate_class_tints_survive_monochrome() -> None:
    """056 item 1: every class fill is tinted at >= 1.05:1 vs the canvas so
    classes are distinguishable in greyscale/print."""
    from d4_theme import contrast_ratio
    theme = load_theme(CANDIDATE)
    canvas = theme["canvas"]["background"]
    palette = theme["palette"]
    for key in ("system_boundary", "container", "datastore", "queue",
                "cache", "component", "external", "person_internal",
                "person_external", "deprecated"):
        fill = palette[key]["fill"]
        assert contrast_ratio(fill, canvas) >= 1.05, (key, fill)
        assert contrast_ratio(palette[key]["text"], fill) >= 3.0, key


def test_auto_node_height_grows_and_caps() -> None:
    """056 item 3: auto_node_height grows a node to fit its wrapped label
    lines, capped by max_node_height."""
    from d4_theme import default_theme
    from d4_layout import node_heights

    entity = {
        "id": "SYS-X.CNT-A", "kind": "CNT", "name": "A",
        "type": "service", "status": "active",
        "tech_stack": ["VeryLongTechnologyName", "AnotherLongComponent",
                       "ThirdLongPlatformName", "FourthLongThing",
                       "FifthLongThing"],
    }
    theme = default_theme()
    base = node_heights([entity], theme, 100)
    assert base["SYS-X.CNT-A"] == 100

    theme["layout"].update({"auto_node_height": True,
                            "max_node_height": 160})
    grown = node_heights([entity], theme, 100)
    assert grown["SYS-X.CNT-A"] > 100
    assert grown["SYS-X.CNT-A"] <= 160

    theme["layout"]["max_node_height"] = 104
    capped = node_heights([entity], theme, 100)
    assert capped["SYS-X.CNT-A"] == 104


def test_actor_label_band_scales_with_body_size() -> None:
    """v2.12: actor slots clear the label at 14 px too."""
    from d4_theme import default_theme
    from d4_layout import actor_label_band, node_heights

    person = {"id": "PER-A", "kind": "PER", "name": "A",
              "type": "internal_person"}
    theme = default_theme()
    assert actor_label_band(person, 12.0) == 48
    assert actor_label_band(person, 14.0) == 56
    assert node_heights([person], theme, 100)["PER-A"] == 128
    theme["typography"]["body_size"] = 14
    assert node_heights([person], theme, 100)["PER-A"] == 136
