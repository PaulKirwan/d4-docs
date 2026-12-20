"""v2.15 shape-level anatomy tokens: avatar actors, boundary header band,
shared corner radius, flat datastore/cache cards (data-platform 049/057)."""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from conftest import run_compile  # noqa: E402

from d4_layout import actor_glyph_size, node_heights  # noqa: E402
from d4_theme import (  # noqa: E402
    ThemeError,
    default_theme,
    load_theme,
    validate_theme_semantics,
)

ROOT = Path(__file__).resolve().parent.parent
CANDIDATE = ROOT / "themes" / "anatomy-candidate.yaml"


def _cells(path: Path) -> dict[str, ET.Element]:
    return {c.get("id"): c for c in ET.parse(path).iter("mxCell")}


def _person_sidecar(tmp_path: Path) -> Path:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-A\n"
        "  name: Avatar Test\n"
        "  render_targets:\n"
        "    - format: drawio\n"
        "      output: diagram.drawio\n"
        "      zoom_level: 2\n"
        "  containers:\n"
        "    - id: SYS-A.CNT-APP\n"
        "      name: App\n"
        "      type: service\n"
        "      status: planned\n"
        "  persons:\n"
        "    - id: PER-OP\n"
        "      name: Operator\n"
        "      type: internal_person\n"
        "  relationships:\n"
        "    - id: REL-OP-APP-01\n"
        "      source: PER-OP\n"
        "      target: SYS-A.CNT-APP\n"
        "      label: Uses\n"
        "      status: planned\n",
        encoding="utf-8")
    return arch


def _theme_copy(tmp_path: Path, **updates) -> Path:
    theme = yaml.safe_load(CANDIDATE.read_text(encoding="utf-8"))
    for key, value in updates.items():
        if isinstance(value, dict):
            theme.setdefault(key, {}).update(value)
        else:
            theme[key] = value
    path = tmp_path / "theme.yaml"
    path.write_text(yaml.safe_dump(theme, sort_keys=False), encoding="utf-8")
    return path


def test_avatar_actor_glyph_and_slot(tmp_path: Path) -> None:
    theme = load_theme(CANDIDATE)
    assert actor_glyph_size(theme) == (40, 48)
    person = {"id": "PER-OP", "kind": "PER", "name": "Operator",
              "type": "internal_person"}
    # 40x48 glyph + 3 label lines (48 px) = 96; max(64, 96) = 96.
    assert node_heights([person], theme, 64)["PER-OP"] == 96
    # Default theme keeps the 40x80 stick-figure glyph slot (128).
    default = default_theme()
    assert actor_glyph_size(default) == (40, 80)
    assert node_heights([person], default, 100)["PER-OP"] == 128

    arch = _person_sidecar(tmp_path)
    out = tmp_path / "diagram.drawio"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "drawio", "--level", "2",
        "--out", str(out), "--theme", str(CANDIDATE),
    )
    assert result.returncode == 0, result.stderr
    cells = _cells(out)
    actor = cells["n-PER_OP"]
    assert actor.get("value", "") == ""
    style = actor.get("style", "")
    assert "shape=image;" in style and "imageAspect=0;" in style
    assert "image=data:image/svg+xml," in style
    geo = actor.find("mxGeometry")
    assert (geo.get("width"), geo.get("height")) == ("40", "48")
    assert "l-PER_OP" in cells
    # The label cell starts directly below the shorter avatar glyph.
    label_geo = cells["l-PER_OP"].find("mxGeometry")
    assert float(label_geo.get("height")) > 0
    # Edge port fractions stay glyph-relative: the 100 px slot bottom over
    # the 48 px avatar glyph is exitY = 2.083333.
    edge = next(c for c in cells.values()
                if c.get("id") == "e-rel-op-app-01")
    edge_style = edge.get("style", "")
    assert "entryX=0.500000;" in edge_style
    assert "exitY=2.083333;" in edge_style


def test_boundary_header_band_keeps_layout_geometry(tmp_path: Path) -> None:
    arch = ROOT / "examples" / "payment" / "system.arch.yaml"
    default_out = tmp_path / "default.drawio"
    candidate_out = tmp_path / "candidate.drawio"
    for theme, out in ((None, default_out), (CANDIDATE, candidate_out)):
        args = ["render", "--arch", str(arch), "--target", "drawio",
                "--level", "2", "--out", str(out)]
        if theme is not None:
            args += ["--theme", str(theme)]
        result = run_compile(*args)
        assert result.returncode == 0, result.stderr
    default_cells = _cells(default_out)
    candidate_cells = _cells(candidate_out)
    assert "shape=swimlane" not in default_cells["b-SYS_PAY"].get("style", "")
    assert "verticalAlign=top;" in default_cells["b-SYS_PAY"].get("style", "")
    # Header band occupies the layout's reserved 36 px title strip; boundary
    # and child geometry are identical across themes.
    for cell_id in ("b-SYS_PAY", "n-SYS_PAY_CNT_API"):
        d = default_cells[cell_id].find("mxGeometry")
        c = candidate_cells[cell_id].find("mxGeometry")
        assert (d.get("x"), d.get("y"), d.get("width"), d.get("height")) == \
               (c.get("x"), c.get("y"), c.get("width"), c.get("height"))


def test_corner_radius_only_applies_to_rounded_shapes(tmp_path: Path) -> None:
    arch = _person_sidecar(tmp_path)
    # Use the example with datastore/queue/cache classes.
    example = ROOT / "examples" / "payment" / "system.arch.yaml"
    out = tmp_path / "diagram.drawio"
    result = run_compile(
        "render", "--arch", str(example), "--target", "drawio", "--level", "2",
        "--out", str(out), "--theme", str(CANDIDATE),
    )
    assert result.returncode == 0, result.stderr
    cells = _cells(out)
    # Rounded cards share the absolute 10 px radius.
    assert "absoluteArcSize=1;arcSize=10;" in cells["n-SYS_PAY_CNT_API"].get("style", "")
    assert "absoluteArcSize=1;arcSize=10;" in cells["n-SYS_PAY_CNT_LEDGER"].get("style", "")
    # Hexagon queue keeps its shape and gets no radius.
    queue = cells["n-SYS_PAY_CNT_EVENTS"].get("style", "")
    assert "shape=hexagon;" in queue
    assert "absoluteArcSize" not in queue
    # Sharp rectangle shapes stay sharp even with corner_radius set.
    theme = _theme_copy(tmp_path, shapes={
        "person": "rectangle", "system_boundary": "boundary",
        "container": "rectangle", "datastore": "rectangle",
        "cache": "rectangle", "component": "rectangle",
        "corner_radius": 8,
    })
    out2 = tmp_path / "rect.drawio"
    result = run_compile(
        "render", "--arch", str(example), "--target", "drawio", "--level", "2",
        "--out", str(out2), "--theme", str(theme),
    )
    assert result.returncode == 0, result.stderr
    cells2 = _cells(out2)
    comp = cells2["n-SYS_PAY_CNT_API"].get("style", "")
    assert "rounded=0;" in comp and "absoluteArcSize" not in comp
    # Rounded rectangles pick up the shared 8 px radius.
    theme2 = _theme_copy(tmp_path, shapes={"corner_radius": 8})
    out3 = tmp_path / "r8.drawio"
    result = run_compile(
        "render", "--arch", str(example), "--target", "drawio", "--level", "2",
        "--out", str(out3), "--theme", str(theme2),
    )
    assert result.returncode == 0, result.stderr
    assert "absoluteArcSize=1;arcSize=8;" in _cells(out3)[
        "n-SYS_PAY_CNT_API"].get("style", "")


def test_band_fill_contrast_is_validated() -> None:
    theme = load_theme(CANDIDATE)
    theme["palette"]["system_boundary"]["band_fill"] = "#0F172A"
    try:
        validate_theme_semantics(theme)
    except ThemeError as exc:
        assert "band_fill" in str(exc)
    else:
        raise AssertionError("low-contrast band_fill should be rejected")
