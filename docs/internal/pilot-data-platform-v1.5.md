# Evidence Log: PLAN-D4-006 (v1.5)

**Related:** [Specification](../specification.md) · [Docs index](../README.md) · [Plan](plan-v1.5.md) · [Tasks](tasks-v1.5.md) · [Progress log](progress-v1.md)

**Subject:** PLAN-D4-006 / Verified Implementation
**Maintained by:** Architecture
**Purpose:** Objective proof that the annotation scan, IaC linkage, contract
content/compatibility, and unified assurance report work on the data-platform
model.

---

### EVD-01 — Data-platform annotation scan

- **Date:** 2026-12-14
- **Author:** Architecture
- **Traceability:** PLAN-D4-006 T-6.3
- **Type:** benchmark / validation
- **Command / Procedure:**

  ```bash
  python3 tools/d4.py evidence scan \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --src /tmp/opencode/data-platform-v13/src \
    --src /tmp/opencode/data-platform-v13/apps \
    --tests /tmp/opencode/data-platform-v13/tests \
    --iac /tmp/opencode/data-platform-v13/iac \
    --iac /tmp/opencode/data-platform-v13/compose --json
  ```

- **Observed Result:**
  - Declared: 89 nodes (87 active), 169 relationships (129 active).
  - Annotated: 87 nodes, 129 relationships, 104 relationships covered by
    `Test_REL_*` names.
  - Missing: 0 nodes, 0 relationships.
  - Ghost: 0 nodes, 0 relationships.
  - IaC: 52 linked, 35 unlinked active elements (warnings).
  - `code_refs`: 0 checked (the data-platform sidecar does not use `code_refs`).
  - Status: `ok`, 35 warnings.
- **Proof Artifact:** `/tmp/opencode/dp-scan.json`; the model is at `3ce4a7f`.
- **Notes:** The annotation trail covers every active element. The 35 IaC gaps
  are real coverage signals, not missing source annotations.

---

### EVD-02 — Data-platform assurance report

- **Date:** 2026-12-14
- **Author:** Architecture
- **Traceability:** PLAN-D4-006 T-6.3
- **Type:** validation
- **Command / Procedure:**

  ```bash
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
    --json
  ```

- **Observed Result:** `status: pass`; 4 sections
  (`scan`, `contracts`, `ewp`, `evidence`); 0 errors, 35 warnings (the same IaC
  linkage gaps). The report carries the sidecar SHA-256 and tool/version.
- **Proof Artifact:** `/tmp/opencode/dp-assure.json`.
- **Notes:** No EWP/evidence/contract errors. The report is a single CI artifact.

---

### EVD-03 — Contract content and compatibility

- **Date:** 2026-12-14
- **Author:** Architecture
- **Traceability:** PLAN-D4-006 T-3.2/T-3.3
- **Type:** validation
- **Command / Procedure:**

  ```bash
  python3 tools/d4.py contracts validate \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.real.yaml \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --check-content --json

  python3 tools/d4.py contracts compat \
    --before /tmp/opencode/data-platform-v13/apps/ingest/trip_event.schema.json \
    --after /tmp/opencode/trip_event.after.json \
    --kind json-schema --json
  ```

- **Observed Result:** Four contracts: one JSON Schema parsed; three `other`
  data-product/semantic contracts produced reference-only warnings; 0 errors.
  The trip-event schema self-comparison is compatible. Changing `vendor_id`
  from `integer` to `string` is a breaking `D4-G072` finding.
- **Proof Artifact:** the commands above.
- **Notes:** Full semantic compatibility and external `$ref` resolution remain
  out of scope.

---

### EVD-04 — Full gate

- **Date:** 2026-12-14
- **Author:** Architecture
- **Traceability:** PLAN-D4-006 T-6.4
- **Type:** test / lint
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/ -q
  ./scripts/check.sh
  python3 scripts/check-doc-links.py
  ```

- **Observed Result:** `297 passed`; `All D4 checks passed.`; `checked 107 files;
  broken links: 0`.
- **Proof Artifact:** local gate log; tag CI after the release commit.

---

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| Declared-vs-annotated coverage is deterministic | EVD-01 | [x] |
| Missing/ghost annotations are detected | EVD-01, tests | [x] |
| IaC linkage is reported | EVD-01 | [x] |
| Contract content/compatibility works | EVD-03 | [x] |
| One assurance report with provenance | EVD-02 | [x] |
| Full gate and determinism | EVD-04 | [x] |

## Follow-up

- The 35 IaC-unlinked elements are warnings; the data-platform can add
  Terraform/Kubernetes/Compose tags incrementally.
- Edge-aware label placement is v1.5.1, not a v1.5 blocker.
- Runtime evidence and continuous assurance remain v1.7+.
