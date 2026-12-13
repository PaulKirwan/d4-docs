"""Deterministic layered layout tests (v1.3)."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import REPO_ROOT, run_compile

import sys

sys.path.insert(0, str(REPO_ROOT / "tools"))
sys.path.insert(0, str(REPO_ROOT / "tests"))

from d4_layout import layout_diagram  # noqa: E402
from d4_model import apply_defaults, render_view  # noqa: E402
from d4_theme import default_theme  # noqa: E402
from test_readability import high_density_l2, l3_model  # noqa: E402


def boxes_overlap(a, b) -> bool:
    return (a.x < b.right and b.x < a.right
            and a.y < b.bottom and b.y < a.bottom)


def edge_hits_node(layout, route) -> bool:
    points = [route.source_port, *route.points, route.target_port]
    for node_id, node in layout.nodes.items():
        if node.role == "boundary" or node_id in (route.source, route.target):
            continue
        box = node.box
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            if x1 == x2 and box.x < x1 < box.right \
                    and min(y1, y2) < box.bottom and max(y1, y2) > box.y:
                return True
            if y1 == y2 and box.y < y1 < box.bottom \
                    and min(x1, x2) < box.right and max(x1, x2) > box.x:
                return True
    return False


def build(model: dict, level: int, focus: str | None = None):
    apply_defaults(model)
    nodes, edges = render_view(model, level, focus)
    layout = layout_diagram(nodes, edges, level, focus, default_theme())
    return nodes, edges, layout


def test_layout_is_deterministic() -> None:
    model = high_density_l2()
    _, _, first = build(model, 2)
    _, _, second = build(high_density_l2(), 2)
    assert first == second


def test_dense_l2_has_no_overlaps_or_crossings() -> None:
    _, _, layout = build(high_density_l2(), 2)
    boxes = [node for node in layout.nodes.values()
             if node.role != "boundary"]
    for index, first in enumerate(boxes):
        for second in boxes[index + 1:]:
            assert not boxes_overlap(first.box, second.box), (
                first.id, second.id)
    for route in layout.edges:
        assert not edge_hits_node(layout, route), route


def test_dense_l2_uses_layers_and_fits_viewport() -> None:
    _, _, layout = build(high_density_l2(), 2)
    layers = {node.layer for node in layout.nodes.values()
              if node.role == "inner"}
    assert len(layers) >= 3
    assert layout.width <= 2400
    assert layout.height <= 1600


def test_l3_agents_fits_viewport() -> None:
    _, _, layout = build(l3_model(9, 4), 3, "SYS-L3.CNT-C00")
    assert layout.width <= 2400
    assert layout.height <= 1600
    for route in layout.edges:
        assert not edge_hits_node(layout, route), route


def test_l3_telemetry_is_not_a_single_column() -> None:
    _, _, layout = build(l3_model(20, 1), 3, "SYS-L3.CNT-C00")
    assert layout.width <= 2400
    assert layout.height <= 1600
    outer = [node for node in layout.nodes.values()
             if node.role == "outer"]
    assert len({node.box.x for node in outer}) >= 2


def test_drawio_emits_waypoints_and_ports(tmp_path: Path) -> None:
    model = high_density_l2()
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(yaml.safe_dump(model, sort_keys=False), encoding="utf-8")
    out = tmp_path / "L2.drawio"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "drawio",
        "--level", "2", "--out", str(out),
    )
    assert result.returncode == 0, result.stderr
    text = out.read_text(encoding="utf-8")
    assert '<Array as="points">' in text
    assert "exitX=" in text and "entryX=" in text
    assert "edgeLabel;" in text
    assert "labelBackgroundColor=#FFFFFF" in text


def test_geometry_reports_edge_through_node(tmp_path: Path) -> None:
    from d4_geometry import canvas_size, geometry_findings

    artifact = tmp_path / "geometry.drawio"
    artifact.write_text(
        """<mxfile><diagram><mxGraphModel><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="a" vertex="1" parent="1"><mxGeometry x="0" y="0" width="100" height="50" as="geometry"/></mxCell>
<mxCell id="b" vertex="1" parent="1"><mxGeometry x="300" y="0" width="100" height="50" as="geometry"/></mxCell>
<mxCell id="c" vertex="1" parent="1"><mxGeometry x="100" y="100" width="100" height="50" as="geometry"/></mxCell>
<mxCell id="e" edge="1" parent="1" source="a" target="b" style="exitX=1;exitY=0.5;entryX=0;entryY=0.5;">
  <mxGeometry relative="1" as="geometry"><Array as="points">
    <mxPoint x="100" y="125"/><mxPoint x="350" y="125"/><mxPoint x="350" y="25"/>
  </Array></mxGeometry>
</mxCell>
<mxCell id="e-label" value="label" style="edgeLabel;" vertex="1" parent="e"><mxGeometry x="0.5" relative="1" as="geometry"/></mxCell>
</root></mxGraphModel></diagram></mxfile>""",
        encoding="utf-8",
    )
    findings = geometry_findings(artifact)
    assert any(code == "D4-L059" and "passes through c" in message
               for code, _, message in findings)
    assert canvas_size(artifact) == (400, 150)


def test_compiled_views_have_no_geometry_errors(tmp_path: Path) -> None:
    from d4_geometry import geometry_findings

    for name, model, level, focus in [
        ("agents", l3_model(9, 4), 3, "SYS-L3.CNT-C00"),
        ("telemetry", l3_model(20, 1), 3, "SYS-L3.CNT-C00"),
    ]:
        arch = tmp_path / f"{name}.arch.yaml"
        arch.write_text(yaml.safe_dump(model, sort_keys=False),
                        encoding="utf-8")
        out = tmp_path / f"{name}.drawio"
        args = [
            "render", "--arch", str(arch), "--target", "drawio",
            "--level", str(level), "--out", str(out), "--focus", focus,
        ]
        result = run_compile(*args)
        assert result.returncode == 0, result.stderr
        errors = [finding for finding in geometry_findings(out)
                  if finding[1] == "error"]
        assert errors == []
