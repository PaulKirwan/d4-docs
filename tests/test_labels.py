"""Label placement, truncation, and wide-theme geometry tests (v1.3.1)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import REPO_ROOT, run_compile

import sys

sys.path.insert(0, str(REPO_ROOT / "tools"))
sys.path.insert(0, str(REPO_ROOT / "tests"))

from d4_geometry import geometry_findings, parse_drawio  # noqa: E402
from test_readability import l3_model  # noqa: E402


def wide_theme(tmp_path: Path, width: int) -> Path:
    path = tmp_path / f"wide-{width}.theme.yaml"
    path.write_text(
        "theme_version: \"1.0\"\n"
        f"name: wide-{width}\n"
        "extends: default\n"
        "layout:\n"
        f"  node_width: {width}\n",
        encoding="utf-8",
    )
    return path


def compile_model(tmp_path: Path, model: dict, level: int,
                  focus: str | None = None,
                  theme: Path | None = None) -> Path:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(yaml.safe_dump(model, sort_keys=False), encoding="utf-8")
    out = tmp_path / f"L{level}.drawio"
    args = [
        "render", "--arch", str(arch), "--target", "drawio",
        "--level", str(level), "--out", str(out),
    ]
    if focus:
        args += ["--focus", focus]
    if theme:
        args += ["--theme", str(theme)]
    result = run_compile(*args)
    assert result.returncode == 0, result.stderr
    return out


def long_label_model() -> dict:
    return {
        "schema_version": "1.0",
        "system": {
            "id": "SYS-LABEL",
            "name": "Label Test",
            "containers": [
                {"id": "SYS-LABEL.CNT-A", "name": "A", "type": "service",
                 "status": "planned"},
                {"id": "SYS-LABEL.CNT-B", "name": "B", "type": "service",
                 "status": "planned"},
            ],
            "relationships": [{
                "id": "REL-A-B-01",
                "source": "SYS-LABEL.CNT-A",
                "target": "SYS-LABEL.CNT-B",
                "label": (
                    "This is a deliberately very long relationship action "
                    "label that must be truncated for readability"
                ),
                "status": "planned",
            }],
        },
    }


def test_long_label_is_truncated_with_full_tooltip(tmp_path: Path) -> None:
    out = compile_model(tmp_path, long_label_model(), 2)
    text = out.read_text(encoding="utf-8")
    assert "…" in text
    assert "tooltip=" in text
    assert "deliberately very long relationship action" in text


def test_l3_agents_wide_theme_has_no_label_overlaps(tmp_path: Path) -> None:
    for width in (280, 340):
        out = compile_model(
            tmp_path, l3_model(9, 4), 3, "SYS-L3.CNT-C00",
            wide_theme(tmp_path, width),
        )
        findings = geometry_findings(out)
        errors = [finding for finding in findings
                  if finding[0] == "D4-L061"]
        assert errors == [], (width, errors)


def test_wide_theme_has_no_non_orthogonal_error(tmp_path: Path) -> None:
    out = compile_model(
        tmp_path, l3_model(9, 4), 3, "SYS-L3.CNT-C00",
        wide_theme(tmp_path, 340),
    )
    findings = geometry_findings(out)
    assert not any(
        finding[0] == "D4-L059" and "non-orthogonal" in finding[2]
        for finding in findings
    )


def test_label_offset_is_parsed(tmp_path: Path) -> None:
    artifact = tmp_path / "offset.drawio"
    artifact.write_text(
        """<mxfile><diagram><mxGraphModel><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="a" vertex="1" parent="1"><mxGeometry x="0" y="0" width="100" height="50" as="geometry"/></mxCell>
<mxCell id="b" vertex="1" parent="1"><mxGeometry x="300" y="0" width="100" height="50" as="geometry"/></mxCell>
<mxCell id="e" edge="1" parent="1" source="a" target="b" style="exitX=1;exitY=0.5;entryX=0;entryY=0.5;">
  <mxGeometry relative="1" as="geometry"/>
</mxCell>
<mxCell id="e-label" value="label" style="edgeLabel;" vertex="1" parent="e">
  <mxGeometry x="0.5" relative="1" as="geometry"><mxPoint x="12" y="-8" as="offset"/></mxGeometry>
</mxCell>
</root></mxGraphModel></diagram></mxfile>""",
        encoding="utf-8",
    )
    _, edges = parse_drawio(artifact)
    assert edges[0].label_offset == (12.0, -8.0)


def test_geometry_tolerates_fractional_port_rounding(tmp_path: Path) -> None:
    artifact = tmp_path / "rounding.drawio"
    artifact.write_text(
        """<mxfile><diagram><mxGraphModel><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="a" vertex="1" parent="1"><mxGeometry x="1600" y="380" width="340" height="60" as="geometry"/></mxCell>
<mxCell id="b" vertex="1" parent="1"><mxGeometry x="2000" y="380" width="340" height="60" as="geometry"/></mxCell>
<mxCell id="e" edge="1" parent="1" source="a" target="b" style="exitX=0.676471;exitY=0.4339;entryX=0;entryY=0.4339;">
  <mxGeometry relative="1" as="geometry"><Array as="points"><mxPoint x="1940" y="406.034"/><mxPoint x="2000" y="406.034"/></Array></mxGeometry>
</mxCell>
</root></mxGraphModel></diagram></mxfile>""",
        encoding="utf-8",
    )
    findings = geometry_findings(artifact)
    assert not any(
        finding[0] == "D4-L059" and "non-orthogonal" in finding[2]
        for finding in findings
    )


def test_edge_label_position_uses_mxgraph_range(tmp_path: Path) -> None:
    artifact = tmp_path / "positions.drawio"
    artifact.write_text(
        """<mxfile><diagram><mxGraphModel><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="a" vertex="1" parent="1"><mxGeometry x="100" y="100" width="100" height="50" as="geometry"/></mxCell>
<mxCell id="b" vertex="1" parent="1"><mxGeometry x="500" y="100" width="100" height="50" as="geometry"/></mxCell>
<mxCell id="e0" edge="1" parent="1" source="a" target="b"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e0-l" value="zero" style="edgeLabel;" vertex="1" parent="e0"><mxGeometry x="0" relative="1" as="geometry"/></mxCell>
<mxCell id="e1" edge="1" parent="1" source="a" target="b"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e1-l" value="half" style="edgeLabel;" vertex="1" parent="e1"><mxGeometry x="0.5" relative="1" as="geometry"/></mxCell>
<mxCell id="e2" edge="1" parent="1" source="a" target="b"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e2-l" value="minus" style="edgeLabel;" vertex="1" parent="e2"><mxGeometry x="-0.5" relative="1" as="geometry"/></mxCell>
</root></mxGraphModel></diagram></mxfile>""",
        encoding="utf-8",
    )
    _, edges = parse_drawio(artifact)
    positions = {edge.id: edge.label_position for edge in edges}
    assert positions["e0"] == 0.5
    assert positions["e1"] == 0.75
    assert positions["e2"] == 0.25


def test_label_avoids_other_edge_segments() -> None:
    from types import SimpleNamespace
    from d4_compile import choose_label_position

    route = SimpleNamespace(
        source_port=(0, 100), points=((200, 100),), target_port=(200, 100))
    layout = SimpleNamespace(nodes={}, boundary=None)
    ratio, dx, dy, shared = choose_label_position(
        route, layout, 40, 20, [], [(100, 60, 100, 140)])
    x, y = 200 * ratio, 100.0
    cx, cy = x + dx, y + dy
    left, top = cx - 20, cy - 10
    right, bottom = cx + 20, cy + 10
    assert not (left < 100 < right and top < 140 and bottom > 60)
    # No obstacles: the first fallback candidate (the midpoint) is clear.
    assert choose_label_position(route, layout, 40, 20) == \
        (0.5, 0.0, 0.0, False)


def test_label_fallback_never_shares_a_placed_anchor() -> None:
    """v2.6.1: the last-resort pass must not co-locate two labels."""
    from types import SimpleNamespace

    from d4_compile import choose_label_position
    from d4_layout import Box

    route = SimpleNamespace(
        source_port=(0, 100), points=((200, 100),), target_port=(200, 100))
    # Node walls above and below the path corridor: every node-aware slot is
    # blocked, and the placed label blocks the corridor at the midpoint.
    layout = SimpleNamespace(nodes={
        "a": SimpleNamespace(box=Box(0, 0, 400, 90), role="outer"),
        "b": SimpleNamespace(box=Box(0, 110, 400, 200), role="outer"),
    }, boundary=None)
    placed = [Box(160, 90, 80, 20)]
    ratio, dx, dy, shared = choose_label_position(
        route, layout, 40, 20, placed)
    cx, cy = 200.0 * ratio + dx, 100.0 + dy
    # The new label (40x20 at cx,cy) must not overlap the placed label box.
    assert not (cx - 20 < 240 and cx + 20 > 160
                and cy - 10 < 110 and cy + 10 > 90), (cx, cy, shared)
    assert shared is False


def test_shared_anchor_is_reported_when_nothing_clears() -> None:
    from types import SimpleNamespace

    from d4_compile import choose_label_position
    from d4_layout import Box

    route = SimpleNamespace(
        source_port=(0, 100), points=((200, 100),), target_port=(200, 100))
    layout = SimpleNamespace(nodes={
        "a": SimpleNamespace(box=Box(0, 0, 400, 90), role="outer"),
        "b": SimpleNamespace(box=Box(0, 110, 400, 300), role="outer"),
    }, boundary=None)
    # One placed label blankets the entire candidate space, so no candidate
    # can clear it and the midpoint fallback is shared (warned by the
    # caller).
    placed = [Box(-100, -300, 700, 800)]
    ratio, dx, dy, shared = choose_label_position(
        route, layout, 40, 20, placed)
    assert (ratio, dx, dy, shared) == (0.5, 0.0, 0.0, True)


def _slot_fixture(walls):
    """Route along y=100 with a list of wall boxes as the only nodes."""
    from types import SimpleNamespace

    route = SimpleNamespace(
        source_port=(0, 100), points=((600, 100),), target_port=(600, 100))
    nodes = {f"wall-{i}": SimpleNamespace(box=box, role="outer")
             for i, box in enumerate(walls)}
    layout = SimpleNamespace(nodes=nodes, boundary=None)
    return route, layout


def test_place_edge_label_widens_offsets_before_compacting() -> None:
    from d4_compile import place_edge_label
    from d4_layout import Box

    # Tunnel 40 px tall centred at y=496: reachable only after ~12 label
    # heights of offset (well beyond the ±2-height wide rungs).
    route, layout = _slot_fixture([
        Box(-1000, -2000, 3000, 2476),  # above, ends y=476
        Box(-1000, 516, 3000, 1500),    # below, starts y=516
    ])
    full = ["A" * 30, "B" * 30]  # height 32 at 12 px
    compact = ["[REL-X]"]
    lines, ratio, dx, dy, degraded = place_edge_label(
        route, layout, full, compact, [], [], 1.0)
    assert lines == full
    assert 390 <= abs(dy) <= 402, dy  # inside the tunnel, far beyond the wide cap
    assert degraded is False


def test_place_edge_label_compacts_when_full_cannot_fit() -> None:
    from d4_compile import place_edge_label
    from d4_layout import Box

    # Tunnel only 20 px tall (centred y=380): a 32 px full label can never
    # fit, but the compact ID-only label (16 px) fits at 20 compact steps.
    route, layout = _slot_fixture([
        Box(-1000, -2000, 3000, 2370),  # above, ends y=370
        Box(-1000, 390, 3000, 1500),    # below, starts y=390
    ])
    full = ["A" * 30, "B" * 30]
    compact = ["C" * 20]
    lines, ratio, dx, dy, degraded = place_edge_label(
        route, layout, full, compact, [], [], 1.0)
    assert lines == compact
    assert abs(dy) >= 280 - 1, dy
    assert degraded is False


def test_place_edge_label_reports_degraded_when_nothing_fits() -> None:
    from d4_compile import place_edge_label
    from d4_layout import Box

    route, layout = _slot_fixture([
        Box(-2000, -2000, 5000, 4000),  # everything is blocked
    ])
    full = ["A" * 30, "B" * 30]
    compact = ["[REL-X]"]
    lines, ratio, dx, dy, degraded = place_edge_label(
        route, layout, full, compact, [], [], 1.0)
    assert lines == compact
    assert degraded is True


def _endpoint_label_xml(offset_x: float, ratio_x: float) -> str:
    return (
        '<mxfile host="d4"><diagram id="d4" name="t"><mxGraphModel><root>'
        '<mxCell id="0"/><mxCell id="1" parent="0"/>'
        '<mxCell id="n-a" value="A" style="rounded=0;" vertex="1" parent="1">'
        '<mxGeometry x="0" y="0" width="100" height="40" as="geometry"/>'
        "</mxCell>"
        '<mxCell id="n-b" value="B" style="rounded=0;" vertex="1" parent="1">'
        '<mxGeometry x="400" y="0" width="100" height="40" as="geometry"/>'
        "</mxCell>"
        '<mxCell id="e" style="edgeStyle=orthogonalEdgeStyle;exitX=1;exitY=0.5;'
        'entryX=0;entryY=0.5;" edge="1" parent="1" source="n-a" target="n-b">'
        '<mxGeometry relative="1" as="geometry"/></mxCell>'
        f'<mxCell id="e-label" value="[REL-A-B-01] Action" style="edgeLabel;" '
        'vertex="1" parent="e">'
        f'<mxGeometry x="{ratio_x}" relative="1" as="geometry">'
        f'<mxPoint x="{offset_x}" y="0" as="offset"/></mxGeometry></mxCell>'
        "</root></mxGraphModel></diagram></mxfile>"
    )


def test_l061_flags_label_over_own_endpoint_text(tmp_path: Path) -> None:
    """v2.9.1 (review 054): a label covering its own endpoint's text band is
    a D4-L061 error, not invisible to the gate."""
    artifact = tmp_path / "own-endpoint.drawio"
    # Ratio 0 (path start x=100) with offset -50 puts the label over node A.
    artifact.write_text(_endpoint_label_xml(-50.0, -1.0), encoding="utf-8")
    findings = geometry_findings(artifact)
    assert any(code == "D4-L061" and "n-a text" in message
               for code, _, message in findings), findings


def test_l061_ignores_label_clear_of_endpoint_text(tmp_path: Path) -> None:
    artifact = tmp_path / "clear-endpoint.drawio"
    # Midpoint (x=250) between the two nodes: clear of both text bands.
    artifact.write_text(_endpoint_label_xml(0.0, 0.0), encoding="utf-8")
    findings = geometry_findings(artifact)
    assert not any(code == "D4-L061" for code, _, _ in findings), findings


def test_last_resort_avoids_endpoint_boxes_when_possible() -> None:
    """v2.9.1: the degraded fallback prefers slots clear of the edge's
    endpoints (054) while still not co-locating labels."""
    from d4_compile import choose_label_position
    from d4_layout import Box

    route, layout = _slot_fixture([
        Box(-2000, -2000, 5000, 4000),  # all rungs blocked: degraded path
    ])
    avoid = [Box(0, 60, 600, 80)]  # endpoint covering the corridor at y=60..140
    ratio, dx, dy, shared = choose_label_position(
        route, layout, 120, 32, (), (), offset_cap=8, avoid=avoid)
    assert shared is False
    cx, cy = 600.0 * ratio + dx, 100.0 + dy
    box = Box(cx - 60, cy - 16, 120, 32)
    assert not (box.x < avoid[0].right and avoid[0].x < box.right
                and box.y < avoid[0].bottom and avoid[0].y < box.bottom)


def test_l058_flags_label_wrapped_taller_than_box(tmp_path: Path) -> None:
    """v2.10 (review 055 item 5): D4-L058 also checks vertical fit."""
    def xml(lines: int, height: int) -> str:
        value = "&lt;br&gt;".join(["line"] * lines)
        return (
            '<mxfile host="d4"><diagram id="d4" name="t"><mxGraphModel><root>'
            '<mxCell id="0"/><mxCell id="1" parent="0"/>'
            f'<mxCell id="n-a" value="{value}" style="rounded=0;" '
            'vertex="1" parent="1">'
            f'<mxGeometry x="0" y="0" width="340" height="{height}" '
            'as="geometry"/></mxCell>'
            "</root></mxGraphModel></diagram></mxfile>"
        )

    tall = tmp_path / "tall.drawio"
    tall.write_text(xml(8, 100), encoding="utf-8")
    findings = geometry_findings(tall)
    assert any(code == "D4-L058" and "wraps taller" in message
               for code, _, message in findings), findings

    fits = tmp_path / "fits.drawio"
    fits.write_text(xml(3, 100), encoding="utf-8")
    findings = geometry_findings(fits)
    assert not any("wraps taller" in message
                   for code, _, message in findings), findings


def test_canvas_size_counts_negative_extents(tmp_path: Path) -> None:
    """v2.10: canvas_size spans min..max, so labels left of the origin count."""
    from d4_geometry import canvas_size

    artifact = tmp_path / "negative.drawio"
    # Label value "[REL-A-B-01] Action" = 19 chars * 6.5 = 123.5 px wide,
    # centred at source port x=100 with offset -150 -> left edge -111.75.
    artifact.write_text(_endpoint_label_xml(-150.0, -1.0), encoding="utf-8")
    width, _ = canvas_size(artifact)
    assert width >= 500 + 100, width  # 500 (max) + negative extent
