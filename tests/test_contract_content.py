"""Contract content and compatibility tests (v1.5)."""

from __future__ import annotations

import json
from pathlib import Path

import yaml

from conftest import EXAMPLE, run_tool

CONTRACTS = EXAMPLE / "d4.contracts.yaml"
ARCH = EXAMPLE / "system.arch.yaml"


def compat(before: Path, after: Path, kind: str):
    return run_tool(
        "d4_contracts.py", "compat", "--before", str(before),
        "--after", str(after), "--kind", kind, "--json",
    )


def test_payment_contracts_check_content() -> None:
    result = run_tool(
        "d4_contracts.py", "validate", "--contracts", str(CONTRACTS),
        "--arch", str(ARCH), "--check-content", "--json",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["status"] == "ok"


def test_json_schema_breaking_changes(tmp_path: Path) -> None:
    before = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "required": ["id"],
        "properties": {
            "id": {"type": "string"},
            "amount": {"type": "number"},
            "currency": {"type": "string"},
        },
    }
    after = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "type": "object",
        "required": ["id", "amount"],
        "properties": {
            "id": {"type": "string", "enum": ["fixed"]},
            "amount": {"type": "string"},
        },
    }
    before_path = tmp_path / "before.json"
    after_path = tmp_path / "after.json"
    before_path.write_text(json.dumps(before), encoding="utf-8")
    after_path.write_text(json.dumps(after), encoding="utf-8")
    result = compat(before_path, after_path, "json-schema")
    assert result.returncode == 1
    payload = json.loads(result.stdout)
    codes = {finding["code"] for finding in payload["findings"]}
    assert "D4-G072" in codes
    messages = " ".join(finding["message"] for finding in payload["findings"])
    assert "currency" in messages
    assert "became required" in messages
    assert "type changed" in messages
    assert "enum" in messages


def test_json_schema_compatible_change(tmp_path: Path) -> None:
    before = {"type": "object", "properties": {"id": {"type": "string"}}}
    after = {
        "type": "object",
        "properties": {
            "id": {"type": "string"},
            "note": {"type": "string"},
        },
    }
    before_path = tmp_path / "before.json"
    after_path = tmp_path / "after.json"
    before_path.write_text(json.dumps(before), encoding="utf-8")
    after_path.write_text(json.dumps(after), encoding="utf-8")
    result = compat(before_path, after_path, "json-schema")
    assert result.returncode == 0, result.stdout + result.stderr


def test_openapi_removed_path_fails(tmp_path: Path) -> None:
    before = {"openapi": "3.0.3", "info": {"title": "T", "version": "1"},
              "paths": {"/payments": {"post": {}}, "/health": {"get": {}}}}
    after = {"openapi": "3.0.3", "info": {"title": "T", "version": "2"},
             "paths": {"/payments": {"post": {}}}}
    before_path = tmp_path / "before.yaml"
    after_path = tmp_path / "after.yaml"
    before_path.write_text(yaml.safe_dump(before), encoding="utf-8")
    after_path.write_text(yaml.safe_dump(after), encoding="utf-8")
    result = compat(before_path, after_path, "openapi")
    assert result.returncode == 1
    assert "D4-G074" in result.stdout


def test_asyncapi_removed_channel_fails(tmp_path: Path) -> None:
    before = {"asyncapi": "2.6.0", "info": {"title": "T", "version": "1"},
              "channels": {"a": {}, "b": {}}}
    after = {"asyncapi": "2.6.0", "info": {"title": "T", "version": "2"},
             "channels": {"a": {}}}
    before_path = tmp_path / "before.yaml"
    after_path = tmp_path / "after.yaml"
    before_path.write_text(yaml.safe_dump(before), encoding="utf-8")
    after_path.write_text(yaml.safe_dump(after), encoding="utf-8")
    result = compat(before_path, after_path, "asyncapi")
    assert result.returncode == 1
    assert "D4-G075" in result.stdout


def test_odcs_removed_property_fails(tmp_path: Path) -> None:
    before = {
        "apiVersion": "v3.0.0", "kind": "DataContract", "id": "x",
        "name": "X", "version": "1",
        "schema": [{"name": "t", "properties": [
            {"name": "a"}, {"name": "b"}]}],
    }
    after = {
        "apiVersion": "v3.0.0", "kind": "DataContract", "id": "x",
        "name": "X", "version": "2",
        "schema": [{"name": "t", "properties": [{"name": "a"}]}],
    }
    before_path = tmp_path / "before.yaml"
    after_path = tmp_path / "after.yaml"
    before_path.write_text(yaml.safe_dump(before), encoding="utf-8")
    after_path.write_text(yaml.safe_dump(after), encoding="utf-8")
    result = compat(before_path, after_path, "odcs")
    assert result.returncode == 1
    assert "D4-G076" in result.stdout
