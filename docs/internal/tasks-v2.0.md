# Tasks: PLAN-D4-009 (v2.0)

**Status:** in-progress — implementation and pilot complete; release pending
**Last updated:** 2026-12-18
**Plan:** [`plan-v2.0.md`](plan-v2.0.md)
**Decisions:** DEC-D4-069–074
**Related:** [Specification](../specification.md) · [Governance policy](../policy.md) · [Conformance](../conformance.md) · [Governance overview](../governance.md) · [Portfolio](../portfolio.md)

## Summary

| Phase | Tasks | Done |
| :--- | ---: | ---: |
| 1 — Governance policy artifact | 4 | 4 |
| 2 — Operational conformance | 3 | 3 |
| 3 — Portfolio risk integration | 2 | 2 |
| 4 — Docs, examples, pilot, release | 4 | 3 |
| **Total** | **13** | **12** |

---

## Phase 1 — Governance policy artifact

### T-1.1 — Policy schema

- **Status:** done
- **Depends on:** none
- **Acceptance:**
  - [x] `schema/d4-policy.schema.json` validates `policy_version: "1.0"`.
  - [x] `default_tier` and closed tiers `low`, `medium`, `high`, `critical` are
        required.
  - [x] Each tier declares optional `required_sections`, `max_errors`,
        `max_warnings` (integer or null), and `max_snapshot_age_hours` (number
        or null).
  - [x] `systems` assignments use `SYS-*` IDs, tier enum, optional `owner`,
        `rationale`, and `notes`; unknown keys fail.

### T-1.2 — Policy loader and CLI

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `tools/d4_policy.py` loads policy with defaults, version check,
        duplicate-system detection, and tier resolution (`explicit`/`default`).
  - [x] `d4 policy validate --policy ...` validates and reports a stable
        summary (`D4-G120` on load/schema/duplicate errors).
  - [x] `d4 policy list --policy ... --json` lists tiers and explicit system
        assignments deterministically.

### T-1.3 — Policy examples and templates

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `examples/payment/d4.policy.yaml` validates and assigns `SYS-PAY` to
        `high`.
  - [x] `templates/documents/policy-template.yaml` exists and documents all
        fields.
  - [x] `templates/project/d4.policy.yaml` is included in the project starter.

### T-1.4 — Policy tests and wiring

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `tests/test_policy.py` covers valid payment policy, unknown keys,
        duplicate system IDs, missing tier definition, invalid version, list,
        and umbrella delegation.
  - [x] Manifest, `tests/test_init.py`, and `scripts/check.sh` include the
        policy schema/tool/example.

---

## Phase 2 — Operational conformance

### T-2.1 — Conformance evaluator

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `tools/d4_conformance.py` loads policy and assurance report; system
        resolves from `--system` or a single provenance sidecar.
  - [x] Missing/error required sections emit `D4-G121`.
  - [x] Report status/errors over `max_errors` emit `D4-G122`.
  - [x] Warnings over `max_warnings` emit `D4-G123` (null = unlimited).
  - [x] Drift `collected_at` over `max_snapshot_age_hours` (or missing/invalid
        drift data) emits `D4-G124`.
  - [x] Invalid report/policy/system/freshness inputs and mapping errors use
        `D4-G120` (policy) or `D4-G125` (conformance input/usage).

### T-2.2 — Conformance report and CLI

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] Emits `conformance_version: "1.0"`, `status` (`conformant`/
        `non-conformant`), policy, system/tier/source, assurance summary,
        requirements, findings, and summary.
  - [x] Text/JSON output is stable; `--now` fixes freshness evaluation.
  - [x] Exit codes: `0` conformant, `1` non-conformant, `2` usage/load error.
  - [x] `d4 conformance` delegates through the umbrella CLI.

### T-2.3 — Conformance tests

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] `tests/test_conformance.py` covers conformant report, missing/error
        section, error/warning budgets, null warning limit, stale/missing
        freshness, default tier, explicit vs inferred system, malformed report
        and policy, and JSON stability.

---

## Phase 3 — Portfolio risk integration

### T-3.1 — `d4 portfolio --policy`

- **Status:** done
- **Depends on:** T-2.1, T-2.2
- **Acceptance:**
  - [x] `--policy` is optional; no-policy output and behavior are unchanged.
  - [x] With policy: top-level `policy` (`path`, `default_tier`), per-system
        `risk` (`tier`, `source`) and `conformance` (`status`, `summary`,
        `findings`), plus `conformant`/`non_conformant` summary counts.
  - [x] Non-conformant systems become `critical`; `unassured` stays
        `unassured`; invalid policy fails with `D4-G120`.
  - [x] `portfolio_version` remains `"1.0"`.

### T-3.2 — Portfolio policy tests

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] `tests/test_portfolio.py` covers conformant policy run, non-conformant
        critical attention, default tier, unassured with policy, invalid policy,
        no-policy regression, and JSON stability.

---

## Phase 4 — Docs, examples, pilot, release

### T-4.1 — Guides, spec, and consolidation docs

- **Status:** done
- **Depends on:** Phases 1–3
- **Acceptance:**
  - [x] `docs/policy.md`, `docs/conformance.md`, and `docs/governance.md`
        exist and are indexed.
  - [x] `docs/portfolio.md`, `docs/assure.md`, `docs/quick-reference.md`,
        skill, spec §9.8, migration notes, and changelog cover v2.0 and
        `D4-G120`–`D4-G139`.
  - [x] Governance overview links the architecture→EWP→execution→evidence→
        assurance→runtime→portfolio→policy/conformance chain.

### T-4.2 — Examples, templates, manifest, and gate

- **Status:** done
- **Depends on:** T-4.1
- **Acceptance:**
  - [x] Payment policy, policy template, project starter policy, manifest
        entries, and `tests/test_init.py` are updated.
  - [x] `scripts/check.sh` validates the payment policy, runs conformance, and
        exercises portfolio with a policy fixture.
  - [x] Version strings and reference goldens use `2.0.0`; sidecar schema remains
        `1.0`.

### T-4.3 — Data-platform policy/conformance pilot

- **Status:** done
- **Depends on:** T-4.2
- **Acceptance:**
  - [x] A data-platform policy validates and lists tiers/assignment.
  - [x] Conformance produces both conformant and non-conformant results with
        expected codes (required section/budget cases).
  - [x] Portfolio with policy shows risk tier/conformance and critical
        attention for non-conformant systems.
  - [x] Evidence is recorded in `docs/internal/pilot-data-platform-v2.0.md`.

### T-4.4 — Release `v2.0.0`

- **Status:** todo — pending release
- **Depends on:** T-4.1–T-4.3
- **Acceptance:**
  - [ ] Version strings, changelog, spec, manifest, and schema descriptions
        agree on `2.0.0`.
  - [ ] Full gate and tag CI pass.
  - [ ] Tag and GitHub Release published.
  - [ ] Release notes state added, changed, and deferred items.
  - [ ] Data-platform adoption request sent.

---

## Done definition

- [x] All tasks done or explicitly deferred.
- [x] Governance policy validates with risk tiers and system assignments.
- [x] Conformance evaluates required sections, error/warning budgets, and
      snapshot freshness deterministically.
- [x] Portfolio policy integration is additive and marks non-conformant systems
      critical.
- [x] Governance chain, policy, conformance, spec, quick reference, skill,
      migration notes, templates, and indexes are updated.
- [x] Payment and data-platform pilots are recorded.
- [x] Existing v1.4–v1.7 behavior and sidecar schema `1.0` are preserved.
- [x] `./scripts/check.sh` passes.
- [ ] `v2.0.0` tagged and released.
