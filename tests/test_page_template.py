"""Generated page template (v2.8): 050 items 1-7."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from conftest import EXAMPLE_ARCH, run_compile  # noqa: E402


def compile_markdown(tmp_path: Path, level: int = 2, **kwargs) -> str:
    out = tmp_path / "page.md"
    args = ["render", "--arch", str(EXAMPLE_ARCH), "--target", "markdown",
            "--level", str(level), "--out", str(out)]
    for key, value in kwargs.items():
        args += [f"--{key.replace('_', '-')}", str(value)]
    result = run_compile(*args)
    assert result.returncode == 0, result.stderr
    return out.read_text(encoding="utf-8")


def test_title_is_name_first_with_id_chip(tmp_path: Path) -> None:
    text = compile_markdown(tmp_path, 2)
    lines = text.splitlines()
    titles = [line for line in lines if line.startswith("# ")]
    assert titles == ["# Payment Processing Platform — L2 Container View"]
    assert "**Traceability:** `SYS-PAY`" in text
    assert not any(line.startswith(f"# [SYS-PAY]") for line in lines)


def test_metadata_omits_focus_and_labels_mermaid(tmp_path: Path) -> None:
    text = compile_markdown(tmp_path, 2)
    assert "Focus:" not in text  # L2 has no focus
    assert "**Mermaid source:**" in text
    assert "Raw Mermaid" not in text


def test_focus_line_present_for_l3(tmp_path: Path) -> None:
    text = compile_markdown(tmp_path, 3, focus="SYS-PAY.CNT-API")
    assert "**Focus:** `SYS-PAY.CNT-API`" in text
    assert "**Traceability:** `SYS-PAY.CNT-API`" in text
    assert "# Payment Gateway API — L3 Component View" in text


def test_nodes_table_hooks_and_dropped_columns(tmp_path: Path) -> None:
    text = compile_markdown(tmp_path, 2)
    assert '<table class="d4-table">' in text
    assert '<td class="d4-id"><code>[EXT-STRIPE]</code></td>' in text
    # Status column is dropped when every row is active; Standards shows.
    assert "<th>Status</th>" not in text.split("## Relationships")[0]
    assert "<th>Standards</th>" in text
    # Human kind labels; no raw enum.
    assert "<td>External · External SaaS</td>" in text
    assert "external_saas" not in text


def test_relationships_are_flat_one_row_per_rel(tmp_path: Path) -> None:
    text = compile_markdown(tmp_path, 2)
    relationships = text.split("## Relationships", 1)[1]
    assert '<td class="d4-id"><code>[REL-OPERATOR-API-01]</code></td>' \
        in relationships
    # Endpoint name first, muted ID beneath.
    assert ('<span class="d4-muted"><code>[PER-OPERATOR]</code></span>'
            in relationships)
    # Aggregated groups expand: two rows for the two api→stripe rels.
    api_stripe = [line for line in relationships.splitlines()
                  if "REL-API-STRIPE" in line]
    assert len(api_stripe) == 2, api_stripe


def test_legend_section_renders_theme_chips(tmp_path: Path) -> None:
    text = compile_markdown(tmp_path, 2)
    legend = text.split("## Legend", 1)[1].split("## Nodes", 1)[0]
    assert 'class="d4-chip"' in legend
    assert "Container</span>" in legend
    assert "System boundary</span>" in legend
    # Payment L2 has a cross-boundary edge.
    assert "Cross-boundary" in legend


def test_named_view_name_lands_in_the_title(tmp_path: Path) -> None:
    """050 item 1: filtered views append the view name to the H1."""
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
    from d4_model import apply_defaults, render_view
    from d4_compile import render_markdown

    model = {
        "schema_version": "1.0",
        "system": {
            "id": "SYS-V",
            "name": "Viewed System",
            "containers": [
                {"id": "SYS-V.CNT-A", "name": "A", "type": "service",
                 "status": "planned"},
            ],
            "relationships": [],
        },
    }
    apply_defaults(model)
    nodes, edges = render_view(model, 2, None)
    text = render_markdown(
        nodes, edges, model, 2, None, arch_path=str(EXAMPLE_ARCH),
        out_path=str(tmp_path / "x.md"), view_name="data plane")
    assert "# Viewed System — L2 Container View — data plane" in text
    assert "**Named view:** data plane" in text


def test_technology_column_only_when_present(tmp_path: Path) -> None:
    """v2.10 (review 055 item 7): empty-column rule applies to every column."""
    l1 = compile_markdown(tmp_path, 1)
    nodes = l1.split("## Nodes", 1)[1].split("<tbody>", 1)[0]
    assert "<th>Technology</th>" not in nodes  # L1 externals/persons have none
    l2 = compile_markdown(tmp_path, 2)
    nodes2 = l2.split("## Nodes", 1)[1].split("<tbody>", 1)[0]
    assert "<th>Technology</th>" in nodes2  # containers carry tech_stack


def test_relationships_use_own_label_protocol_and_drop_constants() -> None:
    """v2.10 (055 item 8): one row per relationship with its own action and
    protocol; Sync/Status columns dropped when constant in the view."""
    from d4_compile import render_markdown
    from d4_model import apply_defaults, render_view
    import re

    model = {
        "schema_version": "1.0",
        "system": {
            "id": "SYS-T", "name": "T",
            "containers": [
                {"id": "SYS-T.CNT-A", "name": "A", "type": "service",
                 "status": "active"},
                {"id": "SYS-T.CNT-B", "name": "B", "type": "service",
                 "status": "active"},
            ],
            "relationships": [
                {"id": "REL-A-B-01", "source": "SYS-T.CNT-A",
                 "target": "SYS-T.CNT-B", "label": "First action",
                 "protocol": "HTTPS", "sync": True, "status": "active"},
                {"id": "REL-A-B-02", "source": "SYS-T.CNT-A",
                 "target": "SYS-T.CNT-B", "label": "Second action",
                 "protocol": "gRPC", "sync": True, "status": "active"},
            ],
        },
    }
    apply_defaults(model)
    nodes, edges = render_view(model, 2, None)
    text = render_markdown(
        nodes, edges, model, 2, None, arch_path="/tmp/x.arch.yaml",
        out_path="/tmp/x.md")
    rel = text.split("## Relationships", 1)[1]
    headers = re.findall(r"<th>([^<]*)</th>", rel)
    assert headers == ["Relationship", "From", "To", "Action", "Protocol"], \
        headers
    assert ">First action<" in rel and ">HTTPS<" in rel
    assert ">Second action<" in rel and ">gRPC<" in rel
    assert "First action; Second action" not in rel  # no aggregated action


def test_tables_are_wrapped_and_css_keeps_ids_unbroken(tmp_path: Path) -> None:
    """v2.10: tables scroll inside the content column; endpoint IDs stay on
    one line (review 055 item 9)."""
    root = Path(__file__).resolve().parent.parent
    css = (root / "templates" / "publishing" / "d4-docs.css").read_text(
        encoding="utf-8")
    assert ".d4-table-wrap" in css and "overflow-x: auto" in css
    assert ".d4-muted code" in css and "white-space: nowrap" in css
    text = compile_markdown(tmp_path)
    assert '<div class="d4-table-wrap">' in text
