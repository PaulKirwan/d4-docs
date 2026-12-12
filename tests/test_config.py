"""Tests for d4.config.yaml loading and linter root resolution."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from conftest import REPO_ROOT, lint_json, run_linter

import sys

sys.path.insert(0, str(REPO_ROOT / "tools"))

from d4_config import (  # noqa: E402
    ConfigError,
    discover_config,
    load_config,
    resolve_roots,
)


def write_config(tmp_path: Path, content: dict, name: str = "d4.config.yaml") -> Path:
    path = tmp_path / name
    path.write_text(yaml.safe_dump(content, sort_keys=False), encoding="utf-8")
    return path


def write_sidecar(tmp_path: Path) -> Path:
    sidecar = tmp_path / "system.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-CFG\n"
        "  name: Config Test\n"
        "  containers:\n"
        "    - id: SYS-CFG.CNT-APP\n"
        "      name: App\n"
        "      type: service\n"
        "  externals:\n"
        "    - id: EXT-DB\n"
        "      name: Database\n"
        "      type: external_system\n"
        "  relationships:\n"
        "    - id: REL-APP-DB-01\n"
        "      source: SYS-CFG.CNT-APP\n"
        "      target: EXT-DB\n"
        "      label: Query\n",
        encoding="utf-8",
    )
    app = tmp_path / "apps"
    app.mkdir()
    (app / "app.go").write_text(
        "// @arch-id: SYS-CFG.CNT-APP\n"
        "// @arch-rel: REL-APP-DB-01\n",
        encoding="utf-8",
    )
    return sidecar


def test_load_config_resolves_roots_relative_to_config(tmp_path: Path) -> None:
    config_path = write_config(
        tmp_path,
        {
            "config_version": "1.0",
            "src": ["apps"],
            "tests": ["tests"],
        },
    )
    config = load_config(config_path)
    assert config.roots["src"] == [str((tmp_path / "apps").resolve())]
    assert config.roots["tests"] == [str((tmp_path / "tests").resolve())]
    assert config.roots["iac"] == []


def test_sidecar_roots_override_and_fall_back(tmp_path: Path) -> None:
    config_path = write_config(
        tmp_path,
        {
            "config_version": "1.0",
            "src": ["src"],
            "tests": ["tests"],
            "sidecars": [
                {
                    "path": "system.arch.yaml",
                    "src": ["apps"],
                }
            ],
        },
    )
    config = load_config(config_path)
    sidecar = str(tmp_path / "system.arch.yaml")
    assert config.roots_for(sidecar, "src") == [str((tmp_path / "apps").resolve())]
    assert config.roots_for(sidecar, "tests") == [
        str((tmp_path / "tests").resolve())
    ]
    other = str(tmp_path / "other.arch.yaml")
    assert config.roots_for(other, "src") == [str((tmp_path / "src").resolve())]


def test_cli_roots_override_config(tmp_path: Path) -> None:
    config = load_config(
        write_config(
            tmp_path,
            {"config_version": "1.0", "src": ["configured"]},
        )
    )
    assert resolve_roots(["cli"], config, "src", [str(tmp_path / "system.arch.yaml")]) == [
        "cli"
    ]


def test_invalid_config_keys_fail(tmp_path: Path) -> None:
    path = write_config(tmp_path, {"config_version": "1.0", "unknown": []})
    with pytest.raises(ConfigError, match="unknown key"):
        load_config(path)


def test_missing_config_version_fails(tmp_path: Path) -> None:
    path = write_config(tmp_path, {"src": ["src"]})
    with pytest.raises(ConfigError, match="config_version"):
        load_config(path)


def test_duplicate_sidecar_entries_fail(tmp_path: Path) -> None:
    path = write_config(
        tmp_path,
        {
            "config_version": "1.0",
            "sidecars": [
                {"path": "system.arch.yaml"},
                {"path": "./system.arch.yaml"},
            ],
        },
    )
    with pytest.raises(ConfigError, match="duplicate sidecar"):
        load_config(path)


def test_discover_config_next_to_sidecar(tmp_path: Path) -> None:
    sidecar = write_sidecar(tmp_path)
    write_config(tmp_path, {"config_version": "1.0", "src": ["apps"]})
    assert discover_config([str(sidecar)]) == tmp_path / "d4.config.yaml"


def test_discover_config_rejects_multiple_files(tmp_path: Path) -> None:
    first = write_sidecar(tmp_path)
    other_dir = tmp_path / "other"
    other_dir.mkdir()
    other = other_dir / "other.arch.yaml"
    other.write_text(first.read_text(encoding="utf-8"), encoding="utf-8")
    write_config(tmp_path, {"config_version": "1.0"})
    write_config(other_dir, {"config_version": "1.0"})
    with pytest.raises(ConfigError, match="multiple"):
        discover_config([str(first), str(other)])


def test_linter_uses_config_roots(tmp_path: Path) -> None:
    sidecar = write_sidecar(tmp_path)
    config = write_config(
        tmp_path,
        {
            "config_version": "1.0",
            "src": ["apps"],
        },
    )

    explicit = run_linter(
        "--arch", str(sidecar), "--config", str(config), "--json"
    )
    assert explicit.returncode == 0, explicit.stdout + explicit.stderr
    assert lint_json(explicit)["summary"]["errors"] == 0

    # Auto-discovery next to the sidecar should behave the same way.
    discovered = run_linter("--arch", str(sidecar), "--json")
    assert discovered.returncode == 0, discovered.stdout + discovered.stderr
    assert lint_json(discovered)["summary"]["errors"] == 0


def test_linter_without_config_reports_missing_annotation(tmp_path: Path) -> None:
    sidecar = write_sidecar(tmp_path)
    result = run_linter("--arch", str(sidecar), "--json")
    assert result.returncode == 1
    assert "D4-L011" in [d["code"] for d in lint_json(result)["diagnostics"]]


def test_linter_cli_roots_override_config(tmp_path: Path) -> None:
    sidecar = write_sidecar(tmp_path)
    config = write_config(
        tmp_path,
        {"config_version": "1.0", "src": ["does-not-exist"]},
    )
    result = run_linter(
        "--arch", str(sidecar), "--config", str(config),
        "--src", str(tmp_path / "apps"), "--json",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert lint_json(result)["summary"]["errors"] == 0
