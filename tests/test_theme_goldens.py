"""Committed custom-theme goldens for Mermaid, Draw.io, and PlantUML."""

from __future__ import annotations

from pathlib import Path

import pytest

from conftest import REPO_ROOT, run_compile

FIXTURE = REPO_ROOT / "tests" / "fixtures" / "theme"
ARCH = FIXTURE / "system.arch.yaml"
THEME = FIXTURE / "acme.theme.yaml"
EXPECTED = FIXTURE / "expected"

GOLDENS = [
    ("mermaid", 2, None, "L2.mmd"),
    ("drawio", 2, None, "L2.drawio"),
    ("plantuml", 2, None, "L2.puml"),
    ("mermaid", 3, "SYS-THEME.CNT-APP", "L3-app.mmd"),
]


@pytest.mark.parametrize("target,level,focus,filename", GOLDENS)
def test_custom_theme_golden(
    tmp_path: Path, target: str, level: int, focus: str | None, filename: str
) -> None:
    out = tmp_path / filename
    args = [
        "render", "--arch", str(ARCH), "--target", target,
        "--level", str(level), "--out", str(out), "--theme", str(THEME),
    ]
    if focus:
        args += ["--focus", focus]
    result = run_compile(*args)
    assert result.returncode == 0, result.stderr
    assert out.read_text(encoding="utf-8") == (
        EXPECTED / filename
    ).read_text(encoding="utf-8")


def test_custom_theme_header_is_in_goldens() -> None:
    for _, _, _, filename in GOLDENS:
        head = "\n".join(
            (EXPECTED / filename).read_text(encoding="utf-8").splitlines()[:3]
        )
        assert "theme-name=fixture" in head
        assert "theme-sha256=" in head


def test_fixture_covers_every_visual_class() -> None:
    text = "\n".join(
        (EXPECTED / filename).read_text(encoding="utf-8")
        for _, _, _, filename in GOLDENS
    )
    # One distinctive fill/stroke pair per class defined in the fixture theme.
    for color in (
        "#FFFFFF", "#EEEEEE", "#DDDDDD", "#CCCCCC", "#BBBBBB",
        "#AAAAAA", "#999999", "#888888", "#777777", "#666666",
        "#0000FF",
    ):
        assert color in text, color
