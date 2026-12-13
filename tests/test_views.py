"""Tests for d4.views.yaml and named view rendering."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from conftest import REPO_ROOT, lint_json, run_compile, run_linter

import sys

sys.path.insert(0, str(REPO_ROOT / "tools"))

from d4_views import ViewError, filter_model, load_views  # noqa: E402

SIDECAR = """schema_version: "1.0"
system:
  id: SYS-VIEW
  name: View Test
  containers:
    - id: SYS-VIEW.CNT-A
      name: A
      type: service
      status: planned
    - id: SYS-VIEW.CNT-B
      name: B
      type: service
      status: planned
    - id: SYS-VIEW.CNT-C
      name: C
      type: service
      status: planned
  relationships:
    - id: REL-A-B-01
      source: SYS-VIEW.CNT-A
      target: SYS-VIEW.CNT-B
      label: Kafka call
      protocol: Kafka
      data_classification: public
      status: planned
    - id: REL-A-C-01
      source: SYS-VIEW.CNT-A
      target: SYS-VIEW.CNT-C
      label: HTTP call
      protocol: HTTP
      data_classification: internal
      status: planned
    - id: REL-B-C-01
      source: SYS-VIEW.CNT-B
      target: SYS-VIEW.CNT-C
      label: Old call
      protocol: Kafka
      data_classification: internal
      status: deprecated
"""

VIEWS = {
    "view_version": "1.0",
    "views": [
        {
            "id": "VIEW-L2-KAFKA",
            "name": "Kafka only",
            "sidecar": "system.arch.yaml",
            "level": 2,
            "format": "mermaid",
            "output": "views/L2-kafka.mmd",
            "include": {
                "protocols": ["Kafka"],
                "statuses": ["planned"],
            },
            "budget": {"warn_nodes": 10, "hard_nodes": 20},
        }
    ],
}


def make_project(tmp_path: Path) -> tuple[Path, Path, dict]:
    arch = tmp_path / "system.arch.yaml"
    arch.write_text(SIDECAR, encoding="utf-8")
    views_path = tmp_path / "d4.views.yaml"
    views_path.write_text(yaml.safe_dump(VIEWS, sort_keys=False), encoding="utf-8")
    return arch, views_path, VIEWS


def test_load_views(tmp_path: Path) -> None:
    _, views_path, _ = make_project(tmp_path)
    views = load_views(views_path)
    view = views.views["VIEW-L2-KAFKA"]
    assert view.level == 2
    assert view.include["protocols"] == ["Kafka"]


def test_duplicate_view_id_fails(tmp_path: Path) -> None:
    data = {"view_version": "1.0", "views": [VIEWS["views"][0], VIEWS["views"][0]]}
    path = tmp_path / "d4.views.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    with pytest.raises(ViewError, match="duplicate view"):
        load_views(path)


def test_filter_model_by_protocol_and_status(tmp_path: Path) -> None:
    arch, views_path, _ = make_project(tmp_path)
    view = load_views(views_path).views["VIEW-L2-KAFKA"]
    model = yaml.safe_load(arch.read_text(encoding="utf-8"))
    filtered = filter_model(model, view)
    rels = [rel["id"] for rel in filtered["system"]["relationships"]]
    assert rels == ["REL-A-B-01"]
    containers = [cnt["id"] for cnt in filtered["system"]["containers"]]
    assert containers == ["SYS-VIEW.CNT-A", "SYS-VIEW.CNT-B"]


def test_compiler_renders_named_view(tmp_path: Path) -> None:
    arch, views_path, _ = make_project(tmp_path)
    out = tmp_path / "view.mmd"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "mermaid",
        "--level", "2", "--out", str(out),
        "--view", "VIEW-L2-KAFKA", "--views", str(views_path),
    )
    assert result.returncode == 0, result.stderr
    text = out.read_text(encoding="utf-8")
    assert "REL-A-B-01" in text
    assert "REL-A-C-01" not in text
    assert "REL-B-C-01" not in text


def test_linter_validates_named_view(tmp_path: Path) -> None:
    arch, views_path, _ = make_project(tmp_path)
    out = tmp_path / "views" / "L2-kafka.mmd"
    result = run_compile(
        "render", "--arch", str(arch), "--target", "mermaid",
        "--level", "2", "--out", str(out),
        "--view", "VIEW-L2-KAFKA", "--views", str(views_path),
    )
    assert result.returncode == 0, result.stderr
    linted = run_linter(
        "--arch", str(arch), "--views", str(views_path), "--json"
    )
    assert linted.returncode == 0, linted.stdout + linted.stderr
    assert lint_json(linted)["summary"]["errors"] == 0


def test_compile_all_renders_views(tmp_path: Path) -> None:
    arch, views_path, _ = make_project(tmp_path)
    import subprocess

    result = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "scripts" / "compile-all.py"),
            "--arch", str(arch),
            "--views", str(views_path),
        ],
        capture_output=True,
        text=True,
        cwd=str(REPO_ROOT),
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert (tmp_path / "views" / "L2-kafka.mmd").exists()


def test_linter_reports_unloaded_view_sidecar(tmp_path: Path) -> None:
    arch, views_path, data = make_project(tmp_path)
    data["views"][0]["sidecar"] = "missing.arch.yaml"
    views_path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    linted = run_linter(
        "--arch", str(arch), "--views", str(views_path), "--json"
    )
    assert linted.returncode == 1
    assert "D4-L060" in [d["code"] for d in lint_json(linted)["diagnostics"]]
