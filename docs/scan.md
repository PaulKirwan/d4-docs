# Annotation-Aware Evidence Scan (v1.5)

`d4 evidence scan` (also `d4 scan`) discovers architectural IDs in source,
tests, and selected IaC and compares them with the declared architecture. It is
read-only: it never edits the sidecar, source, or IaC.

**Related:** [Specification](specification.md) · [Assurance](assure.md) ·
[Evidence](evidence.md) · [Linter](linter.md)

## What it reports

| Layer | Meaning |
| :--- | :--- |
| **Declared** | Active containers, components, and relationships in the sidecars |
| **Annotated** | IDs found via `@arch-id`, `@arch-rel`, `ArchID`/`arch_id`, Kubernetes/Compose labels, or test names |
| **Missing** | Active declared elements with no annotation or IaC tag |
| **Ghost** | Annotated IDs that are not declared |
| **Light-observed** | `code_refs` paths that exist, and IaC linkage for supported patterns |

The scan does not infer architecture from arbitrary code. It indexes the
annotation trail the model and build agents already maintain.

## Discovery patterns

- Source, tests and IaC: `@arch-id: <ID>`, `@arch-rel: <REL-ID>`.
- Terraform: `ArchID = "<ID>"`, `arch_id = "<ID>"`.
- Kubernetes labels/annotations:
  - `d4.io/arch-id: <ID>`
  - `architecture.d4.io/id: <ID>`
  - `d4.io/arch-rel: <REL-ID>`
- Compose labels: `d4.arch-id: <ID>`, `d4.arch-rel: <REL-ID>`.
- Tests: `Test_REL_<SRC>_<TGT>_<NN>_<Behaviour>` covers the relationship ID.

The linter's discovery functions are reused so the scan and lint agree on IDs.

## Command

```bash
python3 tools/d4.py evidence scan \
  --arch system.arch.yaml \
  --src src --tests tests --iac iac \
  --json
```

Repeat `--arch`, `--src`, `--tests`, and `--iac` for multiple roots/systems.

```json
{
  "scan_version": "1.0",
  "status": "ok",
  "declared": {"nodes": 5, "active_nodes": 5,
               "relationships": 5, "active_relationships": 5},
  "annotated": {"nodes": 5, "relationships": 5, "tests": 5, "iac": 4},
  "missing": {"nodes": [], "relationships": []},
  "ghost": {"nodes": [], "relationships": []},
  "code_refs": {"checked": 1, "missing": []},
  "iac": {"linked": 4, "unlinked": ["SYS-PAY.CNT-API.CMP-ROUTER"]},
  "findings": [],
  "summary": {"errors": 0, "warnings": 0}
}
```

Exit codes: `0` no errors, `1` findings, `2` usage/load error. `--strict` also
fails on warnings; `--strict-iac` makes unlinked active elements errors.

## Evidence record

```bash
python3 tools/d4.py evidence scan \
  --arch system.arch.yaml --src src --tests tests --iac iac \
  --evidence-out docs/planning/scan.evidence.yaml \
  --evidence-id EVD-SCAN-01 \
  --report-out /tmp/scan.json
```

The record carries the tool/version, timestamp, sidecar SHA-256, counts, and
the report artifact hash. It validates with `d4 evidence validate`.

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G050` | Active element/relationship has no annotation or IaC tag |
| `D4-G051` | Scan input root/sidecar missing |
| `D4-G052` | `code_refs` path does not exist (warning) |
| `D4-G053` | Annotation refers to an undeclared element/relationship |
| `D4-G054` | Active element has no IaC linkage (warning; error with `--strict-iac`) |
| `D4-G055` | Evidence output cannot be built (no active subjects) |

## Limitations

- Discovery is regex-based; it does not parse ASTs or resolve generated code.
- Only the documented annotation/tag patterns are recognized.
- `planned` and `deprecated` elements are exempt from missing-annotation errors.
- Source annotations take precedence over IaC annotations for the reported
  first path; IaC linkage is still counted separately.
- The scan never edits the sidecar or source. To fix a finding, add the
  annotation or tag, or record a time-bounded exception.
