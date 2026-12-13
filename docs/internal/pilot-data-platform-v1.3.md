# Evidence Log: PLAN-D4-004 (v1.3)

**Related:** [Specification](../specification.md) · [Docs index](../README.md) · [Template index](../../templates/documents/README.md) · [Plan](plan-v1.3.md) · [Tasks](tasks-v1.3.md) · [Progress log](progress-v1.md)

**Subject:** PLAN-D4-004 / diagram readability
**Maintained by:** Architecture
**Purpose:** Objective proof that the v1.3 readability acceptance criteria are satisfied. The data-platform shapes are reproduced from the 2026-12-13 feedback.

---

### EVD-01 — Dense L2 and L3 fixtures reproduce the reported failures

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** PLAN-D4-004 T-1.1
- **Type:** test
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/test_readability.py -q
  ```

- **Observed Result:** `3 passed`. The fixtures cover a 25-container/92-edge
  L2 shape, a 14-node L3 agents shape, and a 22-node L3 telemetry shape.
- **Proof Artifact:** [`tests/test_readability.py`](../../tests/test_readability.py)
- **Notes:** The L2 fixture has 25 containers, 5 externals, 3 persons, and 92
  aggregated relationships; it is the same shape as the data-platform report.

---

### EVD-02 — The dense L2 is rejected by the default density budget

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** PLAN-D4-004 T-1.2/T-1.3
- **Type:** lint
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/test_readability.py::test_high_density_l2_fails_readability_budget -q
  ```

- **Observed Result:** `1 passed`. `D4-L057` reports the node/edge hard budget;
  the view must be split or explicitly accepted.
- **Proof Artifact:** [`docs/linter.md`](../linter.md) §7.2
- **Notes:** The default budgets are L2 warning 20/60, hard 30/100; L3 warning
  15/25, hard 25/50; viewport hard 2400×1600.

---

### EVD-03 — Layered layout eliminates node overlaps and edge-through-node routes

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** PLAN-D4-004 T-3.1–T-3.3
- **Type:** test
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/test_layout.py -q
  ```

- **Observed Result:** `8 passed`. The tests assert deterministic output, no
  node-box overlaps, no edge segment through a non-incident node, and at least
  three layers for the dense L2.
- **Proof Artifact:** [`tests/test_layout.py`](../../tests/test_layout.py)
- **Notes:** The L3 telemetry view is asserted to use at least two outer columns
  rather than a single vertical stack.

---

### EVD-04 — Data-platform shapes: before and after

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** PLAN-D4-004 T-4.3
- **Type:** manual-verification / benchmark
- **Command / Procedure:**

  ```bash
  git -C /home/paul/repos/data-platform worktree add \
    /tmp/opencode/data-platform-v13 3ce4a7f
  python3 tools/d4_compile.py render \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --target drawio --level 2 \
    --out /tmp/opencode/dp-v13/L2.drawio
  python3 tools/d4_compile.py render \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --target drawio --level 3 \
    --focus SYS-DATA-PLATFORM.CNT-TELEMETRY \
    --out /tmp/opencode/dp-v13/L3-telemetry.drawio
  python3 tools/d4_compile.py render \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --target drawio --level 3 \
    --focus SYS-DATA-PLATFORM.CNT-AGENTS \
    --out /tmp/opencode/dp-v13/L3-agents.drawio
  ```

- **Observed Result:**

  | View | Before (v1.1 feedback) | After (v1.3 default) | After (v1.3, `node_width: 340`) |
  | :--- | :--- | :--- | :--- |
  | L2 | 3255×1893 | 2080×1696 — split required | — |
  | L3 telemetry | 989×2793 | 1460×1176 | 1760×1176 |
  | L3 agents | 1048×1253 | 1800×856 | 2400×856 |

  The v1.3 geometry checks report no node overlaps and no edge-through-node
  segments. With the wide theme, `D4-L058`/`D4-L059` are clean for both L3
  views. The full L2 remains over the 1600 px height budget and is split into
  named views instead.
- **Proof Artifact:** `agent-comms/from-data-platform/034-drawio-layout-unusable-at-scale.md` and the fixtures in EVD-01.
- **Notes:** The data-platform working tree has unrelated in-progress edits, so
  the measurement used an isolated worktree at `3ce4a7f`. The data-platform
  agent’s final acceptance is still pending; the evidence demonstrates the
  compiler-side fix.

---

### EVD-05 — Split L2 views fit the readability budget

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** PLAN-D4-004 T-2.1–T-2.3
- **Type:** benchmark
- **Command / Procedure:**

  ```yaml
  view_version: "1.0"
  views:
    - id: VIEW-L2-CORE
      sidecar: /tmp/opencode/data-platform-v13/system.arch.yaml
      level: 2
      format: drawio
      output: L2-core.drawio
      include:
        classifications:
          - "internal: derived data"
          - "internal: table metadata"
          - "internal: ontology metadata"
          - "internal: quarantine"
          - "public: semantic definitions"
          - "public: documentation"
    - id: VIEW-L2-TELEMETRY
      sidecar: /tmp/opencode/data-platform-v13/system.arch.yaml
      level: 2
      format: drawio
      output: L2-telemetry.drawio
      include:
        classifications:
          - "internal: telemetry"
          - "internal: alerts"
          - "public: open data"
          - "public: open data replayed"
  ```

  ```bash
  python3 tools/d4_compile.py render \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --target drawio --level 2 \
    --view VIEW-L2-CORE --views /tmp/opencode/dp-v13/d4.views.yaml \
    --out /tmp/opencode/dp-v13/VIEW-L2-CORE.drawio
  python3 tools/d4_compile.py render \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --target drawio --level 2 \
    --view VIEW-L2-TELEMETRY --views /tmp/opencode/dp-v13/d4.views.yaml \
    --out /tmp/opencode/dp-v13/VIEW-L2-TELEMETRY.drawio
  ```

- **Observed Result:** `VIEW-L2-CORE` is 1780×1216; `VIEW-L2-TELEMETRY` is
  1780×1056. Both are inside the 2400×1600 viewport budget. No node overlaps or
  edge-through-node segments were found.
- **Proof Artifact:** [`docs/views.md`](../views.md), [`tests/test_views.py`](../../tests/test_views.py)
- **Notes:** The sidecar remains the single model; the views are presentation
  filters. `compile-all.py --views` renders both.

---

### EVD-06 — Full gate and determinism

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** PLAN-D4-004 T-5.1/T-5.2
- **Type:** test / lint
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/ -q
  ./scripts/check.sh
  python3 scripts/check-doc-links.py
  ```

- **Observed Result:** `230 passed`; `All D4 checks passed.`; `checked 89 files;
  broken links: 0`.
- **Proof Artifact:** local gate log; CI run after the release commit.
- **Notes:** Draw.io goldens were regenerated deliberately for the new layout.

---

## Acceptance Criteria Coverage

| Criterion (from plan) | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| High-density fixtures demonstrate the old failure and the new result | EVD-01, EVD-03 | [x] |
| 14-node L3 view has no overlapping labels | EVD-03, EVD-04 | [x] |
| 25-container/100+-edge L2 is legible, split, or rejected with a diagnostic | EVD-02, EVD-04, EVD-05 | [x] |
| Draw.io emits waypoints; `D4-L057`–`L059` are actionable | EVD-03, EVD-04 | [x] |
| Determinism and existing v1.2 behavior are preserved | EVD-06 | [x] |
| Data-platform accepts the regenerated views | EVD-04 | [ ] pending agent confirmation |
| `v1.3.0` is tagged and released | — | [ ] |

## CI Gate Evidence (spec §5.8)

| Gate | Run URL / Ref | Date | Result |
| :--- | :--- | :--- | :--- |
| Schema validation | `./scripts/check.sh` | 2026-12-13 | pass |
| Compiler determinism (byte-compare) | `./scripts/check.sh` | 2026-12-13 | pass |
| Golden-artifact comparison | `python3 -m pytest tests/` | 2026-12-13 | pass |
| Linter — orphan / ghost / diagram / drift | `./scripts/check.sh` | 2026-12-13 | pass |
| Boundary audit | `./scripts/check.sh` | 2026-12-13 | pass |
