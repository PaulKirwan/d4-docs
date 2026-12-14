# Tasks: PLAN-D4-006 (v1.5)

**Status:** v1.5.1 released — edge-aware label placement
**Last updated:** 2026-12-14
**Plan:** [`plan-v1.5.md`](plan-v1.5.md)
**Decisions:** DEC-D4-050–055
**Related:** [Specification](../specification.md) · [Scan guide](../scan.md) · [Assurance guide](../assure.md) · [Contract compatibility](../contract-compatibility.md)

## Summary

| Phase | Tasks | Done |
| :--- | ---: | ---: |
| 1 — Annotation-aware evidence scan | 4 | 4 |
| 2 — IaC linkage | 3 | 3 |
| 3 — Contract content and compatibility | 4 | 4 |
| 4 — `d4 assure` | 4 | 4 |
| 5 — Evidence index and exceptions | 3 | 3 |
| 6 — Docs, pilot, release | 4 | 4 |
| **Total** | **22** | **22** |

---

## Phase 1 — Annotation-aware evidence scan

### T-1.1 — Shared scan module

- **Status:** done
- **Depends on:** none
- **Acceptance:**
  - [x] `tools/d4_scan.py` walks source, test, and IaC roots deterministically.
  - [x] It reuses the linter's annotation and test-name discovery.
  - [x] It never edits the sidecar or source.
  - [x] Unknown/missing roots fail with `D4-G*` diagnostics.

### T-1.2 — Coverage report

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] Declared active nodes/relationships are compared with annotated IDs.
  - [x] Missing, ghost, and code-ref-gap findings are reported.
  - [x] Text and JSON output are stable.
  - [x] Exit codes: `0` clean, `1` findings, `2` error.

### T-1.3 — Evidence record output

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `--evidence-out <file>` appends a scan evidence record.
  - [x] The record carries tool/version, timestamp, sidecar hashes, and counts.
  - [x] The record validates with `d4 evidence validate`.

### T-1.4 — Scan tests and fixtures

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] Payment example scan is clean.
  - [x] Missing and ghost annotation fixtures fail.
  - [x] Determinism test byte-compares two runs.
  - [x] `tests/test_scan.py` covers text and JSON.

---

## Phase 2 — IaC linkage

### T-2.1 — IaC patterns

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] Terraform `ArchID`/`arch_id` tags are recognized.
  - [x] Kubernetes `d4.io/arch-id` labels/annotations are recognized.
  - [x] Compose `d4.arch-id` labels are recognized.
  - [x] Patterns are documented and deterministic.

### T-2.2 — Linkage report

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] Active containers/components report linked vs unlinked.
  - [x] `--strict-iac` fails on unlinked elements; default is advisory.
  - [x] The report distinguishes source annotations from IaC tags.

### T-2.3 — IaC fixtures

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] A tagged Kubernetes/Compose fixture links.
  - [x] An untagged container is reported.
  - [x] `tests/test_iac_linkage.py` covers the patterns.

---

## Phase 3 — Contract content and compatibility

### T-3.1 — Contract adapters

- **Status:** done
- **Depends on:** none
- **Acceptance:**
  - [x] `tools/d4_contract_adapters.py` parses JSON Schema, OpenAPI, AsyncAPI,
        and ODCS documents.
  - [x] It extracts a title/version where the standard provides one.
  - [x] Parse failures are actionable `D4-G*` findings.
  - [x] `other` remains reference-only.

### T-3.2 — Content validation

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] `d4 contracts validate --check-content` parses local contract files.
  - [x] Missing/invalid content fails.
  - [x] Existing v1.4 behavior is unchanged without the flag.

### T-3.3 — Basic compatibility

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] `d4 contracts compat --before <file> --after <file> --kind <kind>`
        reports breaking changes.
  - [x] JSON Schema: removed property, type change, new required property,
        enum narrowing.
  - [x] OpenAPI: removed path/operation.
  - [x] AsyncAPI: removed channel.
  - [x] ODCS: removed property, new required property.
  - [x] Exit codes: `0` compatible, `1` breaking, `2` error.

### T-3.4 — Contract tests and examples

- **Status:** done
- **Depends on:** T-3.2/T-3.3
- **Acceptance:**
  - [x] Payment contracts parse.
  - [x] Negative fixtures cover each breaking-change class.
  - [x] `tests/test_contract_content.py` covers adapters and compatibility.

---

## Phase 4 — `d4 assure`

### T-4.1 — Orchestrator

- **Status:** done
- **Depends on:** T-1.2, T-3.2
- **Acceptance:**
  - [x] `tools/d4_assure.py` runs scan, contracts, EWP, evidence, diff, and
        registry sections as requested.
  - [x] It calls shared validators; it does not duplicate their logic.
  - [x] It supports `--out` and `--json`.

### T-4.2 — Report schema and provenance

- **Status:** done
- **Depends on:** T-4.1
- **Acceptance:**
  - [x] Report has `assurance_version: "1.0"`, `status`, `generated_at`,
        `tool`, `tool_version`, `sections`, `summary`, and `provenance`.
  - [x] Provenance includes sidecar paths and SHA-256 values.
  - [x] Output is sorted and stable.

### T-4.3 — Exit codes and CI behavior

- **Status:** done
- **Depends on:** T-4.2
- **Acceptance:**
  - [x] `0` pass, `1` findings, `2` usage/load error.
  - [x] `--strict` fails on warnings.
  - [x] A missing section input is reported, not silently skipped.

### T-4.4 — Assure tests

- **Status:** done
- **Depends on:** T-4.1
- **Acceptance:**
  - [x] Clean payment run passes.
  - [x] Missing annotation and contract break fail with the right section.
  - [x] `tests/test_assure.py` covers JSON stability and exit codes.

---

## Phase 5 — Evidence index and exceptions

### T-5.1 — Evidence index

- **Status:** done
- **Depends on:** none
- **Acceptance:**
  - [x] `d4 evidence index --evidence <file>` summarizes records by subject,
        status, and type.
  - [x] Missing subjects are reported when architecture/EWP/contracts inputs
        are supplied.
  - [x] Text and JSON output are stable.

### T-5.2 — Exceptions artifact

- **Status:** done
- **Depends on:** T-5.1
- **Acceptance:**
  - [x] `schema/d4-exceptions.schema.json` defines `exceptions_version: "1.0"`.
  - [x] Exceptions carry ID, finding code, subject, owner, reason, created,
        expires, and approver.
  - [x] `tools/d4_exceptions.py validate` checks uniqueness and dates.
  - [x] Expired exceptions are reported as errors.

### T-5.3 — `d4 assure --exceptions`

- **Status:** done
- **Depends on:** T-5.2
- **Acceptance:**
  - [x] Matching findings move to an `exceptions` section.
  - [x] Expired exceptions do not suppress findings.
  - [x] The report distinguishes accepted vs expired exceptions.
  - [x] `tests/test_exceptions.py` covers both paths.

---

## Phase 6 — Docs, pilot, release

### T-6.1 — Guides and spec

- **Status:** done
- **Depends on:** Phases 1–5
- **Acceptance:**
  - [x] `docs/scan.md`, `docs/assure.md`, and
        `docs/contract-compatibility.md` exist and are indexed.
  - [x] `docs/specification.md` defines the assurance report and scan
        semantics.
  - [x] `docs/quick-reference.md` and `skills/d4/SKILL.md` cover the new
        commands.
  - [x] Migration notes cover v1.5.

### T-6.2 — Payment examples

- **Status:** done
- **Depends on:** T-1.3, T-3.2, T-4.1
- **Acceptance:**
  - [x] Payment scan report is committed or reproducible.
  - [x] Payment contract content validation is clean.
  - [x] Payment assurance report is stable.

### T-6.3 — Data-platform scan/assure pilot

- **Status:** done
- **Depends on:** T-6.2
- **Acceptance:**
  - [x] Scan runs against the data-platform annotations and IaC.
  - [x] `d4 assure` produces a report with the real contracts/EWP/evidence.
  - [x] Missing/ghost findings, if any, are recorded.
  - [x] Evidence is recorded in `docs/internal/pilot-data-platform-v1.5.md`.

### T-6.4 — Release `v1.5.0`

- **Status:** done — tag and GitHub Release published
- **Depends on:** T-6.1–T-6.3
- **Acceptance:**
  - [x] Version strings, changelog, spec, manifest, and schema descriptions
        agree on `1.5.0`.
  - [x] Full gate and tag CI pass.
  - [x] Tag and GitHub Release published.
  - [x] Release notes state added, changed, and deferred items.

---

## v1.5.1 edge-aware label placement (2026-12-14)

- [x] Treat other edges' segments as label obstacles.
- [x] Two-pass placement: edge-free preferred, node/label-clear fallback.
- [x] Regression test for edge-segment avoidance.
- [x] Data-platform L2-control without portal navigation is clean.
- [x] Regenerate Draw.io and theme goldens.
- [x] Record v1.5.1 evidence.
- [x] `v1.5.1` released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.5.1>

## Done definition

- [x] All tasks done or explicitly deferred.
- [x] Scan, contract content/compatibility, and assure reports are stable.
- [x] Evidence index and exceptions work.
- [x] Payment and data-platform pilots are recorded.
- [x] Existing v1.4 behavior is preserved.
- [x] `./scripts/check.sh` passes.
- [x] `v1.5.0` tagged and released.
