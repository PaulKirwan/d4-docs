# Evidence Log: PLAN-D4-008 (v1.7)

**Related:** [Specification](../specification.md) · [Docs index](../README.md) · [Plan](plan-v1.7.md) · [Tasks](tasks-v1.7.md) · [Progress log](progress-v1.md)

**Subject:** PLAN-D4-008 / Continuous Assurance
**Maintained by:** Architecture
**Purpose:** Proof that runtime snapshot validation, drift detection, the
assurance drift section, and portfolio rollup work on the data-platform model.

---

### EVD-01 — Runtime snapshot validates against architecture and contracts

- **Date:** 2026-12-15
- **Author:** Architecture
- **Traceability:** PLAN-D4-008 T-1.2, T-1.3, T-5.3
- **Type:** validation
- **Command / Procedure:**

  ```bash
  python3 tools/d4.py runtime validate \
    --runtime /tmp/opencode/dp-v1.7/runtime.yaml \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.yaml \
    --now 2026-12-15T23:00:00Z --json
  ```

- **Observed Result:** Exit `0`; `status: ok`; 87 observed components, 109
  dependencies, 1 contract; 0 errors and 0 warnings. All observed component IDs
  are declared in the data-platform architecture and the observed contract ID is
  in the index.
- **Proof Artifact:** `/tmp/opencode/dp-v1.7/runtime.yaml`,
  `/tmp/opencode/dp-v1.7/runtime-validate.json`; data-platform model at
  `3ce4a7f`.
- **Notes:** The snapshot was produced by a fixture collector from the declared
  model and compose inventory; no live cluster was queried. D4 ingested and
  validated the file only.

---

### EVD-02 — Drift detects clean and drifted snapshots

- **Date:** 2026-12-15
- **Author:** Architecture
- **Traceability:** PLAN-D4-008 T-2.1–T-2.4, T-5.3
- **Type:** validation
- **Command / Procedure:**

  ```bash
  # Clean snapshot
  python3 tools/d4.py drift \
    --runtime /tmp/opencode/dp-v1.7/runtime.yaml \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.yaml \
    --now 2026-12-15T23:00:00Z --json

  # Drift snapshot
  python3 tools/d4.py drift \
    --runtime /tmp/opencode/dp-v1.7/runtime-drift.yaml \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.yaml \
    --now 2026-12-15T23:00:00Z --json

  # Undeclared-component snapshot
  python3 tools/d4.py drift \
    --runtime /tmp/opencode/dp-v1.7/runtime-undeclared.yaml \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.yaml \
    --now 2026-12-15T23:00:00Z --json
  ```

- **Observed Result:**
  - Clean snapshot: exit `0`, `status: ok`, 0 findings. Declared 87 active
    components / 111 active non-person relationships / 1 contract match the
    observed counts (109 unique dependency pairs satisfy 111 relationship
    entries because two declared relationship IDs share a source-target pair).
  - Drift snapshot: exit `1`, `status: drift`, 5 errors:
    - `D4-G105` `SYS-DATA-PLATFORM.CNT-PORTAL.CMP-GALLERY` missing from runtime;
    - `D4-G107` planned `SYS-DATA-PLATFORM.CNT-PORTAL.CMP-CONTROL` observed
      `running`;
    - `D4-G108` `SYS-DATA-PLATFORM.CNT-METABASE.CMP-APP` observed
      `Metabase 1.0` vs declared `tech_stack` `["Metabase", "Java"]`;
    - `D4-G109` `REL-PORTAL-GALLERY-01` dependency not observed;
    - `D4-G111` `CONTRACT-DP-TELEMETRY-ODCS` observed `0.9.0` vs declared
      `1.0.0`.
  - Undeclared snapshot: exit `1`; adds `D4-G106` for
    `SYS-DATA-PLATFORM.CNT-PORTAL.CMP-UNLISTED`.
- **Proof Artifact:** `/tmp/opencode/dp-v1.7/runtime-drift.yaml`,
  `runtime-undeclared.yaml`, `drift-clean.json`, `drift-drift.json`,
  `drift-undeclared.json`.
- **Notes:** Person relationships (`PER-*`) are excluded from runtime dependency
  comparison; 111 declared relationship entries map to 109 unique observed pairs.

---

### EVD-03 — Assurance includes the drift section

- **Date:** 2026-12-15
- **Author:** Architecture
- **Traceability:** PLAN-D4-008 T-3.1–T-3.3, T-5.3
- **Type:** validation
- **Command / Procedure:**

  ```bash
  # Core assurance with clean snapshot
  python3 tools/d4.py assure \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.yaml \
    --ewp /tmp/opencode/data-platform-v13/docs/planning/telemetry.ewp.yaml \
    --evidence /tmp/opencode/data-platform-v13/docs/planning/telemetry.evidence.yaml \
    --agents /tmp/opencode/data-platform-v13/d4.agents.yaml \
    --execution /tmp/opencode/data-platform-v13/docs/planning/telemetry.execution.yaml \
    --snapshot /tmp/opencode/dp-v1.7/runtime.yaml \
    --snapshot-now 2026-12-15T23:00:00Z --today 2026-12-15 --json

  # Full assurance with clean snapshot
  python3 tools/d4.py assure \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --src /tmp/opencode/data-platform-v13/src \
    --src /tmp/opencode/data-platform-v13/apps \
    --tests /tmp/opencode/data-platform-v13/tests \
    --iac /tmp/opencode/data-platform-v13/iac \
    --iac /tmp/opencode/data-platform-v13/compose \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.yaml \
    --ewp /tmp/opencode/data-platform-v13/docs/planning/telemetry.ewp.yaml \
    --evidence /tmp/opencode/data-platform-v13/docs/planning/telemetry.evidence.yaml \
    --agents /tmp/opencode/data-platform-v13/d4.agents.yaml \
    --execution /tmp/opencode/data-platform-v13/docs/planning/telemetry.execution.yaml \
    --snapshot /tmp/opencode/dp-v1.7/runtime.yaml \
    --snapshot-now 2026-12-15T23:00:00Z --today 2026-12-15 --json

  # Assurance with drift snapshot
  python3 tools/d4.py assure \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.yaml \
    --ewp /tmp/opencode/data-platform-v13/docs/planning/telemetry.ewp.yaml \
    --evidence /tmp/opencode/data-platform-v13/docs/planning/telemetry.evidence.yaml \
    --agents /tmp/opencode/data-platform-v13/d4.agents.yaml \
    --execution /tmp/opencode/data-platform-v13/docs/planning/telemetry.execution.yaml \
    --snapshot /tmp/opencode/dp-v1.7/runtime-drift.yaml \
    --snapshot-now 2026-12-15T23:00:00Z --today 2026-12-15 --json
  ```

- **Observed Result:** Core assurance exits `0`: `status: pass`, 5 sections
  (`contracts`, `drift`, `evidence`, `ewp`, `execution`), 0 errors and 0
  warnings; the drift section is `ok`. Full assurance exits `0`: `status: pass`,
  6 sections, 0 errors and 35 warnings (the existing v1.5 IaC-linkage warnings
  in `scan`); drift is `ok`. Drifted assurance exits `1`: `status: findings`,
  5 errors (the five drift findings above) in the `drift` section. The report
  keeps `assurance_version: "1.0"`.
- **Proof Artifact:** `/tmp/opencode/dp-v1.7/assurance-core.json`,
  `assurance-clean.json`, `assurance-drift.json`.
- **Notes:** The drift section is additive; existing sections are unchanged.

---

### EVD-04 — Portfolio rollup reports attention

- **Date:** 2026-12-15
- **Author:** Architecture
- **Traceability:** PLAN-D4-008 T-4.1–T-4.4, T-5.3
- **Type:** validation
- **Command / Procedure:**

  ```bash
  # Core assurance report + clean snapshot -> ok
  python3 tools/d4.py portfolio \
    --registry /tmp/opencode/dp-v1.7/d4.registry.yaml \
    --assurance /tmp/opencode/dp-v1.7/assurance-core.json \
    --runtime /tmp/opencode/dp-v1.7/runtime.yaml \
    --now 2026-12-15T23:00:00Z --json

  # Full assurance report + clean snapshot -> warning (35 scan warnings)
  python3 tools/d4.py portfolio \
    --registry /tmp/opencode/dp-v1.7/d4.registry.yaml \
    --assurance /tmp/opencode/dp-v1.7/assurance-clean.json \
    --runtime /tmp/opencode/dp-v1.7/runtime.yaml \
    --now 2026-12-15T23:00:00Z --json

  # Drift assurance report + drift snapshot -> critical
  python3 tools/d4.py portfolio \
    --registry /tmp/opencode/dp-v1.7/d4.registry.yaml \
    --assurance /tmp/opencode/dp-v1.7/assurance-drift.json \
    --runtime /tmp/opencode/dp-v1.7/runtime-drift.yaml \
    --now 2026-12-15T23:00:00Z --json
  ```

- **Observed Result:** Core portfolio exits `0`: `status: ok`, `SYS-DATA-PLATFORM`
  attention `ok` (assurance `pass`, drift `ok`); summary `systems: 1`, `ok: 1`.
  Full portfolio exits `1`: attention `warning` because the assurance report has
  35 scan warnings, drift `ok`. Drift portfolio exits `1`: `status: attention`,
  attention `critical`, assurance `findings`, drift `findings` (4 drift findings
  without contract comparison plus 5 assurance errors including `D4-G111`);
  summary `critical: 1`, `with_drift: 1`.
- **Proof Artifact:** `/tmp/opencode/dp-v1.7/portfolio-core.json`,
  `portfolio-clean.json`, `portfolio-drift.json`.
- **Notes:** The registry maps `SYS-DATA-PLATFORM` to the data-platform sidecar;
  mapping reported no unknown systems.

---

### EVD-05 — Full gate

- **Date:** 2026-12-15
- **Author:** Architecture
- **Traceability:** PLAN-D4-008 T-5.4
- **Type:** test / lint
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/ -q
  ./scripts/check.sh
  python3 scripts/check-doc-links.py
  ```

- **Observed Result:** `352 passed`; `All D4 checks passed.`; `checked 120
  files; broken links: 0`.
- **Proof Artifact:** local gate log; tag CI after the release commit.
- **Notes:** Gate includes payment runtime validation, drift, portfolio fixture,
  and assurance with snapshot.

---

## v1.7.1 adoption response (044)

- **Date:** 2026-12-15
- **Source:** `agent-comms/from-data-platform/044-d4-v1.7-adoption.md`
  (data-platform @ v1.7.0).
- **Observed result:** data-platform adopted v1.5.1/v1.6.0/v1.7.0; runtime
  snapshot 88 components, 135 dependencies, 4 contracts; `runtime validate` 0
  errors/0 warnings; `d4 drift` exit 0 clean; `d4 registry verify` clean;
  `d4 assure --agents --execution --snapshot` pass across 6 sections with 0
  errors and 38 warnings; `d4 portfolio` attention `warning` (38 existing scan
  warnings), drift `ok`. Execution governance pilot passed; pre-flight boundary
  intersection is practical and approvals fit deploy/delete.
- **Issues fixed in v1.7.1:**
  - `d4_execute._match_path` stripped leading dots via `lstrip("./")`, turning
    `.github/workflows/d4.yml` into `github/workflows/d4.yml`; it now strips
    only leading `./` segments. Covered by unit and end-to-end tests.
  - `d4_linter.py` auto-registry deduplication compared a relative `--arch` path
    against the registry's absolute sidecar path, loading the same sidecar twice
    and emitting duplicate `D4-L001` errors; paths are now compared after
    absolute normalization and covered by a relative-path regression test.
- **Feedback notes:** technology matching remains trimmed, case-insensitive
  exact match; `technology` stays optional and `source.notes` can explain
  omitted/mapped collector fields. `PER-*` exclusion is confirmed correct
  (137 active non-person relationship entries collapse to 135 unique observed
  pairs).
- **Proof Artifact:** data-platform `scripts/collect-runtime.py`, its CI
  `build/d4/` reports, and the feedback message above.

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| Runtime snapshot validates against architecture/contracts | EVD-01 | [x] |
| Drift detects missing/undeclared/status/technology/dependency/contract drift and staleness | EVD-02 | [x] |
| Assurance includes additive drift section | EVD-03 | [x] |
| Portfolio rolls up systems with attention levels | EVD-04 | [x] |
| Full gate and determinism | EVD-05 | [x] |

## Deferred

- Live runtime collection, cloud/Kubernetes API queries, metrics/log storage.
- Long-running collectors, daemons, hosted dashboards, and remediation.
- Runtime security scanning, SBOM, vulnerability, and cost analysis.
