# Tasks: PLAN-D4-005 (v1.4)

**Status:** released — v1.4.0 published
**Last updated:** 2026-12-13
**Plan:** [`plan-v1.4.md`](plan-v1.4.md)
**Decisions:** DEC-D4-043–049
**Related:** [Specification](../specification.md) · [EWP guide](../ewp.md) · [Contracts guide](../contracts.md) · [Evidence guide](../evidence.md)

## Summary

| Phase | Tasks | Done |
| :--- | ---: | ---: |
| 1 — Shared foundations and umbrella CLI | 3 | 3 |
| 2 — Engineering Work Packages | 4 | 4 |
| 3 — Contract references | 3 | 3 |
| 4 — Evidence records | 3 | 3 |
| 5 — Semantic diff and registry verification | 4 | 4 |
| 6 — Docs, examples, pilot, release | 5 | 5 |
| **Total** | **22** | **22** |

---

## Phase 1 — Shared foundations and umbrella CLI

### T-1.1 — Shared governed-intent module

- **Status:** done
- **Depends on:** none
- **Acceptance:**
  - [x] `tools/d4_governed.py` loads YAML, validates JSON Schema, and loads
        architecture sidecars with the v1.3 validation rules.
  - [x] `D4-G*` diagnostics carry a code, severity, message, and path.
  - [x] Unknown keys, malformed YAML, and schema errors fail with exit code 2.
  - [x] The module has no side effects on import.

### T-1.2 — Umbrella CLI

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `tools/d4.py` exposes `render`, `tickets`, `system-map`, `lint`, `diff`,
        `registry verify`, `ewp`, `contracts`, and `evidence`.
  - [x] Existing tools remain directly usable.
  - [x] `d4 --version` reports `d4-compiler/<version>`.
  - [x] Unknown commands print help and exit 2.

### T-1.3 — Manifest and gate wiring

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `templates/d4-manifest.yaml` vendors the new tools and schemas.
  - [x] `scripts/check.sh` runs the new validators on the payment example.
  - [x] `tests/test_init.py` expects the new files.
  - [x] `python3 tools/d4.py --help` works from a scaffolded project.

---

## Phase 2 — Engineering Work Packages

### T-2.1 — EWP schema

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `schema/d4-ewp.schema.json` validates `ewp_version: "1.0"` and a
        `packages` list.
  - [x] Package fields: `id`, `title`, `status`, `owner`, `created`, `updated`,
        `intent`, `architecture`, `constraints`, `contracts`, `tasks`,
        `acceptance_criteria`, `evidence_requirements`, `permissions`,
        `plan_refs`, `rejection_reason`.
  - [x] IDs follow `EWP-<SLUG>-<NN>`; enums are closed.
  - [x] Unknown keys fail.

### T-2.2 — EWP loader and validator

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] `tools/d4_ewp.py validate` loads one or more `--arch` sidecars and an
        optional `--contracts` file.
  - [x] Architecture refs must exist in the loaded sidecars.
  - [x] Contract refs must exist in the contract index.
  - [x] Approved or later packages require acceptance criteria and evidence
        requirements.
  - [x] Rejected packages require `rejection_reason`.
  - [x] Completed packages require a passing evidence record when `--evidence`
        is supplied.

### T-2.3 — EWP list and JSON output

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] `tools/d4_ewp.py list` prints ID, status, title, and architecture count.
  - [x] `--json` emits a stable object.
  - [x] `validate --json` emits diagnostics and a summary.

### T-2.4 — EWP examples and tests

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] `examples/payment/payment.ewp.yaml` validates.
  - [x] Negative fixtures cover a missing architecture ref, a missing contract,
        a missing acceptance criterion, and a rejected package without a reason.
  - [x] `tests/test_ewp.py` covers the positive and negative paths.

---

## Phase 3 — Contract references

### T-3.1 — Contract schema

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `schema/d4-contracts.schema.json` validates `contracts_version: "1.0"`
        and a `contracts` list.
  - [x] Fields: `id`, `kind`, `path` or `uri`, `version`, `owner`,
        `description`, `applies_to`.
  - [x] Kinds: `openapi`, `asyncapi`, `json-schema`, `odcs`, `protobuf`,
        `other`.
  - [x] Unknown keys fail.

### T-3.2 — Contract loader and validator

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] `tools/d4_contracts.py validate` checks IDs, kinds, paths, versions,
        owners, and `applies_to` references.
  - [x] Local paths resolve relative to the contract file.
  - [x] External `uri` values are accepted without fetching.
  - [x] Duplicate IDs and missing files fail.

### T-3.3 — Contract examples and tests

- **Status:** done
- **Depends on:** T-3.2
- **Acceptance:**
  - [x] `examples/payment/d4.contracts.yaml` validates.
  - [x] `examples/payment/contracts/` contains OpenAPI, AsyncAPI, JSON Schema,
        and ODCS examples.
  - [x] `tests/test_contracts.py` covers missing files, unknown architecture
        refs, duplicate IDs, and external URIs.

---

## Phase 4 — Evidence records

### T-4.1 — Evidence schema

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `schema/d4-evidence.schema.json` validates `evidence_version: "1.0"`
        and a `records` list.
  - [x] Fields: `id`, `type`, `status`, `subject`, `command`, `result`,
        `provenance`, `artifacts`, `notes`.
  - [x] Types: `test`, `lint`, `contract`, `scan`, `manual`, `ci`.
  - [x] Statuses: `pass`, `fail`, `partial`, `not-applicable`.
  - [x] Unknown keys fail.

### T-4.2 — Evidence loader and validator

- **Status:** done
- **Depends on:** T-4.1
- **Acceptance:**
  - [x] `tools/d4_evidence.py validate` checks record IDs, subjects, provenance,
        local artifact existence, and SHA-256 hashes.
  - [x] Architecture, EWP, and contract subjects resolve when their inputs are
        supplied.
  - [x] External artifact URIs are accepted without fetching.
  - [x] Hash mismatches and unknown subjects fail.

### T-4.3 — Evidence examples and tests

- **Status:** done
- **Depends on:** T-4.2
- **Acceptance:**
  - [x] `examples/payment/payment.evidence.yaml` validates.
  - [x] `examples/payment/artifacts/` contains a small proof artifact.
  - [x] `tests/test_evidence.py` covers unknown subjects, hash mismatches, and
        external URIs.

---

## Phase 5 — Semantic diff and registry verification

### T-5.1 — Diff engine

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `tools/d4_diff.py` compares two sidecars semantically.
  - [x] Covers system metadata, containers, components, externals, persons,
        relationships, and render targets.
  - [x] Output is sorted and deterministic.
  - [x] Exit codes: `0` no diff, `1` diff, `2` error.

### T-5.2 — Diff CLI and tests

- **Status:** done
- **Depends on:** T-5.1
- **Acceptance:**
  - [x] Text and `--json` output are stable.
  - [x] `--out` writes the report.
  - [x] `tests/test_diff.py` covers added, removed, changed, and unchanged
        models.

### T-5.3 — Registry verify

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `tools/d4_registry_verify.py` loads the registry and every sidecar.
  - [x] Checks system ID matches, duplicate IDs, and cross-system references.
  - [x] Emits `D4-G*` findings and a stable JSON summary.
  - [x] Exit codes: `0` pass, `1` findings, `2` error.

### T-5.4 — Registry verify tests

- **Status:** done
- **Depends on:** T-5.3
- **Acceptance:**
  - [x] Positive registry passes.
  - [x] Mismatched system ID fails.
  - [x] Unresolved cross-system target fails.
  - [x] Duplicate global ID fails.

---

## Phase 6 — Docs, examples, pilot, release

### T-6.1 — Docs and spec

- **Status:** done
- **Depends on:** Phases 1–5
- **Acceptance:**
  - [x] `docs/ewp.md`, `docs/contracts.md`, `docs/evidence.md`, `docs/diff.md`,
        and `docs/registry-verify.md` exist and are indexed.
  - [x] `docs/specification.md` defines the governed-intent artifact family.
  - [x] `docs/tooling.md`, `docs/quick-reference.md`, and `skills/d4/SKILL.md`
        describe the umbrella CLI and artifacts.
  - [x] Migration notes cover v1.4.

### T-6.2 — Templates and project starter

- **Status:** done
- **Depends on:** T-6.1
- **Acceptance:**
  - [x] `templates/documents/ewp-template.yaml`,
        `contracts-template.yaml`, and `evidence-template.yaml` exist.
  - [x] The template index links them.
  - [x] The project starter includes a `d4.contracts.yaml` example and a
        planning EWP example.
  - [x] `d4_init.py` scaffolds the new files.

### T-6.3 — Payment example artifacts

- **Status:** done
- **Depends on:** Phases 2–5
- **Acceptance:**
  - [x] `examples/payment/payment.ewp.yaml` validates.
  - [x] `examples/payment/d4.contracts.yaml` validates.
  - [x] `examples/payment/payment.evidence.yaml` validates.
  - [x] The full gate validates all three.

### T-6.4 — Data-platform EWP pilot

- **Status:** done — evidence recorded
- **Depends on:** T-6.3
- **Acceptance:**
  - [x] A data-platform EWP is authored in an isolated worktree.
  - [x] It validates against the data-platform architecture and contracts.
  - [x] Evidence is recorded in `docs/internal/pilot-data-platform-v1.4.md`.
  - [x] Deferred findings are recorded.

### T-6.5 — Release `v1.4.0`

- **Status:** done — tag and GitHub Release published
- **Depends on:** T-6.1–T-6.4
- **Acceptance:**
  - [x] Version strings, changelog, spec, manifest, and schema descriptions
        agree on `1.4.0`.
  - [x] Full gate and tag CI pass.
  - [x] Tag and GitHub Release published.
  - [x] Release notes state fixed, added, and deferred items.

---

## v1.4.1 follow-up (2026-12-13)

- [x] Collision-aware label placement (nodes and placed labels as obstacles).
- [x] Action-text truncation with the full label in the Draw.io tooltip.
- [x] `D4-L061` label/node and label/label overlap errors.
- [x] Wide-theme port/waypoint rounding tolerance.
- [x] Regression tests and regenerated goldens.
- [x] Data-platform L3 views clean at 280/340.
- [x] `v1.3.1` released on the maintenance line.
- [x] `v1.4.1` released on main.

## v1.4.2 adoption follow-up (2026-12-13)

- [x] `permissions.enforcement: declarative` marker.
- [x] `d4 evidence record` helper with timestamp, sidecar hash, relative paths,
      and artifact hashes.
- [x] Evidence docs for relative paths and script verifiers.
- [x] Data-product `kind: other` example.
- [x] EWP/evidence templates and project starter updated.
- [x] `v1.4.2` released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.4.2>

## v1.4.3 renderer mapping follow-up (2026-12-13)

- [x] Correct the mxGraph edge-label `x` mapping (`x = 2 * ratio - 1`).
- [x] Decode the same mapping in `d4_geometry` (`ratio = (x + 1) / 2`).
- [x] Add a mapping regression test.
- [x] Verify the exported SVG label boxes are collision-free.
- [x] Add `pilot-data-platform-v1.3.2.md` evidence.
- [x] Regenerate Draw.io and theme goldens.
- [x] `v1.4.3` released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.4.3>

## Acceptance (2026-12-13)

- [x] Data-platform confirmed v1.4.2 adoption fixes (feedback 038).
- [x] Data-platform accepted v1.4.3 rendered views (feedback 039).
- [x] v1.3 rendered-label acceptance issue closed.

## v1.4.4 SVG/boundary follow-up (2026-12-13)

- [x] Boundary cells use `verticalAlign=top`; structural regression test.
- [x] Published SVG export flags documented in tooling and publishing guides.
- [x] Data-platform feedback 040 confirms the boundary fix.
- [ ] Edge-aware label placement (avoid other edges' segments): v1.5.

## Done definition

- [x] All tasks done or explicitly deferred.
- [x] EWP, contracts, and evidence examples validate.
- [x] Diff and registry verify are deterministic.
- [x] Existing v1.3 behavior is preserved.
- [x] Data-platform pilot evidence recorded.
- [x] `./scripts/check.sh` passes.
- [x] `v1.4.0` tagged and released.
