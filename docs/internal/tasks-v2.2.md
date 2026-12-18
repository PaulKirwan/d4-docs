# Tasks: PLAN-D4-011 (v2.2)

**Status:** v2.2.0 released; data-platform adoption in progress
**Last updated:** 2026-12-18
**Plan:** [`plan-v2.2.md`](plan-v2.2.md)
**Decisions:** DEC-D4-078

## Summary

Scoped warning budgets from data-platform feedback 045: optional per-code
(`max_warnings_by_code`) and per-section (`max_section_warnings`) tier budgets,
enforced by `d4 conformance` (`D4-G126`/`D4-G127`) and surfaced through
`d4 portfolio --policy`. Total `max_warnings` is unchanged; existing policies
validate unchanged.

## Phase 1 — Policy schema and loader

### T-1.1 — Schema and loader for scoped budgets

- **Status:** done
- **Depends on:** —
- **Acceptance:**
  - [x] `schema/d4-policy.schema.json` gains optional `max_warnings_by_code`
        (`D4-Gxxx` keys, integer ≥ 0) and `max_section_warnings` (section-enum
        keys, integer ≥ 0) on tiers, defaulting to `{}`.
  - [x] `RiskTier` carries both fields; malformed code keys and unknown
        section keys fail with `D4-G120`; `policy list` includes them.
  - [x] Existing policies without the fields validate unchanged.

### T-1.2 — Payment policy fixture

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `examples/payment/d4.policy.yaml` demonstrates scoped budgets
        (`max_warnings_by_code`, `max_section_warnings`) on the `high` tier.
  - [x] `d4 policy validate` passes on the example; template updated.

## Phase 2 — Conformance enforcement and surfacing

### T-2.1 — Per-code and per-section budget evaluation

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] Warning findings are counted per code across the whole report and per
        section from `sections[*].findings` (`severity == "warning"`).
  - [x] Exceeding a per-code budget emits `D4-G126`; exceeding a per-section
        budget emits `D4-G127`; messages name the code/section, observed
        count, and budget.
  - [x] Total `max_warnings` (`D4-G123`) is unchanged and still applies.
  - [x] Conformance report `requirements` includes the scoped budgets;
        assurance summary includes `warnings_by_code` and
        `warnings_by_section`; CLI text prints the breakdown.

### T-2.2 — Portfolio surfacing

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] `d4 portfolio --policy` flows `D4-G126`/`D4-G127` findings through the
        existing per-system conformance payload (status, summary, findings).
  - [x] Non-conformant systems remain attention `critical`; no other
        portfolio shape change.

## Phase 3 — Docs, tests, artifacts, release

### T-3.1 — Docs and spec

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] Spec §9.8 documents the fields, counting rules, and diagnostics.
  - [x] `policy.md` (fields, file shape, diagnostics), `conformance.md`
        (evaluation rules, report shape, diagnostics), `portfolio.md`, and
        `governance.md` updated; decision DEC-D4-078 recorded; CHANGELOG.

### T-3.2 — Tests and regenerated artifacts

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] Schema/loader/conformance/portfolio tests cover scoped budgets,
        including combined budgets, zero budgets, and unchanged behavior
        without the fields.
  - [x] Payment reference artifacts and goldens regenerated at `2.2.0`.
  - [x] `./scripts/check.sh` passes.

### T-3.3 — Release `v2.2.0`

- **Status:** done
- **Depends on:** T-3.2
- **Acceptance:**
  - [x] Version strings, changelog, spec, manifest, and schema descriptions
        agree on `2.2.0`.
  - [x] Full gate and tag CI pass.
  - [x] Tag and GitHub Release published.
  - [x] Release notes state added, changed, and deferred items.
  - [ ] Data-platform adoption note passed in the comms channel.

---

## Done definition

- [x] All tasks done or explicitly deferred.
- [x] Scoped warning budgets are enforced and surfaced without changing
      existing policy behavior.
- [x] Spec/docs/artifacts/goldens/tests are updated.
- [x] `./scripts/check.sh` passes.
- [x] `v2.2.0` tagged and released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.2.0>
