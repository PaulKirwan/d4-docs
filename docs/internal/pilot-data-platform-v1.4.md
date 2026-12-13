# Evidence Log: PLAN-D4-005 (v1.4)

**Related:** [Specification](../specification.md) · [Docs index](../README.md) · [Template index](../../templates/documents/README.md) · [Plan](plan-v1.4.md) · [Tasks](tasks-v1.4.md) · [Progress log](progress-v1.md)

**Subject:** PLAN-D4-005 / Governed Intent
**Maintained by:** Architecture
**Purpose:** Objective proof that the v1.4 EWP, contract, evidence, diff, and registry checks work on a real data-platform shape.

---

### EVD-01 — Data-platform EWP, contract, and evidence validate

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** PLAN-D4-005 T-6.4
- **Type:** manual-verification / validation
- **Command / Procedure:**

  ```bash
  git -C /home/paul/repos/data-platform worktree add \
    /tmp/opencode/data-platform-v13 3ce4a7f
  # Pilot artifacts:
  #   d4.contracts.yaml
  #   docs/planning/contracts/telemetry.odcs.yaml
  #   docs/planning/telemetry.ewp.yaml
  #   docs/planning/telemetry.evidence.yaml
  #   docs/planning/artifacts/telemetry-check.txt

  python3 tools/d4.py contracts validate \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.yaml \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml --json

  python3 tools/d4.py ewp validate \
    --ewp /tmp/opencode/data-platform-v13/docs/planning/telemetry.ewp.yaml \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.yaml --json

  python3 tools/d4.py evidence validate \
    --evidence /tmp/opencode/data-platform-v13/docs/planning/telemetry.evidence.yaml \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --ewp /tmp/opencode/data-platform-v13/docs/planning/telemetry.ewp.yaml \
    --contracts /tmp/opencode/data-platform-v13/d4.contracts.yaml --json
  ```

- **Observed Result:** All three commands returned `status: ok` with zero
  errors and zero warnings.
  - Contract index: 1 contract.
  - EWP: `EWP-DP-TELEMETRY-01`, `approved`, 7 architecture references, 1
    contract, 2 acceptance criteria, 2 evidence requirements.
  - Evidence: 1 record, local artifact hash verified.
- **Proof Artifact:** the commands and results above; the pilot artifacts are
  reproducible from the isolated worktree at `3ce4a7f`.
- **Notes:** The pilot EWP is an illustrative bounded telemetry change. It does
  not modify the data-platform model. The data-platform agent should confirm
  the artifact shape before adopting it.

---

### EVD-02 — Semantic diff is deterministic and CI-usable

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** PLAN-D4-005 T-5.1/T-5.2
- **Type:** test
- **Command / Procedure:**

  ```bash
  cp examples/payment/system.arch.yaml /tmp/opencode/payment-before.yaml
  sed 's/status: "planned"/status: "active"/' \
    examples/payment/system.arch.yaml > /tmp/opencode/payment-after.yaml
  python3 tools/d4.py diff \
    --before /tmp/opencode/payment-before.yaml \
    --after /tmp/opencode/payment-after.yaml
  ```

- **Observed Result:** Exit code `1`; one changed component
  (`SYS-PAY.CNT-API.CMP-WEBHOOK`, `status: planned -> active`). The unchanged
  comparison exits `0`.
- **Proof Artifact:** [`tests/test_diff.py`](../../tests/test_diff.py)
- **Notes:** JSON output is sorted and byte-stable across runs.

---

### EVD-03 — Registry verification catches identity and cross-system errors

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** PLAN-D4-005 T-5.3/T-5.4
- **Type:** test
- **Command / Procedure:**

  ```bash
  python3 tools/d4.py registry verify \
    --registry tests/fixtures/system-map/d4.registry.yaml --json
  ```

- **Observed Result:** The valid fixture returns `status: ok` with two systems
  and the expected `registry_sha256`. Negative fixtures for a mismatched system
  ID, an unregistered cross-system target, and an undeclared target element
  return `D4-G040`/`D4-G042`.
- **Proof Artifact:** [`tests/test_registry_verify.py`](../../tests/test_registry_verify.py)
- **Notes:** The registry SHA-256 matches the system-map header.

---

### EVD-04 — Full gate and umbrella CLI

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** PLAN-D4-005 T-1.2/T-6.5
- **Type:** test / lint
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/ -q
  ./scripts/check.sh
  python3 scripts/check-doc-links.py
  python3 tools/d4.py --help
  ```

- **Observed Result:** `265 passed`; `All D4 checks passed.`; `checked 98 files;
  broken links: 0`. The umbrella CLI lists every command.
- **Proof Artifact:** local gate log; CI run after the release commit.
- **Notes:** The gate validates the payment EWP, contract index, evidence
  record, semantic diff, and registry fixture.

---

## Acceptance Criteria Coverage

| Criterion (from plan) | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| An approved EWP validates against the architecture and contracts | EVD-01 | [x] |
| Architecture changes are compared semantically and deterministically | EVD-02 | [x] |
| Registry integrity is independently verifiable | EVD-03 | [x] |
| Every material validation result can carry reproducible provenance | EVD-01 | [x] |
| Existing v1.3 behavior is preserved | EVD-04 | [x] |
| Data-platform pilot evidence recorded | EVD-01 | [x] |
| `v1.4.0` tagged and released | — | [ ] |

## Deferred Findings

- Contract contents are not parsed or checked for compatibility in v1.4.
- Evidence is manually authored; annotation-aware scanning is v1.5.
- EWP permissions are declarative; enforcement is v1.6.
- The pilot EWP is illustrative; a real data-platform change should be
  authored by the data-platform agent.

## CI Gate Evidence (spec §5.8)

| Gate | Run URL / Ref | Date | Result |
| :--- | :--- | :--- | :--- |
| Schema validation | `./scripts/check.sh` | 2026-12-13 | pass |
| Compiler determinism (byte-compare) | `./scripts/check.sh` | 2026-12-13 | pass |
| Golden-artifact comparison | `python3 -m pytest tests/` | 2026-12-13 | pass |
| Linter — orphan / ghost / diagram / drift | `./scripts/check.sh` | 2026-12-13 | pass |
| Governed intent examples | `./scripts/check.sh` | 2026-12-13 | pass |
| Boundary audit | `./scripts/check.sh` | 2026-12-13 | pass |

---

### EVD-05 — Data-platform v1.4 adoption follow-up

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** data-platform feedback 036; PLAN-D4-005 T-6.3
- **Type:** adoption feedback / patch
- **Command / Procedure:** The data-platform agent adopted v1.4.0 for the
  Apicurio trip-event registry change:
  - `d4.contracts.yaml` with four real contracts (JSON Schema, three `other`
    data-product/semantic contracts);
  - `EWP-DP-REGISTRY-01` as `completed`, with two registry relationships;
  - `EVD-DP-REGISTRY-01` with `sidecar_sha256` and two local artifact hashes.

  All three validators and `d4 diff` returned zero errors.

- **Observed Result:** Adoption is green. The feedback identified three
  field-level frictions:
  1. evidence artifact paths resolve relative to the evidence file, which was
     not explicit enough;
  2. `tool_version` for a shell verifier needs a documented example;
  3. EWP `permissions` need to be visibly declarative;
  4. data-product `other` contracts need a documented example.
- **Fix:** v1.4.2 adds `permissions.enforcement: declarative`, the
  `d4 evidence record` helper, explicit path/script-verifier docs, and a
  data-product `other` example.
- **Proof Artifact:** the data-platform adoption artifacts under
  `agent-comms/from-data-platform/036-d4-v1.4-adoption/`.
- **Acceptance:** data-platform feedback 038 (2026-12-13) confirmed the v1.4.2
  adoption fixes: the evidence helper, `permissions.enforcement: declarative`,
  and the `kind: other` data-product guidance all work in the real project.
  Feedback 039 confirmed the same contracts/EWP/evidence validators remain green
  on v1.4.3.
- **Notes:** Structured result counts and evidence supersession/retention are
  deferred; the data-platform agent considered the current `result` shape
  acceptable.

## Acceptance Criteria Coverage (v1.4.2 follow-up)

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| Evidence artifact path resolution is explicit | EVD-05 | [x] |
| Script verifier `tool`/`tool_version` is documented | EVD-05 | [x] |
| Permissions are visibly declarative | EVD-05 | [x] |
| Data-product `other` contract example exists | EVD-05 | [x] |
| `d4 evidence record` fills hashes and timestamps | EVD-05 | [x] |
