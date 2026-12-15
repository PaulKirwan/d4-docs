# Tasks: PLAN-D4-008 (v1.7)

**Status:** v1.7.1 released — Continuous Assurance and adoption fixes
**Last updated:** 2026-12-15
**Plan:** [`plan-v1.7.md`](plan-v1.7.md)
**Decisions:** DEC-D4-063–068
**Related:** [Specification](../specification.md) · [Runtime snapshots](../runtime.md) · [Drift](../drift.md) · [Portfolio](../portfolio.md)

## Summary

| Phase | Tasks | Done |
| :--- | ---: | ---: |
| 1 — Runtime snapshots | 4 | 4 |
| 2 — Drift detection | 4 | 4 |
| 3 — Assurance integration | 3 | 3 |
| 4 — Portfolio rollup | 4 | 4 |
| 5 — Docs, examples, pilot, release | 4 | 3 |
| **Total** | **19** | **18** |

---

## Phase 1 — Runtime snapshots

### T-1.1 — Runtime schema

- **Status:** done
- **Depends on:** none
- **Acceptance:**
  - [x] `schema/d4-runtime.schema.json` validates `runtime_version: "1.0"`.
  - [x] Fields: `environment`, `collected_at`, `source`, `components`,
        `dependencies`, `contracts`.
  - [x] Component fields: `id`, `name`, `version`, `instances`, `status`,
        `observed_at`, `technology`, `attributes`.
  - [x] Dependency/contract fields are closed.
  - [x] Unknown keys fail.

### T-1.2 — Runtime loader and validator

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `tools/d4_runtime.py validate` checks IDs, duplicate components,
        timestamps, and counts.
  - [x] Optional `--arch` checks component IDs exist in the architecture.
  - [x] Optional `--contracts` checks contract IDs exist in the index.
  - [x] JSON output is stable.

### T-1.3 — Runtime examples and tests

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `examples/payment/runtime.yaml` validates.
  - [x] Negative fixtures cover duplicate IDs, unknown components/contracts,
        and invalid timestamps.
  - [x] `tests/test_runtime.py` covers them.

### T-1.4 — Manifest and umbrella CLI

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `tools/d4.py runtime ...` delegates.
  - [x] Manifest and `tests/test_init.py` include the schema/tool.
  - [x] `scripts/check.sh` validates the payment runtime snapshot.

---

## Phase 2 — Drift detection

### T-2.1 — Declared-vs-observed comparison

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `tools/d4_drift.py` compares active declared CNT/CMP with observed
        components.
  - [x] Missing and undeclared components are reported.
  - [x] `planned`/`deprecated` vs running status drift is reported.
  - [x] Technology drift is reported.

### T-2.2 — Dependency and contract drift

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] Declared active relationships vs observed dependencies are compared.
  - [x] Missing/undeclared dependency drift is reported.
  - [x] Contract versions in the snapshot vs `d4.contracts.yaml` are compared.
  - [x] Contract drift is reported.

### T-2.3 — Staleness and CLI

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] `--max-age-hours` reports stale snapshots (default 24).
  - [x] Text and JSON output are stable.
  - [x] Exit codes: `0` clean, `1` drift, `2` error.
  - [x] `d4 drift` delegates.

### T-2.4 — Drift tests

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] Clean snapshot passes.
  - [x] Missing/undeclared/status/technology/dependency/contract drift tests.
  - [x] Stale snapshot test.
  - [x] `tests/test_drift.py` covers all classes and JSON stability.

---

## Phase 3 — Assurance integration

### T-3.1 — `d4 assure --snapshot`

- **Status:** done
- **Depends on:** T-2.3
- **Acceptance:**
  - [x] `--snapshot` is accepted by `d4 assure`.
  - [x] A `drift` section reports snapshot, components, and findings.
  - [x] Existing sections are unchanged.

### T-3.2 — Report stability

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] Report remains `assurance_version: "1.0"`.
  - [x] Clean snapshot passes; drift fails with exit 1.
  - [x] Section order is stable.

### T-3.3 — Assurance tests

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] Clean payment assurance with `--snapshot` passes.
  - [x] Drifted snapshot fails.
  - [x] `tests/test_assure_drift.py` covers both.

---

## Phase 4 — Portfolio rollup

### T-4.1 — Portfolio loader

- **Status:** done
- **Depends on:** T-2.3
- **Acceptance:**
  - [x] `tools/d4_portfolio.py` loads a registry, assurance reports, and
        runtime snapshots.
  - [x] Each report/snapshot maps to a registered system.
  - [x] Unknown system inputs fail with an actionable error.

### T-4.2 — Per-system rollup

- **Status:** done
- **Depends on:** T-4.1
- **Acceptance:**
  - [x] Per-system status includes assurance status, drift status, findings,
        and attention (`ok`/`warning`/`critical`/`unassured`).
  - [x] Portfolio summary counts systems with drift/findings/unassured.
  - [x] JSON is stable.

### T-4.3 — Portfolio CLI

- **Status:** done
- **Depends on:** T-4.2
- **Acceptance:**
  - [x] `d4 portfolio --registry ... --assurance ... --runtime ... [--json]`
        works.
  - [x] Exit codes: `0` ok, `1` attention, `2` error.
  - [x] Text output is readable.

### T-4.4 — Portfolio tests

- **Status:** done
- **Depends on:** T-4.2
- **Acceptance:**
  - [x] Clean registry/report/snapshot passes.
  - [x] Drift or assurance error marks a system critical.
  - [x] Missing assurance marks a system unassured.
  - [x] `tests/test_portfolio.py` covers the cases.

---

## Phase 5 — Docs, examples, pilot, release

### T-5.1 — Guides and spec

- **Status:** done
- **Depends on:** Phases 1–4
- **Acceptance:**
  - [x] `docs/runtime.md`, `docs/drift.md`, `docs/portfolio.md` exist and are
        indexed.
  - [x] `docs/assure.md`, `docs/quick-reference.md`, and the skill cover v1.7.
  - [x] Spec defines runtime/drift/portfolio and `D4-G100`–`D4-G119`.
  - [x] Migration notes cover v1.7.

### T-5.2 — Examples and templates

- **Status:** done
- **Depends on:** T-5.1
- **Acceptance:**
  - [x] Payment runtime snapshot is committed.
  - [x] Runtime snapshot template exists.
  - [x] Project starter includes an example runtime snapshot.

### T-5.3 — Data-platform drift/portfolio pilot

- **Status:** done
- **Depends on:** T-5.2
- **Acceptance:**
  - [x] A data-platform snapshot is validated against the architecture/contracts.
  - [x] Drift detects at least one missing/undeclared/status mismatch.
  - [x] Portfolio rolls up the system with the assurance report.
  - [x] Evidence is recorded in `docs/internal/pilot-data-platform-v1.7.md`.

### T-5.4 — Release `v1.7.0`

- **Status:** done — tag and GitHub Release published
- **Depends on:** T-5.1–T-5.3
- **Acceptance:**
  - [x] Version strings, changelog, spec, manifest, and schema descriptions
        agree on `1.7.0`.
  - [x] Full gate and tag CI pass.
  - [x] Tag and GitHub Release published.
  - [x] Release notes state added, changed, and deferred items.

---

## v1.7.1 adoption fixes (2026-12-15)

- [x] `d4 execute check`: strip only leading `./` segments so dot-prefixed paths
      such as `.github/workflows/d4.yml` match `.github/**`.
- [x] Add unit and end-to-end regression tests for dotfile path matching.
- [x] `d4_linter.py`: deduplicate auto-discovered registry sidecars by absolute
      normalized path; relative `--arch` paths no longer load a sidecar twice
      or emit spurious `D4-L001` errors.
- [x] Add regression test for auto-discovered registry with a relative `--arch`
      path.
- [x] Clarify `source.notes` collector/mapping provenance in runtime docs and
      template; record data-platform feedback in pilot evidence.
- [x] Regenerate `1.7.1` reference goldens and bump version strings.
- [x] Full gate passes.
- [x] `v1.7.1` released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.7.1>

## Done definition

- [x] All tasks done or explicitly deferred.
- [x] Runtime snapshots validate.
- [x] Drift detects all documented classes and staleness.
- [x] `d4 assure --snapshot` includes the drift section.
- [x] Portfolio rolls up systems with attention levels.
- [x] Payment and data-platform pilots are recorded.
- [x] Existing v1.6 behavior is preserved.
- [x] `./scripts/check.sh` passes.
- [x] `v1.7.0` tagged and released.
