"""Structural checks for compiled Draw.io artifacts."""

from __future__ import annotations

import re
from pathlib import Path

from conftest import lint_json, run_compile, run_linter

SIDECAR = """schema_version: "1.0"
system:
  id: SYS-DRAW
  name: Draw Test
  render_targets:
    - format: drawio
      output: diagram.drawio
      zoom_level: 2
  containers:
    - id: SYS-DRAW.CNT-APP
      name: App
      type: service
      status: planned
  externals:
    - id: EXT-DB
      name: Database
      type: external_system
  relationships:
    - id: REL-APP-DB-01
      source: SYS-DRAW.CNT-APP
      target: EXT-DB
      label: Query
      status: planned
"""


def compile_fixture(tmp_path: Path) -> tuple[Path, Path]:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    artifact = tmp_path / "diagram.drawio"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "drawio",
        "--level", "2", "--out", str(artifact),
    )
    assert result.returncode == 0, result.stderr
    return arch, artifact


def lint(arch: Path):
    return run_linter("--arch", str(arch), "--json")


def codes(result) -> list[str]:
    return [d["code"] for d in lint_json(result)["diagnostics"]]


def test_valid_drawio_has_no_structural_errors(tmp_path: Path) -> None:
    arch, _ = compile_fixture(tmp_path)
    result = lint(arch)
    assert result.returncode == 0, result.stdout + result.stderr
    assert not any(code.startswith("D4-L05") for code in codes(result))


def test_boundary_label_is_top_aligned(tmp_path: Path) -> None:
    """The boundary title must not sit on top of the child nodes."""
    _, artifact = compile_fixture(tmp_path)
    text = artifact.read_text(encoding="utf-8")
    match = re.search(r'<mxCell id="b-SYS_DRAW"[^>]*>', text)
    assert match is not None
    assert "verticalAlign=top" in match.group(0)


def test_dangling_edge_endpoint_is_reported(tmp_path: Path) -> None:
    arch, artifact = compile_fixture(tmp_path)
    text = artifact.read_text(encoding="utf-8")
    text = text.replace('source="n-SYS_DRAW_CNT_APP"', 'source="missing-cell"')
    artifact.write_text(text, encoding="utf-8")

    result = lint(arch)
    assert result.returncode == 1
    assert "D4-L050" in codes(result)


def test_missing_parent_is_reported(tmp_path: Path) -> None:
    arch, artifact = compile_fixture(tmp_path)
    text = artifact.read_text(encoding="utf-8")
    text = re.sub(
        r'(id="b-SYS_DRAW"[^>]*parent=")1(")',
        r"\1missing-parent\2",
        text,
        count=1,
    )
    artifact.write_text(text, encoding="utf-8")

    result = lint(arch)
    assert result.returncode == 1
    assert "D4-L051" in codes(result)


def test_duplicate_cell_id_is_reported(tmp_path: Path) -> None:
    arch, artifact = compile_fixture(tmp_path)
    text = artifact.read_text(encoding="utf-8")
    text = text.replace(
        "</root>",
        '        <mxCell id="n-EXT_DB" vertex="1" parent="1"/>\n      </root>',
        1,
    )
    artifact.write_text(text, encoding="utf-8")

    result = lint(arch)
    assert result.returncode == 1
    assert "D4-L052" in codes(result)
