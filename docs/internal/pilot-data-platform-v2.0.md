# Evidence Log: PLAN-D4-009 (v2.0)

**Related:** [Specification](../specification.md) · [Docs index](../README.md) · [Plan](plan-v2.0.md) · [Tasks](tasks-v2.0.md) · [Progress log](progress-v1.md) · [Policy guide](../policy.md) · [Conformance guide](../conformance.md)

**Subject:** PLAN-D4-009 / Operational Conformance and Risk-Based Governance
**Maintained by:** Architecture
**Purpose:** Proof that `d4.policy.yaml`, conformance evaluation, and portfolio
risk integration work on the data-platform model without modifying that
repository.

---

### EVD-01 — Governance policy validates and lists assignments

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-009 T-1.1–T-1.4, T-4.3
- **Type:** validation
- **Command / Procedure:**

  ```bash
  python3 tools/d4.py policy validate \
    --policy /tmp/opencode/dp-v2.0/d4.policy.yaml --json

  python3 tools/d4.py policy list \
    --policy /tmp/opencode/dp-v2.0/d4.policy.yaml --json
  ```

- **Observed Result:** `policy validate` exit `0`, `status: ok`,
  `policy_version: 1.0`, `default_tier: low`, four tiers (`low`, `medium`,
  `high`, `critical`), 1 system assignment. `policy list` reports
  `SYS-DATA-PLATFORM` as `tier: high`, owner `data-platform-team`. The policy
  requires `scan`, `contracts`, `ewp`, `evidence`, `execution`, and `drift` for
  high/critical tiers; high allows `max_warnings: 5`, critical `0`; freshness
  thresholds are 24h and 4h respectively.
- **Proof Artifact:** `/tmp/opencode/dp-v2.0/d4.policy.yaml`,
  `d4.policy.relaxed.yaml`, `policy-validate.json`, `policy-list.json`.
- **Notes:** No data-platform files were modified; policy and outputs were
  written under `/tmp/opencode/dp-v2.0`.

---

### EVD-02 — Conformance evaluates data-platform assurance reports

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-009 T-2.1–T-2.3, T-4.3
- **Type:** validation
- **Command / Procedure:**

  ```bash
  # Strict high-tier policy against the v1.7 assurance report
  python3 tools/d4.py conformance \
    --policy /tmp/opencode/dp-v2.0/d4.policy.yaml \
    --assurance /home/paul/repos/data-platform/build/d4/assure.json \
    --now 2026-12-15T23:00:00Z --json

  # Relaxed warning budget (40) against the same report
  python3 tools/d4.py conformance \
    --policy /tmp/opencode/dp-v2.0/d4.policy.relaxed.yaml \
    --assurance /home/paul/repos/data-platform/build/d4/assure.json \
    --now 2026-12-15T23:00:00Z --json

  # Relaxed policy with a later clock for freshness
  python3 tools/d4.py conformance \
    --policy /tmp/opencode/dp-v2.0/d4.policy.relaxed.yaml \
    --assurance /home/paul/repos/data-platform/build/d4/assure.json \
    --now 2026-12-18T12:00:00Z --json

  # Subset assurance report without scan/execution sections
  python3 tools/d4.py assure \
    --arch /home/paul/repos/data-platform/system.arch.yaml \
    --contracts /home/paul/repos/data-platform/d4.contracts.yaml \
    --ewp /home/paul/repos/data-platform/docs/planning/d4-v17.ewp.yaml \
    --evidence /home/paul/repos/data-platform/docs/planning/d4-v17.evidence.yaml \
    --snapshot /home/paul/repos/data-platform/build/d4/runtime.yaml \
    --snapshot-now 2026-12-15T23:00:00Z --today 2026-12-15 \
    --generated-at 2026-12-15T23:00:00Z \
    --json --out /tmp/opencode/dp-v2.0/assurance-subset.json

  python3 tools/d4.py conformance \
    --policy /tmp/opencode/dp-v2.0/d4.policy.relaxed.yaml \
    --assurance /tmp/opencode/dp-v2.0/assurance-subset.json \
    --now 2026-12-15T23:00:00Z --json
  ```

- **Observed Result:**
  - Baseline `build/d4/assure.json`: `status: pass`, 6 sections (`contracts`,
    `drift`, `evidence`, `ewp`, `execution`, `scan`), 0 errors, 35 warnings
    (scan 32 + contracts 3); drift `collected_at` `2026-12-15T19:11:22Z`.
  - Strict policy: exit `1`, `status: non-conformant`, system inferred as
    `SYS-DATA-PLATFORM`, tier `high` (`explicit`), findings `[D4-G123]`
    (`35 assurance warning(s) exceed max_warnings 5 for tier high`).
  - Relaxed policy (40 warnings): exit `0`, `status: conformant`, findings `[]`.
  - Later clock: exit `1`, `status: non-conformant`, finding `[D4-G124]`
    (`snapshot is 64.8h old; tier high requires <= 24.0h`).
  - Subset report: 4 sections (`contracts`, `drift`, `evidence`, `ewp`),
    2 errors (drift `D4-G109` due the current uncommitted model changes versus
    the older snapshot), 3 warnings; conformance exit `1` with `D4-G121`
    for missing `execution` and `scan` and `D4-G122` for 2 errors exceeding
    `max_errors: 0`.
- **Proof Artifact:** `/tmp/opencode/dp-v2.0/conformance-strict.json`,
  `conformance-conformant.json`, `conformance-stale.json`,
  `conformance-subset.json`, `assurance-subset.json`.
- **Notes:** The system resolved from report provenance without `--system`.
  The assurance report is consumed as evidence; no validators were re-run by
  `d4 conformance`.

---

### EVD-03 — Portfolio risk integration

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-009 T-3.1–T-3.2, T-4.3
- **Type:** validation
- **Command / Procedure:**

  ```bash
  # Strict policy: non-conformant warning budget -> critical attention
  python3 tools/d4.py portfolio \
    --registry /home/paul/repos/data-platform/d4.registry.yaml \
    --assurance /home/paul/repos/data-platform/build/d4/assure.json \
    --policy /tmp/opencode/dp-v2.0/d4.policy.yaml \
    --now 2026-12-15T23:00:00Z --json

  # Relaxed policy: conformant, base warning remains
  python3 tools/d4.py portfolio \
    --registry /home/paul/repos/data-platform/d4.registry.yaml \
    --assurance /home/paul/repos/data-platform/build/d4/assure.json \
    --policy /tmp/opencode/dp-v2.0/d4.policy.relaxed.yaml \
    --now 2026-12-15T23:00:00Z --json
  ```

- **Observed Result:**
  - Strict policy: exit `1`, `status: attention`; summary `systems: 1`,
    `critical: 1`, `non_conformant: 1`, `conformant: 0`, `warning: 0`; system
    `SYS-DATA-PLATFORM` attention `critical`, `risk: {tier: high, source:
    explicit}`, conformance `non-conformant` with `D4-G123`.
  - Relaxed policy: exit `1`, `status: attention`; summary `warning: 1`,
    `conformant: 1`, `non_conformant: 0`, `critical: 0`; system attention
    `warning` from the 35 existing assurance warnings, risk `high` explicit,
    conformance `conformant` with no findings.
- **Proof Artifact:** `/tmp/opencode/dp-v2.0/portfolio-strict.json`,
  `portfolio-conformant.json`.
- **Notes:** Portfolio needed no runtime snapshot for these runs; with
  `--policy` it evaluated the existing assurance report only. Without
  `--policy` the v1.7 portfolio output remains unchanged.

---

### EVD-04 — Full gate and release

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-009 T-4.4
- **Type:** test / lint
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/ -q
  ./scripts/check.sh
  python3 scripts/check-doc-links.py
  ```

- **Observed Result:** `386 passed`; `All D4 checks passed.`; `checked 126
  files; broken links: 0`.
- **Proof Artifact:** local gate log; main CI
  <https://github.com/PaulKirwan/d4-docs/actions/runs/50355467565> and tag CI
  <https://github.com/PaulKirwan/d4-docs/actions/runs/50355471896> green;
  release <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.0.0>.
- **Notes:** Gate includes payment policy validation, conformance evaluation of
  a generated payment assurance report, and portfolio with a policy fixture.

---

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| Policy validates/assigns risk tiers | EVD-01 | [x] |
| Conformance evaluates sections, budgets, and freshness | EVD-02 | [x] |
| Portfolio adds risk/conformance and marks non-conformant critical | EVD-03 | [x] |
| Full gate, docs, and compatibility | EVD-04 | [x] |

## Deferred

- Component-level risk classification; risk tiers are system-level in v2.0.
- Policy approval workflow/UI, hosted policy authoring, and workflow engine.
- Automatic exception approval, remediation, dashboards, and live collection.
