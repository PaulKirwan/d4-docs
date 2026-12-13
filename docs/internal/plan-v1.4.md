# Plan: D4 v1.4 — Governed Intent

**Plan ID:** PLAN-D4-005
**Status:** released — v1.4.3; data-platform adoption and rendered views accepted (feedback 038/039)
**Author:** Architecture
**Date:** 2026-12-13
**Parent:** [`plan-v1.3.md`](plan-v1.3.md) · [v1.3.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v1.3.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v1.4.md`](tasks-v1.4.md)
**Decisions:** DEC-D4-043–049
**Inputs:**
[`Strategic Horizons`](2026-12-13/D4_Strategic_Horizons_Agentic_Engineering.md) ·
[`v1.3 prospect`](2026-12-13/V-1.3-prospect.md) ·
[`v1.3/v1.4 proposal`](2026-12-13/D4-v1.3-v1.4-Proposal.md) ·
[`pilot evidence`](pilot-data-platform.md)

---

## 1. Why v1.4

v1.3 made the human-facing diagrams usable. v1.4 returns to the original
Governed Intent direction that was shifted when the layout feedback arrived:
turn approved architecture into bounded, traceable engineering work and
establish the minimum evidence model required for later assurance.

The release deliberately stops short of implementation scanning and agent
execution. It defines the artifacts and deterministic validators that make the
later assurance work possible:

- **Engineering Work Packages (EWPs)** — bounded assignments referencing stable
  architecture and contract identities.
- **Contract references** — a standard-neutral index of external contracts.
- **Evidence records** — what was checked, against which model, by which tool,
  with what result and provenance.
- **Semantic diff** — deterministic, machine-readable architecture comparison.
- **Registry verification** — consolidated cross-system integrity.
- **An umbrella CLI** — one `d4` command surface.

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v1.4** | **Governed Intent** | EWPs, contract references, evidence schema, semantic diff, registry verify, umbrella CLI |
| **v1.5** | **Verified Implementation** | Annotation-aware evidence scan, contract adapters/compatibility, `d4 assure`, basic IaC linkage |
| **v1.6** | **Governed Agent Execution** | Capability profiles, execution boundaries, work-package lifecycle enforcement, action provenance, approvals |
| **v1.7 / v2.0** | **Continuous Assurance** | Runtime evidence, drift detection, portfolio governance |

## 3. Objective

Make architecture actionable and auditable without becoming an agent runtime:

- An approved EWP can be validated against the architecture model and contract
  index.
- Architecture changes can be compared semantically and deterministically.
- Registry integrity can be verified independently.
- Every material validation result can carry reproducible provenance.
- The existing v1.3 compilation, layout, and lint guarantees remain intact.
- The sidecar schema stays `1.0`.

## 4. Scope

### In scope

- `schema/d4-ewp.schema.json` and `*.ewp.yaml` validation.
- EWP lifecycle: `draft`, `approved`, `in-progress`, `completed`, `rejected`.
- EWP architecture references, constraints, tasks, acceptance criteria,
  evidence requirements, and declarative permissions.
- `schema/d4-contracts.schema.json` and `d4.contracts.yaml` with generic
  references: OpenAPI, AsyncAPI, JSON Schema, ODCS, Protobuf, and `other`.
- Existence, version, ownership, path, and architecture-reference validation.
- `schema/d4-evidence.schema.json` and `*.evidence.yaml` records with
  provenance, artifacts, and subject references.
- `d4 diff` for sidecars with text and JSON output, exit codes `0/1/2`.
- `d4 registry verify` for registry integrity and cross-system references.
- `tools/d4.py` umbrella CLI delegating to the existing tools.
- `D4-G*` diagnostic codes for governed-intent validators.
- Payment example artifacts, templates, docs, and tests.
- Data-platform EWP pilot.

### Out of scope

- Annotation-aware source scanning and declared-vs-observed reporting (v1.5).
- Deep contract parsing, compatibility checks, and adapters (v1.5).
- `d4 assure` orchestration (v1.5).
- Infrastructure-as-code analysis and graph analysis (v1.5+).
- Agent capability profiles, runtime permissions, and execution boundaries
  (v1.6).
- Runtime drift and continuous assurance (v1.7+).
- Changing the sidecar schema or the v1.3 layout behavior.

## 5. Phases

### Phase 1 — Shared foundations and umbrella CLI (High) — **done**

**Problem:** each tool has its own CLI, and the new artifacts need shared
loading, schema validation, and diagnostic handling.

**Changes:**

- Add `tools/d4_governed.py` with shared YAML loading, schema validation,
  architecture loading, and `D4-G*` diagnostics.
- Add `tools/d4.py` with `render`, `tickets`, `system-map`, `lint`, `diff`,
  `registry verify`, `ewp`, `contracts`, and `evidence` commands.
- Keep the existing tools independently usable.

**Verification:** `d4 --help`, `d4 render`, and `d4 lint` delegate correctly;
existing scripts and tests are unchanged.

### Phase 2 — Engineering Work Packages (High) — **done**

**Problem:** there is no bounded, traceable unit of engineering work.

**Changes:**

- Add `schema/d4-ewp.schema.json`.
- Add `tools/d4_ewp.py` with `validate` and `list`.
- Validate IDs, lifecycle, architecture references, contracts, acceptance
  criteria, evidence requirements, and declarative permissions.
- Require acceptance criteria and evidence requirements for approved or later
  packages; require a rejection reason for rejected packages.
- If an evidence file is supplied, require a passing record for completed
  packages.

**Verification:** an approved EWP validates against the payment sidecar and
contracts; missing references fail with actionable `D4-G*` diagnostics.

### Phase 3 — Contract references (High) — **done**

**Problem:** architecture elements cannot reference external contracts without
duplicating their models.

**Changes:**

- Add `schema/d4-contracts.schema.json`.
- Add `tools/d4_contracts.py` with `validate`.
- Validate contract IDs, kinds, paths, versions, owners, and `applies_to`
  architecture references.
- Support local files and external URIs; do not parse contract contents in
  v1.4.

**Verification:** the payment contract index validates; a missing file or
unknown architecture reference fails.

### Phase 4 — Evidence records (High) — **done**

**Problem:** validation results have no common provenance model.

**Changes:**

- Add `schema/d4-evidence.schema.json`.
- Add `tools/d4_evidence.py` with `validate`.
- Validate record IDs, types, statuses, subjects, provenance, artifacts, and
  local artifact hashes.
- Support external artifact URIs with optional hashes.

**Verification:** the payment evidence file validates; an unknown subject or a
hash mismatch fails.

### Phase 5 — Semantic diff and registry verification (High) — **done**

**Problem:** architecture changes and registry integrity are not independently
checkable.

**Changes:**

- Add `tools/d4_diff.py` with deterministic sidecar comparison, text/JSON
  output, and exit codes `0` (no diff), `1` (diff), `2` (error).
- Compare system metadata, containers, components, externals, persons,
  relationships, and render targets.
- Add `tools/d4_registry_verify.py` with schema, sidecar identity, duplicate ID,
  and cross-system reference checks.
- Reuse the v1.2 registry model and system-map hashing.

**Verification:** a known change produces a stable diff; a registry with a
missing sidecar or mismatched system ID fails.

### Phase 6 — Docs, examples, pilot, release (Medium) — **done**

**Changes:**

- Add `docs/ewp.md`, `docs/contracts.md`, `docs/evidence.md`, `docs/diff.md`,
  and `docs/registry-verify.md`.
- Add payment example artifacts and contract files.
- Add document templates for EWP, contracts, and evidence.
- Update the skill, quick reference, migration notes, spec, indexes, and
  changelog.
- Run the data-platform EWP pilot.
- Tag and release `v1.4.0`.

**Verification:** full gate green; tag CI green; pilot evidence recorded.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | v1.4 scope = Governed Intent; Verified Implementation moves to v1.5 | accepted — DEC-D4-043 |
| D2 | EWP is a separate `*.ewp.yaml`; no sidecar schema change | accepted — DEC-D4-044 |
| D3 | Contracts use a separate `d4.contracts.yaml` with generic references | accepted — DEC-D4-045 |
| D4 | Evidence uses separate `*.evidence.yaml` records with provenance | accepted — DEC-D4-046 |
| D5 | Diff exit codes `0/1/2`; deterministic JSON | accepted — DEC-D4-047 |
| D6 | Umbrella `d4` delegates; individual tools remain first-class | accepted — DEC-D4-048 |
| D7 | Governed-intent validators use `D4-G*` codes | accepted — DEC-D4-049 |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| EWP schema grows into a work-management system | M | H | Keep it declarative; no assignment, scheduling, or execution |
| Contract references become a registry | M | H | Existence/ownership only in v1.4; adapters in v1.5 |
| Evidence records become a scan engine | M | H | Schema and validation only; scanning in v1.5 |
| Diff is noisy or non-deterministic | M | M | Field allow-list, sorted output, stable JSON |
| New CLI duplicates existing tools | M | M | Thin delegation; no logic in the umbrella |
| Pilot feedback expands scope | M | H | v1.4 non-goals; record deferred items |

## 8. Definition of done

- EWP, contracts, and evidence schemas validate their examples and reject
  unknown keys.
- An approved EWP validates against the payment architecture and contracts.
- `d4 diff` produces deterministic text and JSON with the documented exit codes.
- `d4 registry verify` detects missing sidecars, mismatched system IDs, and
  unresolved cross-system references.
- `d4` delegates to every existing and new command.
- Payment example artifacts and templates are committed.
- Docs, skill, quick reference, spec, and migration notes are updated.
- Full gate and tag CI pass.
- `v1.4.0` is tagged and released.
- Data-platform EWP pilot evidence is recorded.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
