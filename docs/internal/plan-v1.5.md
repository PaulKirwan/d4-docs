# Plan: D4 v1.5 — Verified Implementation

**Plan ID:** PLAN-D4-006
**Status:** in-progress — implementation and pilot complete; release pending
**Author:** Architecture
**Date:** 2026-12-14
**Parent:** [`plan-v1.4.md`](plan-v1.4.md) · [v1.4.4 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v1.4.4)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v1.5.md`](tasks-v1.5.md)
**Decisions:** DEC-D4-050–055
**Inputs:**
[`Strategic Horizons`](2026-12-13/D4_Strategic_Horizons_Agentic_Engineering.md) ·
[`v1.3/v1.4 proposal`](2026-12-13/D4-v1.3-v1.4-Proposal.md) ·
[`v1.4 pilot`](pilot-data-platform-v1.4.md) ·
[`v1.4.4 SVG/boundary feedback`](pilot-data-platform-v1.4.4.md)

---

## 1. Why v1.5

v1.4 established the Governed Intent artifacts: EWPs, contract references,
evidence records, semantic diff, and registry verification. v1.5 closes the
loop between declared architecture and the implementation evidence that agents
and humans already maintain.

The release answers one question in CI:

> Does the current codebase's annotation and infrastructure trail match the
> approved architecture, contracts, and EWPs — and can we produce one
> reproducible assurance report?

It does **not** attempt full source-code architecture recovery, runtime drift
detection, SBOM analysis, or agent execution.

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v1.5** | **Verified Implementation** | Annotation-aware evidence scan, declared-vs-annotated reporting, basic IaC linkage, contract content adapters/compatibility, `d4 assure`, evidence index |
| **v1.6** | **Governed Agent Execution** | Capability profiles, execution boundaries, work-package lifecycle enforcement, action provenance, approvals |
| **v1.7 / v2.0** | **Continuous Assurance** | Runtime evidence, drift detection, portfolio governance |

## 3. Objective

- Discover architectural IDs in source, tests, and selected IaC.
- Report declared vs annotated vs light-observed coverage without modifying the
  sidecar.
- Detect missing, ghost, and conflicting annotations for active elements.
- Validate contract content for the supported standards and detect basic
  breaking changes.
- Produce a single `d4 assure` report with reproducible provenance.
- Keep the sidecar schema `1.0` and the v1.4 artifacts compatible.

## 4. Scope

### In scope

- `d4 evidence scan` (also exposed as `d4 scan`): annotation-aware source, test,
  and IaC discovery.
- Declared-vs-annotated coverage, missing/ghost IDs, code-ref existence, and
  test-name coverage.
- Basic IaC linkage for Terraform tags, Kubernetes labels/annotations, and
  Compose labels.
- Contract content adapters for JSON Schema, OpenAPI, AsyncAPI, and ODCS.
- Basic structural compatibility checks for those standards.
- `d4 assure` orchestration across scan, contracts, EWP, evidence, diff, and
  registry checks, with a single JSON report.
- `d4 evidence index` for querying evidence records.
- Optional exception records with expiry and owner.
- A data-platform evidence-scan pilot.

### Out of scope

- Full multi-language AST analysis or architecture recovery.
- Runtime observation, drift detection, and continuous assurance.
- Full SBOM, vulnerability, licence, or graph analysis.
- Deep agent execution sandboxing and permission enforcement.
- Changing the sidecar schema or the v1.4 layout behavior.
- Edge-aware label placement: v1.5.1 unless it is needed for acceptance.

## 5. Phases

### Phase 1 — Annotation-aware evidence scan (High) — **done**

**Problem:** the linter checks annotations, but there is no standalone,
machine-readable coverage report or evidence record.

**Changes:**

- Add `tools/d4_scan.py` reusing the linter's deterministic discovery.
- Report declared nodes/relationships, annotated IDs, missing, ghost, code-ref
  existence, and test-name coverage.
- Emit text/JSON and an optional evidence record.
- Keep the scan read-only; it never edits the sidecar or source.

**Verification:** the payment example produces a stable coverage report; missing
and ghost fixtures fail; the evidence record validates.

### Phase 2 — IaC linkage (High) — **done**

**Problem:** containers/components may be tagged in Terraform or Kubernetes but
the model does not show whether the linkage exists.

**Changes:**

- Recognize `ArchID`/`arch_id` Terraform tags, `d4.io/arch-id` and
  `architecture.d4.io/id` Kubernetes labels/annotations, and Compose
  `d4.arch-id` labels.
- Report linked vs unlinked active containers/components.
- Keep the check advisory unless `--strict-iac` is set.

**Verification:** a tagged Kubernetes/Compose fixture links; an untagged
container is reported; the scan remains deterministic.

### Phase 3 — Contract content and compatibility (High) — **done**

**Problem:** v1.4 validates contract references, not their contents or
compatibility.

**Changes:**

- Add `tools/d4_contract_adapters.py`.
- Parse JSON Schema, OpenAPI, AsyncAPI, and ODCS documents.
- `d4 contracts validate --check-content` validates parseability and basic
  identity (title/version).
- `d4 contracts compat --before <file> --after <file> --kind <kind>` detects
  basic breaking changes: removed paths/channels/properties, new required
  properties, type changes, and enum narrowing.
- `other` contracts remain reference-only.

**Verification:** the payment contracts parse; a removed OpenAPI path,
AsyncAPI channel, JSON Schema property, or ODCS required property fails.

### Phase 4 — `d4 assure` (High) — **done**

**Problem:** teams run several validators separately and have no single
provenance-carrying report.

**Changes:**

- Add `tools/d4_assure.py` as a thin orchestrator.
- Run annotation scan, contract validation, EWP validation, evidence
  validation, diff, and registry verification as requested.
- Emit a single `assurance_version: "1.0"` JSON report with sections, findings,
  summary, and provenance.
- Exit codes `0` pass, `1` findings, `2` error.
- Do not duplicate validator logic.

**Verification:** a clean payment run passes; a missing annotation or contract
break fails with the right section; the report is stable.

### Phase 5 — Evidence index and exceptions (Medium) — **done**

**Changes:**

- Add `d4 evidence index` to summarize records by subject/status and coverage.
- Add a separate `*.exceptions.yaml` schema and validator for accepted
  deviations with owner, reason, and expiry.
- `d4 assure --exceptions` reports accepted/expired exceptions instead of
  silently dropping them.

**Verification:** the index is stable; an expired exception is reported, not
accepted.

### Phase 6 — Docs, pilot, release (Medium) — **pilot done; release pending**

**Changes:**

- Add `docs/scan.md`, `docs/assure.md`, `docs/contract-compatibility.md`, and
  update `docs/evidence.md`, `docs/contracts.md`, and `docs/ewp.md`.
- Add `d4.assure.yaml`? Defer; use CLI flags for v1.5.
- Update the skill, quick reference, spec, migration notes, and indexes.
- Run the data-platform scan/assure pilot.
- Tag and release `v1.5.0`.

**Verification:** full gate and tag CI green; pilot evidence recorded.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | v1.5 scope = Verified Implementation; execution moves to v1.6 | accepted — DEC-D4-050 |
| D2 | Annotation scan reuses linter discovery and is read-only | accepted — DEC-D4-051 |
| D3 | Contract compatibility is structural/basic, not full semantic | accepted — DEC-D4-052 |
| D4 | `d4 assure` is an orchestrator with a stable report schema | accepted — DEC-D4-053 |
| D5 | Exceptions are a separate artifact with owner and expiry | accepted — DEC-D4-054 |
| D6 | Edge-aware label placement is v1.5.1, not a v1.5 blocker | accepted — DEC-D4-055 |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Scan becomes a general-purpose parser | M | H | Reuse annotation regexes; no ASTs; document limits |
| Contract compatibility overpromises | M | H | Structural checks only; label as basic; unsupported standards stay `other` |
| `d4 assure` duplicates validator logic | M | M | Call shared loaders/validators; report only |
| False missing-annotation findings | M | H | Respect statuses, roots, and exceptions; actionable messages |
| IaC patterns are too broad | M | M | Limited, documented patterns; advisory by default |
| Scope creep into runtime assurance | M | H | v1.5 non-goals; record deferred items |

## 8. Definition of done

- `d4 evidence scan` reports declared/annotated/missing/ghost coverage
  deterministically.
- IaC linkage is reported for the supported patterns.
- Contract content validation and basic compatibility work for JSON Schema,
  OpenAPI, AsyncAPI, and ODCS.
- `d4 assure` produces one stable report with provenance.
- Evidence index and exceptions validate.
- Payment and data-platform pilots are recorded.
- Docs, skill, quick reference, spec, and migration notes are updated.
- Full gate and tag CI pass.
- `v1.5.0` is tagged and released.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
