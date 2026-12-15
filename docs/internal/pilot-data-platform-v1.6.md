# Evidence Log: PLAN-D4-007 (v1.6)

**Related:** [Specification](../specification.md) · [Docs index](../README.md) · [Plan](plan-v1.6.md) · [Tasks](tasks-v1.6.md) · [Progress log](progress-v1.md)

**Subject:** PLAN-D4-007 / Governed Agent Execution
**Maintained by:** Architecture
**Purpose:** Proof that agent profiles, execution requests, pre-flight boundary
checks, approvals, and EWP transitions work on the data-platform model.

---

### EVD-01 — Agent profile and execution request validate

- **Date:** 2026-12-15
- **Author:** Architecture
- **Traceability:** PLAN-D4-007 T-6.3
- **Type:** validation
- **Command / Procedure:**

  ```bash
  python3 tools/d4.py agents validate \
    --agents /tmp/opencode/data-platform-v13/d4.agents.yaml --json

  python3 tools/d4.py execute validate \
    --execution /tmp/opencode/data-platform-v13/docs/planning/telemetry.execution.yaml \
    --agents /tmp/opencode/data-platform-v13/d4.agents.yaml \
    --ewp /tmp/opencode/data-platform-v13/docs/planning/telemetry.ewp.yaml --json

  python3 tools/d4.py execute check \
    --execution /tmp/opencode/data-platform-v13/docs/planning/telemetry.execution.yaml \
    --agents /tmp/opencode/data-platform-v13/d4.agents.yaml \
    --ewp /tmp/opencode/data-platform-v13/docs/planning/telemetry.ewp.yaml \
    --today 2026-12-15 --json
  ```

- **Observed Result:** Agent profile `AGENT-DP-BUILDER` validates with 0 errors
  and 0 warnings. The execution request `RUN-DP-TELEMETRY-01` validates and
  passes the pre-flight check: write `apps/telemetry/collector.py` and
  `run-tests` are allowed by both the agent profile and the
  `EWP-DP-TELEMETRY-01` EWP.
- **Proof Artifact:** the pilot files above; the data-platform model is at
  `3ce4a7f`.
- **Notes:** The agent profile's deny list includes `**/secrets/**` and
  `compose/.env`; the execution request has no high-impact actions.

---

### EVD-02 — Assurance includes the execution section

- **Date:** 2026-12-15
- **Author:** Architecture
- **Traceability:** PLAN-D4-007 T-5.1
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
    --agents /tmp/opencode/data-platform-v13/d4.agents.yaml \
    --execution /tmp/opencode/data-platform-v13/docs/planning/telemetry.execution.yaml \
    --json
  ```

- **Observed Result:** `status: pass`; 5 sections
  (`scan`, `contracts`, `ewp`, `evidence`, `execution`); 0 errors and 35
  warnings (the v1.5 IaC-linkage gaps). The execution section is `ok`.
- **Proof Artifact:** `/tmp/opencode/dp-assure-v16.json`.
- **Notes:** The report keeps `assurance_version: "1.0"`; the execution section
  is additive.

---

### EVD-03 — Deploy without approval fails

- **Date:** 2026-12-15
- **Author:** Architecture
- **Traceability:** PLAN-D4-007 T-3.2
- **Type:** validation
- **Command / Procedure:**

  ```bash
  python3 tools/d4.py execute check \
    --execution /tmp/opencode/data-platform-v13/docs/planning/deploy.execution.yaml \
    --agents /tmp/opencode/data-platform-v13/d4.agents.releaser.yaml \
    --ewp /tmp/opencode/data-platform-v13/docs/planning/telemetry.ewp.yaml \
    --today 2026-12-15 --json
  ```

- **Observed Result:** Exit `1`; findings:
  - `D4-G097`: `deploy` is denied by the EWP;
  - `D4-G098`: `deploy` requires an approved, unexpired approval.

  The agent profile allows `deploy`, but the EWP does not, and no approval is
  present. The pre-flight check reports both causes.
- **Proof Artifact:** the deploy execution/agent files.
- **Notes:** The check did not execute the deploy. A separate request that
  allowed deploy in the EWP but lacked approval would report `D4-G098` alone.

---

### EVD-04 — EWP lifecycle transitions are audited

- **Date:** 2026-12-15
- **Author:** Architecture
- **Traceability:** PLAN-D4-007 T-4.3
- **Type:** validation
- **Command / Procedure:**

  ```bash
  python3 tools/d4.py ewp transition \
    --ewp /tmp/opencode/data-platform-v13/docs/planning/telemetry-transition.ewp.yaml \
    --id EWP-DP-TELEMETRY-01 --to in-progress \
    --actor AGENT-DP-BUILDER --at 2026-12-15T10:00:00Z
  python3 tools/d4.py ewp transition \
    --ewp /tmp/opencode/data-platform-v13/docs/planning/telemetry-transition.ewp.yaml \
    --id EWP-DP-TELEMETRY-01 --to completed \
    --actor AGENT-DP-BUILDER \
    --evidence /tmp/opencode/data-platform-v13/docs/planning/telemetry.evidence.yaml \
    --at 2026-12-15T11:00:00Z
  python3 tools/d4.py ewp validate \
    --ewp /tmp/opencode/data-platform-v13/docs/planning/telemetry-transition.ewp.yaml \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.yaml \
    --evidence /tmp/opencode/data-platform-v13/docs/planning/telemetry.evidence.yaml --json
  ```

- **Observed Result:** `approved` → `in-progress` → `completed` succeeds. The
  completed transition requires the passing evidence record. Validation reports
  0 findings. The EWP carries two transition records with actor and timestamp.
- **Proof Artifact:** `telemetry-transition.ewp.yaml`.
- **Notes:** The transition command rewrites YAML and does not preserve
  comments; the audit records are in the `transitions` list.

---

### EVD-05 — Full gate

- **Date:** 2026-12-15
- **Author:** Architecture
- **Traceability:** PLAN-D4-007 T-6.4
- **Type:** test / lint
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/ -q
  ./scripts/check.sh
  python3 scripts/check-doc-links.py
  ```

- **Observed Result:** `317 passed`; `All D4 checks passed.`; `checked 113
  files; broken links: 0`.
- **Proof Artifact:** local gate log; tag CI after the release commit.

---

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| Agent profiles validate | EVD-01 | [x] |
| Execution requests validate | EVD-01 | [x] |
| Pre-flight permission intersection works | EVD-01, EVD-03 | [x] |
| High-impact actions require approvals | EVD-03 | [x] |
| EWP transitions are audited | EVD-04 | [x] |
| Assurance includes execution | EVD-02 | [x] |
| Full gate and determinism | EVD-05 | [x] |

## Deferred

- Actual command/agent execution, sandboxing, secret injection, and network
  policy.
- Model/prompt management and agent framework integrations.
- Hosted approvals and an identity provider.
- The 35 IaC-linkage warnings from v1.5 remain a data-platform follow-up.
