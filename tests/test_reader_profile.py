"""Reader-first sizing profile (v2.6): display-width provenance and D4-L062."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from conftest import EXAMPLE_ARCH, REPO_ROOT, run_compile, run_linter  # noqa: E402

READER = REPO_ROOT / "themes" / "reader.yaml"


def test_reader_theme_declares_display_width_in_header(tmp_path: Path) -> None:
    out = tmp_path / "L1.mmd"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "mermaid",
        "--level", "1", "--out", str(out), "--theme", str(READER),
    )
    assert result.returncode == 0, result.stderr
    header = out.read_text(encoding="utf-8").splitlines()[0]
    assert "theme-name=reader" in header
    assert "display-width=688" in header


def test_default_theme_header_has_no_display_width(tmp_path: Path) -> None:
    out = tmp_path / "L1.mmd"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "mermaid",
        "--level", "1", "--out", str(out),
    )
    assert result.returncode == 0, result.stderr
    header = out.read_text(encoding="utf-8").splitlines()[0]
    assert "display-width" not in header


def reader_sidecar(tmp_path: Path, containers: int) -> Path:
    """Sidecar with a declared drawio L2 target and N containers."""
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-READ\n"
        "  name: Reader Test\n"
        "  render_targets:\n"
        "    - format: drawio\n"
        "      output: diagram.drawio\n"
        "      zoom_level: 2\n"
        "  containers:\n"
        + "".join(
            f"    - id: SYS-READ.CNT-{i:02d}\n      name: Service {i:02d}\n"
            "      type: service\n      status: planned\n"
            for i in range(1, containers + 1))
        + "  externals:\n"
        "    - id: EXT-DB\n      name: Database\n"
        "      type: external_system\n"
        "  relationships:\n"
        "    - id: REL-READ-DB-01\n      source: SYS-READ.CNT-01\n"
        "      target: EXT-DB\n      label: Query\n      status: planned\n",
        encoding="utf-8")
    artifact = tmp_path / "diagram.drawio"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "drawio",
        "--level", "2", "--out", str(artifact), "--theme", str(READER),
    )
    assert result.returncode == 0, result.stderr
    return arch


def test_linter_reader_budget_warning(tmp_path: Path) -> None:
    """A wide view under a declared display width warns below 9 px effective."""
    arch = reader_sidecar(tmp_path, 6)
    result = run_linter("--arch", str(arch), "--theme", str(READER), "--json")
    diagnostics = json.loads(result.stdout)["diagnostics"]
    l062 = [d for d in diagnostics if d["code"] == "D4-L062"]
    assert l062, diagnostics
    assert "effective body font size" in l062[0]["message"]


def test_linter_reader_budget_passes_small_views(tmp_path: Path) -> None:
    arch = reader_sidecar(tmp_path, 2)
    result = run_linter(
        "--arch", str(arch), "--theme", str(READER), "--json")
    diagnostics = json.loads(result.stdout)["diagnostics"]
    # The narrow view keeps 14 px text above 9 px at a 688 px column.
    assert not [d for d in diagnostics if d["code"] == "D4-L062"], diagnostics


def test_display_width_header_drift_is_reported(tmp_path: Path) -> None:
    out = tmp_path / "L1.mmd"
    assert run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "mermaid",
        "--level", "1", "--out", str(out), "--theme", str(READER),
    ).returncode == 0
    text = out.read_text(encoding="utf-8").replace(
        "display-width=688", "display-width=800")
    out.write_text(text, encoding="utf-8")
    result = run_linter(
        "--arch", str(EXAMPLE_ARCH), "--theme", str(READER), "--json")
    diagnostics = json.loads(result.stdout)["diagnostics"]
    assert any(d["code"] == "D4-L020" and "display-width" in d["message"]
               for d in diagnostics), diagnostics


def test_density_viewport_scales_with_body_size() -> None:
    import sys
    sys.path.insert(0, str(REPO_ROOT / "tools"))
    from d4_readability import density_findings

    # A 2600 px view breaches the 12 px hard viewport (2400) but fits the
    # 14 px scaled viewport (2800).
    findings = density_findings(2, 5, 5, width=2600, height=1000,
                                body_size=14.0)
    assert not any("viewport" in m for _, m in findings), findings
    findings = density_findings(2, 5, 5, width=2600, height=1000,
                                body_size=12.0)
    assert any("viewport" in m for _, m in findings), findings


def test_canvas_size_includes_edge_label_boxes(tmp_path: Path) -> None:
    import sys
    sys.path.insert(0, str(REPO_ROOT / "tools"))
    from d4_geometry import canvas_size

    artifact = tmp_path / "labels.drawio"
    artifact.write_text(
        '<mxfile host="d4"><diagram id="d4" name="t"><mxGraphModel><root>'
        '<mxCell id="0"/><mxCell id="1" parent="0"/>'
        '<mxCell id="n-a" value="A" style="rounded=0;" vertex="1" parent="1">'
        '<mxGeometry x="0" y="0" width="100" height="40" as="geometry"/>'
        "</mxCell>"
        '<mxCell id="n-b" value="B" style="rounded=0;" vertex="1" parent="1">'
        '<mxGeometry x="300" y="0" width="100" height="40" as="geometry"/>'
        "</mxCell>"
        '<mxCell id="e" style="edgeStyle=orthogonalEdgeStyle;" edge="1" '
        'parent="1" source="n-a" target="n-b">'
        '<mxGeometry relative="1" as="geometry"/>'
        "</mxCell>"
        '<mxCell id="e-label" value="'
        + "x" * 100 +
        '" style="edgeLabel;" vertex="1" parent="e">'
        '<mxGeometry x="0.0" relative="1" as="geometry"/>'
        "</mxCell>"
        "</root></mxGraphModel></diagram></mxfile>",
        encoding="utf-8")
    # Without the label the canvas ends at 400; the 100-character label
    # centred between the nodes extends ~325 px past the midpoint (200).
    width, _ = canvas_size(artifact)
    assert width > 500.0, width
