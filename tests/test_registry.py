"""Tests for d4.registry.yaml and cross-sidecar resolution."""

from __future__ import annotations

import os
from pathlib import Path

import pytest
import yaml

from conftest import REPO_ROOT, lint_json, run_compile, run_linter

import sys

sys.path.insert(0, str(REPO_ROOT / "tools"))

from d4_registry import (  # noqa: E402
    RegistryError,
    discover_registry,
    load_registry,
    system_of,
)


def write_sidecar(
    path: Path,
    system_id: str,
    containers: list[str],
    relationships: list[dict] | None = None,
) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "schema_version": "1.0",
        "system": {
            "id": system_id,
            "name": system_id,
            "containers": [
                {
                    "id": f"{system_id}.CNT-{name}",
                    "name": name,
                    "type": "service",
                    "status": "planned",
                }
                for name in containers
            ],
            "relationships": relationships or [],
        },
    }
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")
    return path


def write_registry(path: Path, systems: list[dict]) -> Path:
    path.write_text(
        yaml.safe_dump(
            {"registry_version": "1.0", "systems": systems}, sort_keys=False
        ),
        encoding="utf-8",
    )
    return path


def cross_edge(system_id: str) -> dict:
    return {
        "id": "REL-API-INVOICE-01",
        "source": f"{system_id}.CNT-API",
        "target": "SYS-BILLING.CNT-INVOICE",
        "label": "Request invoice",
        "status": "planned",
    }


def make_pair(tmp_path: Path) -> tuple[Path, Path, Path]:
    pay = write_sidecar(
        tmp_path / "pay" / "system.arch.yaml",
        "SYS-PAY",
        ["API"],
        [cross_edge("SYS-PAY")],
    )
    billing = write_sidecar(
        tmp_path / "billing" / "system.arch.yaml",
        "SYS-BILLING",
        ["INVOICE"],
    )
    registry = write_registry(
        tmp_path / "d4.registry.yaml",
        [
            {"id": "SYS-PAY", "sidecar": "pay/system.arch.yaml"},
            {"id": "SYS-BILLING", "sidecar": "billing/system.arch.yaml"},
        ],
    )
    return pay, billing, registry


def test_system_of_parses_fully_qualified_nodes() -> None:
    assert system_of("SYS-PAY.CNT-API") == "SYS-PAY"
    assert system_of("SYS-PAY.CNT-API.CMP-ROUTER") == "SYS-PAY"
    assert system_of("EXT-STRIPE") is None
    assert system_of("REL-API-LEDGER-01") is None


def test_load_registry_resolves_sidecars(tmp_path: Path) -> None:
    _, billing, registry = make_pair(tmp_path)
    loaded = load_registry(registry)
    assert set(loaded.systems) == {"SYS-PAY", "SYS-BILLING"}
    assert loaded.systems["SYS-BILLING"].sidecar == billing.resolve()


def test_registry_rejects_unknown_keys(tmp_path: Path) -> None:
    pay = write_sidecar(tmp_path / "pay.arch.yaml", "SYS-PAY", ["API"])
    registry = write_registry(
        tmp_path / "d4.registry.yaml",
        [{"id": "SYS-PAY", "sidecar": "pay.arch.yaml", "bogus": True}],
    )
    with pytest.raises(RegistryError, match="unknown key"):
        load_registry(registry)


def test_registry_rejects_duplicate_system_ids(tmp_path: Path) -> None:
    pay = write_sidecar(tmp_path / "pay.arch.yaml", "SYS-PAY", ["API"])
    registry = write_registry(
        tmp_path / "d4.registry.yaml",
        [
            {"id": "SYS-PAY", "sidecar": "pay.arch.yaml"},
            {"id": "SYS-PAY", "sidecar": "pay.arch.yaml"},
        ],
    )
    with pytest.raises(RegistryError, match="duplicate system"):
        load_registry(registry)


def test_registry_rejects_missing_sidecar(tmp_path: Path) -> None:
    registry = write_registry(
        tmp_path / "d4.registry.yaml",
        [{"id": "SYS-PAY", "sidecar": "missing.arch.yaml"}],
    )
    with pytest.raises(RegistryError, match="sidecar not found"):
        load_registry(registry)


def test_discover_registry_next_to_sidecar(tmp_path: Path) -> None:
    pay, _, registry = make_pair(tmp_path)
    assert discover_registry([str(pay)]) is None
    assert discover_registry([str(pay), str(registry)]) == registry


def test_linter_resolves_cross_system_target(tmp_path: Path) -> None:
    pay, _, registry = make_pair(tmp_path)
    result = run_linter(
        "--arch", str(pay), "--registry", str(registry), "--json"
    )
    assert result.returncode == 0, result.stdout + result.stderr
    payload = lint_json(result)
    assert payload["summary"]["errors"] == 0


def test_linter_auto_registry_with_relative_arch_path(tmp_path: Path) -> None:
    sidecar = write_sidecar(tmp_path / "system.arch.yaml", "SYS-PAY", ["API"])
    write_registry(
        tmp_path / "d4.registry.yaml",
        [{"id": "SYS-PAY", "sidecar": "system.arch.yaml"}],
    )
    relative = os.path.relpath(sidecar, REPO_ROOT)
    result = run_linter("--arch", relative, "--json")
    assert result.returncode == 0, result.stdout + result.stderr
    payload = lint_json(result)
    assert payload["summary"]["errors"] == 0
    assert "D4-L001" not in [d["code"] for d in payload["diagnostics"]]


def test_linter_without_registry_rejects_cross_system_target(tmp_path: Path) -> None:
    pay, _, _ = make_pair(tmp_path)
    result = run_linter("--arch", str(pay), "--no-registry", "--json")
    assert result.returncode == 1
    assert "D4-L004" in [d["code"] for d in lint_json(result)["diagnostics"]]


def test_linter_rejects_unregistered_target_system(tmp_path: Path) -> None:
    pay = write_sidecar(
        tmp_path / "pay" / "system.arch.yaml",
        "SYS-PAY",
        ["API"],
        [cross_edge("SYS-PAY")],
    )
    registry = write_registry(
        tmp_path / "d4.registry.yaml",
        [{"id": "SYS-PAY", "sidecar": "pay/system.arch.yaml"}],
    )
    result = run_linter(
        "--arch", str(pay), "--registry", str(registry), "--json"
    )
    assert result.returncode == 1
    messages = [d["message"] for d in lint_json(result)["diagnostics"]]
    assert any("unregistered system" in message for message in messages)


def test_linter_rejects_missing_target_node(tmp_path: Path) -> None:
    pay, billing, registry = make_pair(tmp_path)
    billing.write_text(
        billing.read_text(encoding="utf-8").replace("CNT-INVOICE", "CNT-OTHER"),
        encoding="utf-8",
    )
    result = run_linter(
        "--arch", str(pay), "--registry", str(registry), "--json"
    )
    assert result.returncode == 1
    messages = [d["message"] for d in lint_json(result)["diagnostics"]]
    assert any("registered system" in message for message in messages)


def test_linter_rejects_cross_system_source(tmp_path: Path) -> None:
    _, _, registry = make_pair(tmp_path)
    pay = write_sidecar(
        tmp_path / "pay" / "system.arch.yaml",
        "SYS-PAY",
        ["API"],
        [
            {
                "id": "REL-API-INVOICE-01",
                "source": "SYS-BILLING.CNT-INVOICE",
                "target": "SYS-PAY.CNT-API",
                "label": "Reverse",
                "status": "planned",
            }
        ],
    )
    result = run_linter(
        "--arch", str(pay), "--registry", str(registry), "--json"
    )
    assert result.returncode == 1
    assert "D4-L004" in [d["code"] for d in lint_json(result)["diagnostics"]]


def test_linter_allows_same_rel_id_in_different_systems(tmp_path: Path) -> None:
    pay, billing, registry = make_pair(tmp_path)
    billing_data = yaml.safe_load(billing.read_text(encoding="utf-8"))
    billing_data["system"]["relationships"] = [
        {
            "id": "REL-API-INVOICE-01",
            "source": "SYS-BILLING.CNT-INVOICE",
            "target": "SYS-BILLING.CNT-INVOICE",
            "label": "self",
            "status": "planned",
        }
    ]
    # Use a valid non-self edge by adding a second container.
    billing_data["system"]["containers"].append(
        {
            "id": "SYS-BILLING.CNT-LEDGER",
            "name": "Ledger",
            "type": "service",
            "status": "planned",
        }
    )
    billing_data["system"]["relationships"][0]["target"] = "SYS-BILLING.CNT-LEDGER"
    billing.write_text(yaml.safe_dump(billing_data, sort_keys=False), encoding="utf-8")

    result = run_linter(
        "--arch", str(pay), "--registry", str(registry), "--json"
    )
    payload = lint_json(result)
    assert payload["summary"]["errors"] == 0
    assert "D4-L001" not in [d["code"] for d in payload["diagnostics"]]
    assert "D4-L049" in [d["code"] for d in payload["diagnostics"]]


def test_registry_system_id_must_match_sidecar(tmp_path: Path) -> None:
    pay, billing, registry = make_pair(tmp_path)
    registry.write_text(
        registry.read_text(encoding="utf-8").replace("SYS-PAY", "SYS-WRONG"),
        encoding="utf-8",
    )
    result = run_linter(
        "--arch", str(pay), "--registry", str(registry), "--json"
    )
    assert result.returncode == 1
    assert "D4-L048" in [d["code"] for d in lint_json(result)["diagnostics"]]


def test_compiler_omits_cross_system_edges(tmp_path: Path) -> None:
    pay, _, _ = make_pair(tmp_path)
    out = tmp_path / "L1.mmd"
    result = run_compile(
        "render", "--arch", str(pay), "--target", "mermaid",
        "--level", "1", "--out", str(out),
    )
    assert result.returncode == 0, result.stderr
    text = out.read_text(encoding="utf-8")
    assert "SYS-PAY" in text
    assert "SYS-BILLING" not in text
    assert "REL-API-INVOICE-01" not in text
