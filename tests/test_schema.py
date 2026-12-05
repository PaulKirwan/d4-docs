"""Schema validation tests (plan task T-1.4)."""

from __future__ import annotations

import copy
import os
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

from d4_model import (  # noqa: E402
    check_schema_version,
    load_sidecar_file,
    validate_model,
    validate_schema,
)

from conftest import EXAMPLE_ARCH, NEGATIVE, SCHEMA  # noqa: E402


def error_codes_for(diags):
    return [d.code for d in diags if d.severity == "error"]


def test_positive_example_validates():
    model = load_sidecar_file(str(EXAMPLE_ARCH))
    diags = validate_schema(model, str(SCHEMA), str(EXAMPLE_ARCH))
    assert error_codes_for(diags) == []
    assert check_schema_version(model, str(EXAMPLE_ARCH)) == []


@pytest.mark.parametrize("fixture", [
    "bad-enum.arch.yaml",
    "unknown-field.arch.yaml",
    "l3-no-focus.arch.yaml",
    "focus-on-l2.arch.yaml",
    "unsupported-target.arch.yaml",
    "status-on-ext.arch.yaml",
])
def test_negative_fixtures_fail_schema(fixture):
    model = load_sidecar_file(str(NEGATIVE / fixture))
    diags = validate_schema(model, str(SCHEMA), fixture)
    assert "D4-E002" in error_codes_for(diags)


def test_unresolved_endpoint_and_self_edge_are_model_errors():
    for fixture in ("unresolved-endpoint.arch.yaml", "self-edge.arch.yaml"):
        model = load_sidecar_file(str(NEGATIVE / fixture))
        assert validate_schema(model, str(SCHEMA), fixture) == []
        diags = validate_model(model, fixture)
        assert "D4-E004" in error_codes_for(diags), fixture


def test_duplicate_id_within_sidecar():
    model = load_sidecar_file(str(EXAMPLE_ARCH))
    extra = copy.deepcopy(model["system"]["containers"][0])
    model["system"]["containers"].append(extra)
    diags = validate_model(model, "dup")
    assert "D4-E003" in error_codes_for(diags)


def test_schema_major_mismatch_fails_minor_warns():
    model = load_sidecar_file(str(NEGATIVE / "schema-major.arch.yaml"))
    diags = check_schema_version(model, "schema-major.arch.yaml")
    assert [d.severity for d in diags] == ["error"]

    model_minor = {"schema_version": "1.1", "system": {"id": "SYS-X", "name": "x"}}
    diags = check_schema_version(model_minor, "inline")
    assert [d.severity for d in diags] == ["warning"]
