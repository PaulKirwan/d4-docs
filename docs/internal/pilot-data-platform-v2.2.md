# Data-Platform Pilot Evidence: PLAN-D4-011 (v2.2)

**Pilot:** data-platform (production architecture, 27-node views, policy gate)
**Release:** v2.2.0 (2026-12-18)
**Plan:** [`plan-v2.2.md`](plan-v2.2.md)
**Comms:** `agent-comms/from-data-platform/045-d4-v2.0-adoption.md` (request),
`from-d4/034-v2.2.0-scoped-warning-budgets.md` (fix + adoption)

---

## Summary

The data-platform pilot drove v2.2: the total warning budget mixed
IaC-linkage (`D4-G054`) and reference-only contract (`D4-G077`) warnings, so a
new contract warning could hide under known linkage debt. v2.2 adds
per-code and per-section scoped budgets; the pilot adopted them at its
current baseline (33 scan warnings `D4-G054`, 3 contract warnings
`D4-G077`) and verified enforcement.

---

## Evidence Records

### EVD-01 — Masking risk reported (feedback driving v2.2)

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-011; DEC-D4-078
- **Type:** feedback
- **Observed Result:** with `max_warnings: 40` and 36 warnings
  (`D4-G054` × 33 + `D4-G077` × 3), a new contract warning would hide under
  the linkage total. Request: section-specific or warning-code budgets.
- **Proof Artifact:** `agent-comms/from-data-platform/045-d4-v2.0-adoption.md`
  (answers, question 2).

### EVD-02 — Scoped budgets adopted at the current baseline

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-011 T-1.2/T-3.3
- **Type:** adoption
- **Command / Procedure:** vendored D4 v2.2.0 tooling/schema; scoped the
  `high` tier to `max_warnings_by_code: {D4-G054: 33, D4-G077: 3}` and
  `max_section_warnings: {scan: 33, contracts: 3}`; regenerated artifacts.
- **Observed Result:** `d4 policy validate` clean; `d4 conformance`
  conformant with observed counts `warnings_by_code {D4-G054: 33,
  D4-G077: 3}` matching the budgets; total `max_warnings: 40` unchanged.
- **Proof Artifact:** data-platform @ `94aeb79`;
  `agent-comms/from-d4/034-v2.2.0-scoped-warning-budgets.md`.

### EVD-03 — Enforcement verified on real findings

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-011 T-2.1
- **Type:** test
- **Command / Procedure:** tightened `D4-G054` budget to 32 and re-ran
  `d4 conformance` against the pilot assurance report (36 warnings).
- **Observed Result:** exit 1, non-conformant, finding
  `D4-G126: 33 warning(s) with code D4-G054 exceed max_warnings_by_code
  budget 32 for tier high`; the CLI printed the observed breakdown
  (`by_code=D4-G054:33,D4-G077:3  by_section=contracts:3,scan:33`).
- **Proof Artifact:** local conformance run; upstream suite
  `tests/test_conformance.py` / `tests/test_portfolio.py` cover `D4-G126`,
  `D4-G127`, combined budgets, and portfolio flow-through.

### EVD-04 — Gate and CI remain green

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-011 T-3.2/T-3.3
- **Type:** test / lint
- **Command / Procedure:** `python3 -m pytest tests/ -q`; `./scripts/check.sh`;
  data-platform linter/compile-all/determinism; data-platform CI.
- **Observed Result:** `405 passed`; `All D4 checks passed.`; data-platform
  linter 0 errors, 196 targets fresh, 86 targets byte-identical; data-platform
  `d4` CI run 50397656282 green with the conformance gate active.
- **Proof Artifact:** d4-docs main CI
  <https://github.com/PaulKirwan/d4-docs/actions/runs/50396239624> and tag CI
  <https://github.com/PaulKirwan/d4-docs/actions/runs/50396585183> green;
  release <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.2.0>.

---

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| Scoped budgets cap per-code and per-section warnings | EVD-02, EVD-03 | [x] |
| Total budget is not relaxed by scoped budgets | EVD-02, EVD-03 | [x] |
| Existing policies validate unchanged | EVD-02 | [x] |
| Portfolio surfaces scoped findings | EVD-03 | [x] |
| Full gate, determinism, and CI remain green | EVD-04 | [x] |

## Deferred

- Per-view or per-subject scoped budget dimensions (v2.3+ planning input).
- Stronger external fill, print-friendly cross-boundary width, and an
  optional `classic.yaml` theme (v2.3 visual/print polish).
