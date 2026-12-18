"""Default external-fill polish and the vendored classic theme (v2.3)."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from conftest import EXAMPLE_ARCH, run_compile  # noqa: E402

from d4_theme import (  # noqa: E402
    DEFAULT_THEME,
    contrast_ratio,
    default_theme,
    is_default_theme,
    load_theme,
    validate_theme_semantics,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
CLASSIC = REPO_ROOT / "themes" / "classic.yaml"


def test_default_external_fill_is_stronger_and_distinct() -> None:
    external = DEFAULT_THEME["palette"]["external"]
    component = DEFAULT_THEME["palette"]["container"]
    boundary = DEFAULT_THEME["palette"]["system_boundary"]
    assert external["fill"] == "#E2E8F0"
    assert external["fill"] not in (component["fill"], boundary["fill"])
    assert contrast_ratio(external["text"], external["fill"]) >= 4.5


def test_classic_theme_loads_and_validates() -> None:
    theme = load_theme(CLASSIC)
    validate_theme_semantics(theme)
    assert not is_default_theme(theme)
    assert theme["name"] == "classic"
    assert theme["shapes"]["component"] == "rectangle"
    assert theme["shapes"]["external"] == "rectangle"
    assert theme["canvas"]["background"] == "#FFFFFF"
    assert theme["palette"]["container"]["border_width"] == 2
    assert theme["palette"]["cross_boundary"]["width"] == 2
    assert not theme["typography"].get("font_family")


def test_classic_theme_reproduces_the_v1_look(tmp_path: Path) -> None:
    drawio = tmp_path / "classic-L2.drawio"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "drawio",
        "--level", "2", "--out", str(drawio), "--theme", str(CLASSIC),
    )
    assert result.returncode == 0, result.stderr
    text = drawio.read_text(encoding="utf-8")
    # v1.x palette and 2px element strokes.
    assert "fillColor=#DBEAFE;strokeColor=#1D4ED8;strokeWidth=2;" in text
    assert "fillColor=#F1F5F9;strokeColor=#475569;strokeWidth=2;" in text
    # Rectangle component/external shapes (no rounded=1 prefix).
    assert "rounded=0;fillColor=#F1F5F9" in text
    l3 = tmp_path / "classic-L3.drawio"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "drawio",
        "--level", "3", "--focus", "SYS-PAY.CNT-API", "--out", str(l3),
        "--theme", str(CLASSIC),
    )
    assert result.returncode == 0, result.stderr
    assert "rounded=0;fillColor=#F0F9FF" in l3.read_text(encoding="utf-8")
    assert 'background="#FFFFFF"' in text
    # No custom font stack.
    assert "fontFamily=" not in text


def test_classic_theme_plantuml_applies_cross_boundary_thickness(
        tmp_path: Path) -> None:
    puml = tmp_path / "classic-L2.puml"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "plantuml",
        "--level", "2", "--out", str(puml), "--theme", str(CLASSIC),
    )
    assert result.returncode == 0, result.stderr
    text = puml.read_text(encoding="utf-8")
    assert "$lineThickness=2" in text


def test_default_theme_plantuml_applies_cross_boundary_thickness(
        tmp_path: Path) -> None:
    puml = tmp_path / "default-L2.puml"
    result = run_compile(
        "render", "--arch", str(EXAMPLE_ARCH), "--target", "plantuml",
        "--level", "2", "--out", str(puml),
    )
    assert result.returncode == 0, result.stderr
    text = puml.read_text(encoding="utf-8")
    assert '$lineThickness=1.5' in text
    assert "skinparam backgroundColor #F8FAFC" in text


def test_default_theme_snapshot_unchanged_by_classic() -> None:
    theme = default_theme()
    assert is_default_theme(theme)
    assert load_theme(CLASSIC)["palette"]["external"]["fill"] == "#F1F5F9"
