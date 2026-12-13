# Registry Verification (v1.4)

`d4 registry verify` independently checks a `d4.registry.yaml` and every
registered sidecar. It complements the linter's boundary audit and the
registry-level system map.

**Related:** [Specification](specification.md) · [Linter](linter.md) ·
[Semantic diff](diff.md)

## What it checks

- The registry schema and version (`registry_version: "1.0"`).
- Every registered sidecar exists and validates against the sidecar schema.
- Each sidecar's `system.id` matches its registry entry.
- Node IDs are globally unique across registered systems.
- Every fully qualified cross-system endpoint names a registered system and an
  element declared in that system's sidecar.
- The registry SHA-256 is reported for provenance.

It does **not** compile diagrams, run the linter, or compare against a base
revision. Those remain separate commands.

## Command

```bash
python3 tools/d4.py registry verify \
  --registry d4.registry.yaml \
  --json
```

```json
{
  "status": "ok",
  "registry": "/repo/d4.registry.yaml",
  "registry_sha256": "2c31d631647d4c4df53c61921467c6cab33213b775c9c07a437b4856a0f60d50",
  "systems": [
    {"id": "SYS-A", "sidecar": "/repo/a/system.arch.yaml", "version": ""},
    {"id": "SYS-B", "sidecar": "/repo/b/system.arch.yaml", "version": ""}
  ],
  "findings": [],
  "summary": {"errors": 0, "warnings": 0}
}
```

## Exit codes

| Code | Meaning |
| :--- | :--- |
| `0` | Registry and cross-system references are valid |
| `1` | Validation findings |
| `2` | Registry or sidecar cannot be loaded |

Use `--strict` to fail on warnings.

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G040` | Registry entry cannot load, or its sidecar declares a different system ID |
| `D4-G041` | Node ID appears in more than one system |
| `D4-G042` | Cross-system endpoint targets an unregistered system or an undeclared element |

## Relationship to the linter

- The **linter** validates one or more sidecars, global IDs, annotations,
  diagrams, drift, and boundary changes. With `--registry`, it also checks
  registry identity.
- **`registry verify`** is a focused, standalone integrity check that is useful
  before linting a multi-repo checkout.
- The **system map** compiles the registry into a Mermaid view; `registry
  verify` checks the model behind it.

A typical CI sequence is:

```bash
python3 tools/d4.py registry verify --registry d4.registry.yaml
python3 tools/d4.py lint --arch systems/a/system.arch.yaml \
  --arch systems/b/system.arch.yaml --registry d4.registry.yaml
```
