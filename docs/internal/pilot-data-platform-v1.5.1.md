# Evidence Log: v1.5.1 edge-aware label placement

**Related:** [Specification](../specification.md) · [Docs index](../README.md) · [v1.5 plan](plan-v1.5.md) · [v1.4.4 evidence](pilot-data-platform-v1.4.4.md)

**Subject:** data-platform feedback 040 — edge-aware label placement
**Maintained by:** Architecture
**Purpose:** Proof that Draw.io label placement avoids other edges' segments and
that the data-platform L2-control view without portal navigation is clean.

---

### EVD-01 — L2-control without portal navigation is clean

- **Date:** 2026-12-14
- **Author:** Architecture
- **Traceability:** data-platform feedback 040; DEC-D4-055
- **Type:** benchmark / validation
- **Command / Procedure:**

  ```bash
  # Remove "HTTPS (navigation)" from VIEW-L2-CONTROL-DRAWIO include protocols
  # (the ten portal navigation edges), then compile with v1.5.0 and v1.5.1.
  python3 tools/d4_compile.py render \
    --arch /tmp/opencode/data-platform-v15/system.arch.yaml \
    --target drawio --level 2 \
    --view VIEW-L2-CONTROL-DRAWIO \
    --views /tmp/opencode/data-platform-v15/d4.views.noportal.yaml \
    --theme /tmp/opencode/data-platform-v15/themes/default.yaml \
    --out /tmp/opencode/L2-control-noportal.drawio
  ```

- **Observed Result:**

  | Version | Canvas | `D4-L061` |
  | :--- | :--- | :--- |
  | v1.5.0 | 2400×1216 | 1 — `e-rel-eng-portal-01` and `e-rel-portal-chaos-01` |
  | v1.5.1 | 2400×1216 | 0 |

  The v1.5.1 view has no geometry findings at all: no `D4-L061` overlaps and no
  `D4-L059` crossing warning.
- **Proof Artifact:** `/tmp/opencode/L2-control-noportal.drawio`; the
  data-platform model is at `36f4c6a`.
- **Notes:** The portal navigation edges are the ten relationships with protocol
  `HTTPS (navigation)`. Removing them from the view reduced the canvas height
  from 1376 to 1216.

---

### EVD-02 — Edge-segment obstacle regression test

- **Date:** 2026-12-14
- **Author:** Architecture
- **Traceability:** v1.5.1 fix
- **Type:** test
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/test_labels.py -q
  ```

- **Observed Result:** `7 passed`. The new test places a vertical segment across
  the route midpoint and asserts the label box moves clear of it; without
  segments the label stays at the midpoint.
- **Proof Artifact:** [`tests/test_labels.py`](../../tests/test_labels.py)
- **Notes:** Edge-line avoidance is best-effort: a two-pass search tries
  edge-free positions first, then node/label-clear positions, so it never
  regresses `D4-L061` clearance.

---

### EVD-03 — Existing views remain clean

- **Date:** 2026-12-14
- **Author:** Architecture
- **Traceability:** v1.5.1 fix
- **Type:** validation
- **Command / Procedure:** Recompile the data-platform L3 views and the payment
  reference example with v1.5.1.

- **Observed Result:**
  - L3 agents (2400×856), L3 telemetry (1760×1176), and L3 pipelines
    (2000×856): 0 geometry findings.
  - L2-control with portal navigation: no `D4-L061`; the existing 52-crossing
    warning remains.
  - Payment L2/L3: clean.
- **Proof Artifact:** the compiled artifacts and `d4_geometry` findings.

---

### EVD-04 — Full gate

- **Date:** 2026-12-14
- **Author:** Architecture
- **Traceability:** v1.5.1 release
- **Type:** test / lint
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/ -q
  ./scripts/check.sh
  python3 scripts/check-doc-links.py
  ```

- **Observed Result:** `298 passed`; `All D4 checks passed.`; docs links clean.
- **Proof Artifact:** local gate log; tag CI after the release commit.

---

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| Labels avoid other edges' segments | EVD-01, EVD-02 | [x] |
| Removing portal navigation does not create a label collision | EVD-01 | [x] |
| Existing L3 views remain clean | EVD-03 | [x] |
| Full gate and determinism | EVD-04 | [x] |

## Deferred

- Full edge bundling and label lanes remain later work.
- The L2-control split into access and delivery views is still the data-platform
  follow-up; the no-portal experiment is clean.
