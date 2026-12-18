# Plan: D4 v2.2 — Scoped Warning Budgets

**Plan ID:** PLAN-D4-011
**Status:** released — v2.2.0 published
**Author:** Architecture
**Date:** 2026-12-18
**Parent:** [`plan-v2.1.md`](plan-v2.1.md) · [v2.1.1 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.1.1)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.2.md`](tasks-v2.2.md)
**Decisions:** DEC-D4-078

---

## 1. Why v2.2

Data-platform v2.0 adoption feedback (agent-comms 045) accepted the total
warning budget but reported a masking risk: the total mixes IaC-linkage
warnings (`D4-G054`) and reference-only contract warnings (`D4-G077`), so a new
contract warning can hide under known linkage debt. Section-specific or
warning-code budgets were requested. v2.2 adds both, additively.

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v2.1** | **Modern Default Visual Style** | Default palette/typography/shapes/canvas |
| **v2.1.1** | **Actor glyph patch** | Draw.io actor rendering fix from adoption feedback |
| **v2.2** | **Scoped Warning Budgets** | Per-code and per-section warning budgets in policy/conformance/portfolio |
| v2.3 | Visual/print polish | Stronger external fill, print-friendly cross-boundary width, optional `classic.yaml` |

## 3. Objective

- A `d4.policy.yaml` tier can cap warnings **by diagnostic code**
  (`max_warnings_by_code`) and **by assurance section**
  (`max_section_warnings`).
- `d4 conformance` enforces the scoped budgets with new diagnostics
  (`D4-G126` per-code, `D4-G127` per-section) and reports observed
  per-code/per-section warning counts.
- `d4 portfolio --policy` surfaces the same findings; no portfolio shape
  change beyond the conformance payload it already embeds.
- The total `max_warnings` budget is unchanged; scoped budgets are additive
  optional fields, so existing policies validate unchanged
  (`policy_version` stays `1.0`).

## 4. Scope

### In scope

- `schema/d4-policy.schema.json`: optional `max_warnings_by_code` (keys
  `D4-Gxxx`) and `max_section_warnings` (keys from the assurance section
  enum) on tiers.
- `tools/d4_policy.py`: parse/validate/list the new fields.
- `tools/d4_conformance.py`: count warning findings by code and by section,
  emit `D4-G126`/`D4-G127` findings, include observed counts in the report.
- `tools/d4_portfolio.py`: conformance payload flows through unchanged
  (verify; findings include the new codes).
- Docs: `policy.md`, `conformance.md`, `portfolio.md`, `governance.md`,
  spec §9.8; decision log; pilot evidence.
- Payment example policy exercises scoped budgets; tests and gate.

### Out of scope

- Severity classes beyond error/warning; error budgets stay total-only.
- Exception/approval workflows; dashboards; remediation.
- Sidecar schema changes (stays `1.0`).
- v2.3 visual/print polish items.

## 5. Phases

### Phase 1 — Policy schema and loader (High)

**Changes:**

- Schema: `max_warnings_by_code` (object, `propertyNames` pattern
  `^D4-G\d{3}$`, integer values ≥ 0) and `max_section_warnings` (object,
  `propertyNames` from the section enum, integer values ≥ 0), both optional
  with default `{}`.
- Loader: `RiskTier` gains both fields; unknown section keys and malformed
  code keys fail with `D4-G120`; `policy list` includes them.

**Verification:** schema/loader unit tests; payment policy validates.

### Phase 2 — Conformance enforcement and surfacing (High)

**Changes:**

- Count warning findings per code (across the whole report) and per section
  from `sections[*].findings` (`severity == "warning"`).
- Exceeding a per-code budget emits `D4-G126`; exceeding a per-section budget
  emits `D4-G127`; both list the code/section, observed count, and budget.
- The conformance report's `requirements` gains the scoped budgets and the
  assurance summary gains `warnings_by_code`/`warnings_by_section` observed
  counts; CLI text output prints the breakdown when budgets are configured.
- Portfolio passes the conformance payload through; findings flow into the
  existing attention logic.

**Verification:** unit + end-to-end conformance tests; portfolio test.

### Phase 3 — Docs, tests, artifacts, release (Medium)

**Changes:**

- Spec §9.8, `policy.md`, `conformance.md`, `portfolio.md`,
  `governance.md`, decision DEC-D4-078, CHANGELOG, version strings to
  `2.2.0`, payment reference artifacts regenerated.
- Payment example policy gains a scoped-budget demonstration; full gate and
  tag CI; release and data-platform adoption note.

**Verification:** full gate and tag CI pass; release published.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | Scoped warning budgets are per-code and per-section, additive optional tier fields | accepted — DEC-D4-078 |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Scoped budgets mask the total budget | M | M | Total `max_warnings` check unchanged and still applies |
| Assurance findings shape varies | L | M | Count only `severity == "warning"` findings in `sections[*].findings`; missing lists count as zero |
| Existing policies break | L | H | Fields optional with `{}` defaults; old policies validate unchanged |

## 8. Definition of done

- Policy schema/loader/list support scoped budgets with validation.
- Conformance enforces `D4-G126`/`D4-G127` and reports observed counts.
- Portfolio surfaces the findings through its existing conformance payload.
- Spec and contracts describe the fields and diagnostics.
- Tests, payment policy fixture, and goldens updated; artifacts regenerated.
- Full gate and tag CI pass; `v2.2.0` tagged and released.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
