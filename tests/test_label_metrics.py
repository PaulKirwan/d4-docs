"""Shared label metrics and 057/058 follow-ups (v2.13–v2.14)."""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from conftest import lint_json, run_compile, run_linter  # noqa: E402

from d4_geometry import geometry_findings  # noqa: E402
from d4_model import label_text_lines  # noqa: E402
from d4_theme import ThemeError, load_theme  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
CANDIDATE = REPO_ROOT / "themes" / "anatomy-candidate.yaml"


def _sandbox(tmp_path: Path, component_id: str) -> tuple[Path, Path, Path]:
    sidecar = {
        "schema_version": "1.0",
        "system": {
            "id": "SYS-SB",
            "name": "Sandbox",
            "render_targets": [{
                "format": "drawio", "output": "sb.drawio",
                "zoom_level": 3, "focus": "SYS-SB.CNT-APP",
            }],
            "containers": [{
                "id": "SYS-SB.CNT-APP", "name": "App", "type": "service",
                "status": "active",
                "components": [{
                    "id": component_id,
                    "name": "Regulatory Reporting Format Formatter Service",
                    "type": "module", "status": "active",
                    "tech_stack": ["Python", "FastAPI", "Pydantic",
                                   "PostgreSQL", "Redis", "Kafka",
                                   "OpenLineage", "Prometheus",
                                   "OpenTelemetry", "Zensical", "Docker",
                                   "Kubernetes"],
                }],
            }],
            "relationships": [],
        },
    }
    arch = tmp_path / "sb.arch.yaml"
    arch.write_text(yaml.safe_dump(sidecar, sort_keys=False), encoding="utf-8")
    theme = yaml.safe_load(CANDIDATE.read_text(encoding="utf-8"))
    theme["layout"].update({
        "node_width": 340, "node_height": 64,
        "auto_node_height": True, "max_node_height": 136,
    })
    theme_path = tmp_path / "sb.theme.yaml"
    theme_path.write_text(yaml.safe_dump(theme, sort_keys=False),
                          encoding="utf-8")
    artifact = tmp_path / "sb.drawio"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "drawio", "--level", "3",
        "--focus", "SYS-SB.CNT-APP", "--theme", str(theme_path),
        "--out", str(artifact),
    )
    assert result.returncode == 0, result.stderr
    return arch, theme_path, artifact


def test_auto_height_and_linter_wrap_identical_text(tmp_path: Path) -> None:
    """057 item 1: the layout's auto-height and D4-L058 wrap the same text
    with the same per-part font sizes, so no vertical warning remains."""
    _, _, artifact = _sandbox(tmp_path, "SYS-SB.CNT-APP.CMP-FORMATTER")
    cells = {c.get("id"): c for c in ET.parse(artifact).iter("mxCell")}
    box = cells["n-SYS_SB_CNT_APP_CMP_FORMATTER"].find("mxGeometry")
    assert int(box.get("height")) > 64  # auto height engaged
    findings = [f for f in geometry_findings(artifact)
                if f[0] == "D4-L058" and "wraps taller" in f[2]]
    assert findings == [], findings


def test_l058_width_reports_needed_width(tmp_path: Path) -> None:
    """057 item 2: the width warning states the width the label needs."""
    long_id = ("SYS-SB.CNT-APP."
               "CMP-REGULATORY-REPORT-FORMAT-AND-SUBMISSION-FORMATTER")
    _, _, artifact = _sandbox(tmp_path, long_id)
    findings = [f for f in geometry_findings(artifact)
                if f[0] == "D4-L058" and "wider than its box" in f[2]]
    assert findings, "expected a width warning for the 70-char ID"
    message = findings[0][2]
    assert "need ≥" in message and "vs 340 px" in message, message


def test_display_width_zero_is_rejected(tmp_path: Path) -> None:
    """057 item 3: display_width 0 silently disabled D4-L062; it is invalid."""
    theme_path = tmp_path / "zero.theme.yaml"
    theme_path.write_text(
        'theme_version: "1.0"\nname: zero\nlayout:\n  display_width: 0\n',
        encoding="utf-8")
    try:
        load_theme(theme_path)
    except ThemeError as exc:
        assert "display_width" in str(exc) or "0" in str(exc)
    else:
        raise AssertionError("display_width: 0 should be rejected")


def test_l062_hint_recommends_split_for_reader_theme(tmp_path: Path) -> None:
    """057 item 4: a 14 px theme's hint is split-only, not 'use a reader
    profile'."""
    sidecar = {
        "schema_version": "1.0",
        "system": {
            "id": "SYS-READ",
            "name": "Reader Test",
            "render_targets": [{
                "format": "drawio", "output": "diagram.drawio",
                "zoom_level": 2,
            }],
            "containers": [
                {"id": f"SYS-READ.CNT-{i:02d}", "name": f"Service {i:02d}",
                 "type": "service", "status": "planned"}
                for i in range(1, 7)
            ],
            "externals": [{"id": "EXT-DB", "name": "Database",
                           "type": "external_system"}],
            "relationships": [{
                "id": "REL-READ-DB-01", "source": "SYS-READ.CNT-01",
                "target": "EXT-DB", "label": "Query", "status": "planned",
            }],
        },
    }
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(yaml.safe_dump(sidecar, sort_keys=False), encoding="utf-8")
    reader = REPO_ROOT / "themes" / "reader.yaml"
    out = tmp_path / "diagram.drawio"
    assert run_compile(
        "render", "--arch", str(arch), "--target", "drawio",
        "--level", "2", "--out", str(out), "--theme", str(reader),
    ).returncode == 0
    result = run_linter("--arch", str(arch), "--theme", str(reader), "--json")
    diagnostics = lint_json(result)["diagnostics"]
    l062 = [d for d in diagnostics if d["code"] == "D4-L062"]
    assert l062, diagnostics
    assert "split the view" in l062[0]["message"]
    assert "reader profile" not in l062[0]["message"]


def test_l062_hint_keeps_reader_advice_for_body_12(tmp_path: Path) -> None:
    """The 14 px split-only hint does not replace the default body hint."""
    sidecar = {
        "schema_version": "1.0",
        "system": {
            "id": "SYS-READ",
            "name": "Reader Test",
            "render_targets": [{
                "format": "drawio", "output": "diagram.drawio",
                "zoom_level": 2,
            }],
            "containers": [
                {"id": f"SYS-READ.CNT-{i:02d}", "name": f"Service {i:02d}",
                 "type": "service", "status": "planned"}
                for i in range(1, 7)
            ],
            "externals": [{"id": "EXT-DB", "name": "Database",
                           "type": "external_system"}],
            "relationships": [{
                "id": "REL-READ-DB-01", "source": "SYS-READ.CNT-01",
                "target": "EXT-DB", "label": "Query", "status": "planned",
            }],
        },
    }
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(yaml.safe_dump(sidecar, sort_keys=False), encoding="utf-8")
    theme = tmp_path / "display.theme.yaml"
    theme.write_text(
        'theme_version: "1.0"\nname: display-only\nlayout:\n  display_width: 688\n',
        encoding="utf-8")
    out = tmp_path / "diagram.drawio"
    assert run_compile(
        "render", "--arch", str(arch), "--target", "drawio",
        "--level", "2", "--out", str(out), "--theme", str(theme),
    ).returncode == 0
    result = run_linter("--arch", str(arch), "--theme", str(theme), "--json")
    l062 = [d for d in lint_json(result)["diagnostics"]
            if d["code"] == "D4-L062"]
    assert l062, "expected a D4-L062 warning on the wide view"
    assert "reader profile" in l062[0]["message"]


def test_anatomy_width_uses_monospace_advance_and_node_padding(tmp_path: Path) -> None:
    """058 item 1: anatomy ID lines are monospace (0.6 em) at id_size, and
    the allowance is 2 x theme node_padding (12 for the candidate), not 16."""
    long_id = "SYS-SB.CNT-APP.CMP-" + "REGULATORY-FORMAT-SERVICE-SEGMENT-" + "X" * 20
    _, _, artifact = _sandbox(tmp_path, long_id)
    findings = [f for f in geometry_findings(artifact, body_size=12,
                                             label_padding=12)
                if f[0] == "D4-L058" and "wider than its box" in f[2]]
    assert findings, "expected a width warning for the long ID"
    rendered = f"[{long_id}]"
    expected = int(0.6 * 10 * len(rendered) + 2 * 12)
    assert f"need ≥ {expected} px" in findings[0][2], (findings[0][2], expected)
    # The theme's node_padding reaches geometry_findings through the linter.
    arch = tmp_path / "sb.arch.yaml"
    theme = tmp_path / "sb.theme.yaml"
    result = run_linter("--arch", str(arch), "--theme", str(theme), "--json")
    l058 = [d for d in lint_json(result)["diagnostics"]
            if d["code"] == "D4-L058" and "wider than its box" in d["message"]]
    assert l058 and f"need ≥ {expected} px" in l058[0]["message"], l058


def test_label_text_lines_marks_only_anatomy_ids_monospace(tmp_path: Path) -> None:
    """058 item 1: non-anatomy labels stay sans-serif at body size; anatomy
    ID lines carry monospace at id_size, other parts stay sans-serif."""
    entity = {
        "kind": "CMP", "id": "SYS-SB.CNT-APP.CMP-FORMATTER",
        "name": "Formatter", "type": "module", "status": "active",
    }
    plain = label_text_lines(entity, None)
    assert plain and all(size == 12 and not mono for _, size, mono in plain)
    anatomy = yaml.safe_load(CANDIDATE.read_text(encoding="utf-8"))
    styled = label_text_lines(entity, anatomy)
    id_text = f"[{entity['id']}]"
    id_lines = [line for line in styled if line[0] == id_text]
    assert id_lines == [(id_text, 10.0, True)], styled
    others = [line for line in styled if line[0] != id_text]
    assert len(others) >= 2
    assert all(not mono for _, _, mono in others)


def test_width_allowance_scales_with_label_padding(tmp_path: Path) -> None:
    """058 item 1: wider node_padding increases the needed width by 2x."""
    long_id = "SYS-SB.CNT-APP.CMP-" + "Y" * 50
    _, _, artifact = _sandbox(tmp_path, long_id)
    def needed(pad: float) -> str:
        for code, _, message in geometry_findings(artifact, body_size=12,
                                                  label_padding=pad):
            if code == "D4-L058" and "wider than its box" in message:
                return message
        raise AssertionError("expected a width warning")
    narrow = needed(8)
    wide = needed(20)
    def px(message: str) -> int:
        return int(message.split("need ≥ ")[1].split(" px")[0])
    assert px(wide) - px(narrow) == 24
