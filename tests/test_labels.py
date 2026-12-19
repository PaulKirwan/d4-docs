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
