# Plan: D4 v2.0 — Operational Conformance and Risk-Based Governance

**Plan ID:** PLAN-D4-009
**Status:** in-progress — implementation and pilot complete; release pending
**Author:** Architecture
**Date:** 2026-12-18
**Parent:** [`plan-v1.7.md`](plan-v1.7.md) · [v1.7.1 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v1.7.1)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.0.md`](tasks-v2.0.md)
**Decisions:** DEC-D4-069–074
**Inputs:**
[`Strategic Horizons`](2026-12-13/D4_Strategic_Horizons_Agentic_Engineering.md) ·
[`v1.5 pilot`](pilot-data-platform-v1.5.md) ·
[`v1.6 pilot`](pilot-data-platform-v1.6.md) ·
[`v1.7 pilot`](pilot-data-platform-v1.7.md)

---

## 1. Why v2.0

v1.4 through v1.7 built the governance chain piece by piece:

- v1.4 governed intent (EWPs, contracts, evidence, diff, registry);
- v1.5 verified implementation evidence and unified assurance;
- v1.6 governed agent execution boundaries and approvals;
- v1.7 ingested runtime snapshots, detected drift, and rolled up portfolios.

v2.0 consolidates those pieces into an **operational conformance and
risk-based governance model**:

- declare an organization's risk tiers and the controls each tier requires in a
  separate versioned governance policy;
- classify systems into risk tiers with an explicit default;
- evaluate existing assurance reports against the policy deterministically;
- surface risk tier and conformance in portfolio rollups;
- document the end-to-end governance chain in one place.

D4 **does not** collect runtime data, host dashboards, remediate drift, run
agents, or silently approve exceptions. Policy defines the organization's
expectations; D4 enforces them over existing evidence.

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v1.7 / v1.7.1** | **Continuous Assurance** | Runtime snapshots, drift, portfolio attention, adoption fixes |
| **v2.0** | **Consolidation** | Governance policy, risk tiers, operational conformance, portfolio risk view, governance overview |

## 3. Objective

- `d4.policy.yaml` is a versioned governance policy with four closed risk tiers
  (`low`, `medium`, `high`, `critical`), a default tier, and system assignments.
- Each tier declares required assurance sections, error/warning budgets, and an
  optional maximum snapshot age.
- `d4 policy validate` / `d4 policy list` validates and inspects policies.
- `d4 conformance` evaluates an assurance report against the policy for a
  system and emits a deterministic conformance report.
- `d4 portfolio --policy` annotates systems with risk tier and conformance;
  non-conformant systems become `critical`; no-policy behavior is unchanged.
- The governance chain, policy, and conformance are documented, piloted on
  data-platform, and released with sidecar schema `1.0` unchanged.

## 4. Scope

### In scope

- `schema/d4-policy.schema.json` and `tools/d4_policy.py`.
- `tools/d4_conformance.py` and `d4 conformance`.
- `d4 portfolio --policy` additive integration.
- Policy/conformance diagnostics `D4-G120`–`D4-G125`.
- Payment policy example, policy template, project starter policy.
- Governance overview and policy/conformance guides; spec §9.8.
- Data-platform conformance/portfolio pilot, docs, tests, release `v2.0.0`.

### Out of scope

- Component-level risk classification or sidecar schema changes; system-level
  tiers only.
- Live collection, observability storage, dashboards, remediation, or
  deployment control.
- Agent runtime, sandboxing, secrets, model/prompt management, or identity
  providers.
- Runtime security scanning, SBOM, vulnerability, or cost analysis.
- Policy authoring UI, workflow engine, or automatic exception approval.

## 5. Phases

### Phase 1 — Governance policy artifact (High) — **done**

**Changes:**

- Add `schema/d4-policy.schema.json` with `policy_version: "1.0"`,
  `default_tier`, closed `tiers` (`low`, `medium`, `high`, `critical`), and
  `systems` assignments (`id`, `tier`, optional `owner`, `rationale`, `notes`).
- Each tier declares optional `required_sections` (assurance section names),
  `max_errors` (default `0`), `max_warnings` (integer or null; default null for
  no limit), and `max_snapshot_age_hours` (number or null).
- Add `tools/d4_policy.py`: schema/version checks, defaults, duplicate-system
  detection, `d4 policy validate`, `d4 policy list`.
- Add `examples/payment/d4.policy.yaml`, policy template, and project starter
  policy; wire manifest, `d4_init`, and tests.

**Verification:** payment policy validates; unknown keys, duplicate systems,
missing tier definitions, and invalid versions fail with `D4-G120`.

### Phase 2 — Operational conformance (High) — **done**

**Changes:**

- Add `tools/d4_conformance.py`:
  - loads a policy and an assurance JSON report;
  - resolves the system from `--system` or a single provenance sidecar;
  - checks required sections present and not `error`;
  - checks report status/errors against `max_errors`;
  - checks warnings against `max_warnings`;
  - checks drift `collected_at` against `max_snapshot_age_hours` using `--now`;
  - emits `conformance_version: "1.0"` with policy, system/tier, assurance
    summary, resolved requirements, findings, and summary.
- Findings: `D4-G121` required section missing/error; `D4-G122` error budget or
  report error; `D4-G123` warning budget; `D4-G124` freshness requirement;
  `D4-G125` conformance usage/input/mapping error.
- Text/JSON output stable; exit `0` conformant, `1` non-conformant, `2` error.
- Wire umbrella `d4 conformance`.

**Verification:** payment assurance report conforms under a high-tier policy;
missing sections, budgets, and stale snapshots fail with the right codes;
system inference/default tier work; malformed inputs exit `2`.

### Phase 3 — Portfolio risk integration (Medium) — **done**

**Changes:**

- Add `--policy` to `d4 portfolio`.
- Add top-level `policy` metadata when supplied; per-system `risk`
  (`tier`, `source`) and `conformance` (`status`, `summary`, `findings`).
- Non-conformant systems become `critical`; `unassured` systems stay
  `unassured`; no-policy output is unchanged.
- Add `conformant`/`non_conformant` summary counts when policy is supplied;
  keep `portfolio_version: "1.0"` and report determinism.

**Verification:** policy portfolio marks non-conformant systems critical;
conformant/unassured/default-tier/invalid-policy cases covered; existing
portfolio tests unchanged.

### Phase 4 — Docs, examples, pilot, release (Medium) — **docs/pilot done; release pending**

**Changes:**

- Add `docs/policy.md`, `docs/conformance.md`, and `docs/governance.md`
  (consolidated governance chain overview).
- Update `docs/portfolio.md`, `docs/assure.md`, `docs/quick-reference.md`,
  skill, spec §9.8, migration notes, indexes, templates, and changelog.
- Run the data-platform v2.0 pilot: policy validate/list, conformant and
  non-conformant conformance results, and portfolio risk view.
- Update version strings/goldens to `2.0.0`; tag and release `v2.0.0`; reply to
  data-platform.

**Verification:** full gate and tag CI green; pilot evidence recorded; release
published.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | v2.0 scope = operational conformance from a declared risk policy | accepted — DEC-D4-069 |
| D2 | Policy is a separate `d4.policy.yaml` artifact with four risk tiers and system assignments | accepted — DEC-D4-070 |
| D3 | Tier requirements are required sections, error/warning budgets, and snapshot freshness | accepted — DEC-D4-071 |
| D4 | `d4 conformance` is deterministic and consumes assurance reports; exit `0`/`1`/`2` | accepted — DEC-D4-072 |
| D5 | Portfolio `--policy` is additive; non-conformant becomes `critical`, no-policy unchanged | accepted — DEC-D4-073 |
| D6 | Consolidation docs define the governance chain and per-system risk tiers; no live collection/remediation | accepted — DEC-D4-074 |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Policy grows into a general workflow engine | M | H | Closed fields: four tiers, sections, budgets, freshness only |
| Risk tiers become rubber-stamps | M | M | Explicit budgets, default tier, versioned policy, non-conformant critical attention |
| Portfolio behavior changes without policy | L | H | `--policy` is opt-in; add regression tests for no-policy output |
| Warning budgets mask real findings | M | M | Warnings remain in assurance report; policy violations are distinct findings |
| Conformance duplicates validators | M | M | Consumes existing assurance JSON; does not re-run scan/contracts/EWP/evidence/execution |
| System-level tiers are too coarse | M | M | Document system-level scope; component-level risk deferred |
| Scope creep into security/SBOM/remediation | M | H | Explicit out-of-scope list; D4 remains ingestion/evaluation only |

## 8. Definition of done

- `d4.policy.yaml` schema and validator are implemented with tests.
- `d4 conformance` evaluates required sections, error/warning budgets, and
  snapshot freshness with deterministic output.
- `d4 portfolio --policy` adds risk tier/conformance and critical attention for
  non-conformant systems without changing no-policy output.
- Governance overview, policy, conformance, spec §9.8, quick reference, skill,
  migration notes, templates, and indexes are updated.
- Payment example and data-platform pilot evidence are recorded.
- Existing v1.4–v1.7 behavior and sidecar schema `1.0` remain compatible.
- Full gate and tag CI pass.
- `v2.0.0` is tagged and released.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
