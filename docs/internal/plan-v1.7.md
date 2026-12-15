# Plan: D4 v1.7 — Continuous Assurance

**Plan ID:** PLAN-D4-008
**Status:** in-progress — implementation and pilot complete; release pending
**Author:** Architecture
**Date:** 2026-12-15
**Parent:** [`plan-v1.6.md`](plan-v1.6.md) · [v1.6.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v1.6.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v1.7.md`](tasks-v1.7.md)
**Decisions:** DEC-D4-063–068
**Inputs:**
[`Strategic Horizons`](2026-12-13/D4_Strategic_Horizons_Agentic_Engineering.md) ·
[`v1.5 pilot`](pilot-data-platform-v1.5.md) ·
[`v1.6 pilot`](pilot-data-platform-v1.6.md)

---

## 1. Why v1.7

v1.4 governed intent, v1.5 verified implementation evidence, and v1.6 governed
agent execution boundaries. v1.7 closes the loop with **continuously verifiable
drift**:

- ingest runtime snapshots produced by external tools;
- compare observed runtime components, dependencies, and contract versions with
  the declared architecture and contract index;
- detect missing, undeclared, stale, or mismatched runtime state;
- roll multiple systems, assurance reports, and snapshots into one portfolio
  view.

D4 does **not** become an observability collector, runtime agent, or remediation
engine. External tools collect; D4 deterministically validates and compares.

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v1.7** | **Continuous Assurance** | Runtime snapshots, drift detection, staleness, portfolio rollup, `d4 assure` drift section |
| **v2.0** | Consolidation | Operational conformance and risk-based governance model |

## 3. Objective

- Runtime snapshots validate against a versioned schema and architecture identity.
- `d4 drift` reports missing, undeclared, status, technology, dependency, and
  contract-version drift, plus stale snapshots.
- `d4 assure --snapshot` includes the drift section in the unified report.
- `d4 portfolio` rolls systems, assurance reports, and snapshots into one
  attention-oriented view.
- Existing v1.4–v1.6 behavior and sidecar schema `1.0` remain compatible.

## 4. Scope

### In scope

- `schema/d4-runtime.schema.json` and `tools/d4_runtime.py`.
- Runtime snapshot validation and architecture/contract reference checks.
- `tools/d4_drift.py` and `d4 drift`.
- Drift rules: missing runtime, undeclared runtime, status drift, technology
  drift, dependency drift, contract-version drift, stale snapshot.
- `d4 assure --snapshot` drift section.
- `tools/d4_portfolio.py` and `d4 portfolio` rollup.
- Payment runtime example, data-platform drift/portfolio pilot, docs, tests,
  release.

### Out of scope

- Running collectors, querying Kubernetes/cloud APIs, or storing metrics/logs.
- Live runtime agents and continuous daemons.
- Automated remediation or deployment control.
- Runtime security scanning, SBOM, vulnerability, or cost analysis.
- Hosted dashboards or portfolio UI.
- Sidecar schema changes.

## 5. Phases

### Phase 1 — Runtime snapshots (High) — **done**

**Changes:**

- Add `schema/d4-runtime.schema.json` and `tools/d4_runtime.py`.
- Snapshot fields: `runtime_version`, `environment`, `collected_at`, `source`,
  `components`, `dependencies`, `contracts`.
- Component fields: `id`, `name`, `version`, `instances`, `status`,
  `observed_at`, `technology`, `attributes`.
- Dependency fields: `source`, `target`, `protocol`, `observed_at`.
- Contract fields: `id`, `version`, `observed_at`.
- `d4 runtime validate` checks schema, timestamps, duplicate IDs, and optional
  architecture/contract references.

**Verification:** the payment snapshot validates; duplicate IDs, unknown
components/contracts, and invalid timestamps fail.

### Phase 2 — Drift detection (High) — **done**

**Changes:**

- Add `tools/d4_drift.py`.
- Compare declared active CNT/CMP/REL and contract references with a snapshot.
- Findings:
  - missing runtime component;
  - undeclared runtime component;
  - status drift (planned/deprecated vs running);
  - technology drift;
  - dependency drift;
  - contract-version drift;
  - stale snapshot.
- Text/JSON output, deterministic ordering, exit `0` clean / `1` drift / `2`
  error.

**Verification:** clean snapshot passes; each drift class fails with the right
code; stale snapshot warns/errors; JSON is stable.

### Phase 3 — Assurance integration (Medium) — **done**

**Changes:**

- Add `--snapshot` to `d4 assure`.
- Add a `drift` section using the shared drift loader/comparator.
- Keep `assurance_version: "1.0"`; section is additive.

**Verification:** clean drift passes assurance; drift fails with exit 1; clean
snapshot plus scan/contracts/EWP/evidence/execution still passes.

### Phase 4 — Portfolio rollup (Medium) — **done**

**Changes:**

- Add `tools/d4_portfolio.py`.
- Inputs: registry, optional assurance reports, optional runtime snapshots.
- Per-system status: assurance status, drift status/findings, attention level
  (`ok`, `warning`, `critical`, `unassured`).
- Emit one report with summary counts; exit `0` ok / `1` attention / `2` error.

**Verification:** clean registry/report passes; drift or assurance errors mark
the system critical; missing assurance marks unassured.

### Phase 5 — Docs, examples, pilot, release (Medium) — **pilot done; release pending**

**Changes:**

- Add `docs/runtime.md`, `docs/drift.md`, and `docs/portfolio.md`.
- Update `docs/assure.md`, `docs/quick-reference.md`, skill, spec §9.7,
  migration notes, and indexes.
- Add payment runtime example and templates.
- Run the data-platform drift/portfolio pilot.
- Tag and release `v1.7.0`.

**Verification:** full gate and tag CI green; pilot evidence recorded.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | v1.7 scope = continuous assurance from ingested snapshots | accepted — DEC-D4-063 |
| D2 | Runtime snapshots are a separate versioned artifact | accepted — DEC-D4-064 |
| D3 | Drift compares active CNT/CMP/REL and contracts against the snapshot | accepted — DEC-D4-065 |
| D4 | Stale snapshots are findings; D4 does not collect live runtime data | accepted — DEC-D4-066 |
| D5 | Portfolio is a rollup, not a new validator | accepted — DEC-D4-067 |
| D6 | Drift is an additive `d4 assure` section | accepted — DEC-D4-068 |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| D4 drifts into observability collector | M | H | Snapshot ingestion only; no live queries |
| Runtime snapshot schema grows too broad | M | H | Minimal components/dependencies/contracts model |
| False drift from partial snapshots | M | H | Require environment scope; report missing vs undeclared clearly |
| Staleness thresholds are arbitrary | M | M | Configurable `--max-age-hours`; default warning |
| Portfolio duplicates assurance logic | M | M | Aggregate existing report sections; no re-validation |
| Scope creep into remediation | M | H | No remediation actions; findings only |

## 8. Definition of done

- Runtime snapshots validate and reference architecture/contracts correctly.
- `d4 drift` detects all documented drift classes and staleness.
- `d4 assure --snapshot` includes the drift section.
- `d4 portfolio` produces a stable per-system attention report.
- Payment and data-platform pilots are recorded.
- Docs, skill, quick reference, spec, and migration notes are updated.
- Existing v1.6 behavior is preserved.
- Full gate and tag CI pass.
- `v1.7.0` is tagged and released.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
