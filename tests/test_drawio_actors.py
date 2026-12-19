"""Draw.io actor glyphs render at fixed size with a companion label cell.

Covers the v2.1.1 fix for stretched `umlActor` nodes (contract §7.1): the
glyph keeps a draw.io-native 40x80 box, the four-part label moves to an
`l-<id>` text cell spanning the layout box, and actor-edge ports use
compensating fractions that resolve to the original layout-box port points.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from conftest import (  # noqa: E402
    REPO_ROOT,
    lint_json,
    run_compile,
    run_linter,
)

from d4_geometry import geometry_findings, parse_drawio  # noqa: E402

SIDECAR = """schema_version: "1.0"
system:
  id: SYS-ACTOR
  name: Actor Test
  render_targets:
    - format: drawio
      output: diagram-L2.drawio
      zoom_level: 2
    - format: drawio
      output: diagram-L1.drawio
      zoom_level: 1
  containers:
    - id: SYS-ACTOR.CNT-API
      name: API
      type: service
      status: planned
  persons:
    - id: PER-OP
      name: Operator
      type: internal_person
  relationships:
    - id: REL-OP-API-01
      source: PER-OP
      target: SYS-ACTOR.CNT-API
      label: Uses
      status: planned
"""


def compile_fixture(tmp_path: Path, level: int) -> tuple[Path, Path]:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    artifact = tmp_path / f"diagram-L{level}.drawio"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "drawio",
        "--level", str(level), "--out", str(artifact),
    )
    assert result.returncode == 0, result.stderr
    return arch, artifact


def test_actor_glyph_and_label_cells(tmp_path: Path) -> None:
    _, artifact = compile_fixture(tmp_path, 2)
    vertices, _ = parse_drawio(artifact)
    glyph = vertices["n-PER_OP"]
    label = vertices["l-PER_OP"]
    # Fixed-size glyph, horizontally centered, top-aligned in the node box.
    assert glyph.box.width == 40
    assert glyph.box.height == 80
    assert glyph.value == ""
    # Companion label cell keeps the full layout box width.
    assert label.box.width == 240
    assert "[PER-OP]" in label.value
    assert glyph.box.cx == label.box.cx
    assert label.box.y == glyph.box.bottom
    text = artifact.read_text(encoding="utf-8")
    assert 'id="n-PER_OP"' in text and "shape=umlActor" in text
    assert 'id="l-PER_OP"' in text
    assert "text;html=1;whiteSpace=wrap;align=center;verticalAlign=top;" in text


def test_actor_bottom_port_resolves_to_layout_box(tmp_path: Path) -> None:
    _, artifact = compile_fixture(tmp_path, 1)
    text = artifact.read_text(encoding="utf-8")
    # The actor slot is 80 (glyph) + 48 (three label lines) = 128 high; the
    # bottom port of that slot against an 80-high glyph: exitY is 128/80 =
    # 1.6, not clamped, so draw.io attaches at the slot bottom — below the
    # label text.
    assert "exitY=1.600000" in text
    vertices, edges = parse_drawio(artifact)
    edge = next(e for e in edges if e.id == "e-rel-op-api-01")
    glyph = vertices["n-PER_OP"]
    label = vertices["l-PER_OP"]
    assert edge.points[0] == (glyph.box.cx, glyph.box.y + 128)
    # The port sits below the label text, never inside it.
    assert label.box.bottom <= edge.points[0][1]


def test_actor_slot_expands_for_small_layout_boxes(tmp_path: Path) -> None:
    theme = tmp_path / "small.theme.yaml"
    theme.write_text(
        "theme_version: \"1.0\"\nname: small\nlayout:\n  node_height: 60\n",
        encoding="utf-8")
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    artifact = tmp_path / "small.drawio"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "drawio",
        "--level", "2", "--out", str(artifact), "--theme", str(theme),
    )
    assert result.returncode == 0, result.stderr
    vertices, _ = parse_drawio(artifact)
    glyph = vertices["n-PER_OP"]
    label = vertices["l-PER_OP"]
    # The slot grows to hold glyph + label even when node_height is small.
    assert glyph.box.height == 80
    assert glyph.box.width == 40
    assert label.box.height >= 3 * 16
    assert label.box.y == glyph.box.bottom
    assert label.box.bottom == label.box.y + label.box.height


def test_actor_lint_clean(tmp_path: Path) -> None:
    arch, artifact = compile_fixture(tmp_path, 2)
    result = run_linter("--arch", str(arch), "--json")
    diagnostics = lint_json(result)["diagnostics"]
    structural = {"D4-L040", "D4-L041", "D4-L050", "D4-L051",
                  "D4-L052", "D4-L057", "D4-L058", "D4-L059", "D4-L061"}
    assert not [d for d in diagnostics if d["code"] in structural], diagnostics


def test_non_actor_person_stays_single_cell(tmp_path: Path) -> None:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    artifact = tmp_path / "custom.drawio"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "drawio",
        "--level", "2", "--out", str(artifact),
        "--theme", str(REPO_ROOT / "tests" / "fixtures" / "theme" / "acme.theme.yaml"),
    )
    assert result.returncode == 0, result.stderr
    text = artifact.read_text(encoding="utf-8")
    # person: rectangle themes keep the label on the node cell.
    assert "shape=umlActor" not in text
    assert 'id="l-PER_OP"' not in text
    node = next(line for line in text.splitlines() if 'id="n-PER_OP"' in line)
    assert "[PER-OP]" in node


def test_dense_actor_views_have_no_geometry_errors(tmp_path: Path) -> None:
    """051 follow-up: slot-height changes must not silently create overlaps.

    An actor-bearing L2 with several containers, persons, and relationships
    must lint free of placement errors under the default theme.
    """
    arch = tmp_path / "system.arch.yaml"
    containers = "".join(
        f"    - id: SYS-A.CNT-{i}\n"
        f"      name: Service {i}\n"
        "      type: service\n"
        "      status: planned\n"
        for i in ("ALPHA", "BETA", "GAMMA"))
    arch.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-A\n"
        "  name: Dense Actors\n"
        "  render_targets:\n"
        "    - format: drawio\n"
        "      output: diagram.drawio\n"
        "      zoom_level: 2\n"
        f"  containers:\n{containers}"
        "  persons:\n"
        "    - id: PER-OP\n      name: Operator\n"
        "      type: internal_person\n"
        "    - id: PER-ADMIN\n      name: Administrator\n"
        "      type: internal_person\n"
        "  relationships:\n"
        "    - id: REL-OP-ALPHA-01\n      source: PER-OP\n"
        "      target: SYS-A.CNT-ALPHA\n      label: Uses\n"
        "      status: planned\n"
        "    - id: REL-OP-BETA-01\n      source: PER-OP\n"
        "      target: SYS-A.CNT-BETA\n      label: Configures\n"
        "      status: planned\n"
        "    - id: REL-ADMIN-GAMMA-01\n      source: PER-ADMIN\n"
        "      target: SYS-A.CNT-GAMMA\n      label: Administers\n"
        "      status: planned\n"
        "    - id: REL-ALPHA-BETA-01\n      source: SYS-A.CNT-ALPHA\n"
        "      target: SYS-A.CNT-BETA\n      label: Calls\n"
        "      status: planned\n"
        "    - id: REL-BETA-GAMMA-01\n      source: SYS-A.CNT-BETA\n"
        "      target: SYS-A.CNT-GAMMA\n      label: Enqueues\n"
        "      status: planned\n",
        encoding="utf-8")
    artifact = tmp_path / "diagram.drawio"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "drawio",
        "--level", "2", "--out", str(artifact),
    )
    assert result.returncode == 0, result.stderr
    findings = geometry_findings(artifact)
    errors = [f for f in findings if f[1] == "error"]
    assert errors == [], errors
