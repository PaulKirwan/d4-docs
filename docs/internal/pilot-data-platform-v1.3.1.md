# Evidence Log: v1.3.1 label-placement patch

**Related:** [Specification](../specification.md) · [Docs index](../README.md) · [v1.3 plan](plan-v1.3.md) · [v1.3 evidence](pilot-data-platform-v1.3.md)

**Subject:** data-platform acceptance feedback 035
**Maintained by:** Architecture
**Purpose:** Proof that the v1.3.1 patch resolves the label collisions and the
wide-theme rounding false positive reported by the data-platform agent.

> **Follow-up:** feedback 037 showed that the formal label geometry and the
> Draw.io renderer still disagreed. v1.3.2/v1.4.3 corrected the mxGraph label
> `x` mapping; feedback 039 accepted the rendered views. See
> [`pilot-data-platform-v1.3.2.md`](pilot-data-platform-v1.3.2.md).

---

### EVD-01 — The reported failures are reproduced

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** data-platform feedback 035; PLAN-D4-004 T-3.3/T-4.1
- **Type:** bug reproduction
- **Command / Procedure:**

  ```bash
  python3 d4_linter.py \
    --arch system.arch.yaml --config d4.config.yaml --views d4.views.yaml \
    --strict-tickets
  ```

- **Observed Result:** 54 `D4-L058` label warnings and one `D4-L059` crossing
  warning on the data-platform views. At `node_width: 340`,
  `L3-pipelines.drawio` reported a false non-orthogonal segment on
  `e-rel-pipelines-spark-01`.
- **Proof Artifact:** `agent-comms/from-data-platform/035-d4-v1.3-acceptance.md`
  and the attached `linter-v1.3.txt`.

---

### EVD-02 — Label placement treats nodes and labels as obstacles

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** v1.3.1 fix
- **Type:** test
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/test_labels.py -q
  ```

- **Observed Result:** `5 passed`. The tests cover action truncation with a full
  tooltip, label-overlap avoidance in the 14-node L3 agents view at
  `node_width: 280` and `340`, wide-theme orthogonality, label-offset parsing,
  and fractional port-rounding tolerance.
- **Proof Artifact:** [`tests/test_labels.py`](../../tests/test_labels.py)
- **Notes:** The compiler tries path positions and perpendicular offsets, with
  nodes and previously placed labels as obstacles.

---

### EVD-03 — Data-platform L3 views are clean at 280 and 340

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** data-platform acceptance
- **Type:** manual-verification
- **Command / Procedure:**

  ```bash
  python3 tools/d4_compile.py render \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --target drawio --level 3 \
    --focus SYS-DATA-PLATFORM.CNT-AGENTS \
    --theme narrow.theme.yaml \
    --out /tmp/opencode/dp-v13/L3-agents-280.drawio
  python3 tools/d4_compile.py render \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --target drawio --level 3 \
    --focus SYS-DATA-PLATFORM.CNT-TELEMETRY \
    --theme narrow.theme.yaml \
    --out /tmp/opencode/dp-v13/L3-telemetry-280.drawio
  ```

- **Observed Result:** At `node_width: 280`, L3 agents and L3 telemetry have no
  `D4-L061` overlaps. At `node_width: 340`, both are also clean of `D4-L058`
  width warnings. `L3-pipelines` at 340 has no `D4-L059` non-orthogonal error.
- **Proof Artifact:** the commands above; the data-platform model is at
  `3ce4a7f`.
- **Notes:** The long component IDs still produce `D4-L058` width warnings at
  280; `node_width: 340` clears them and is now safe.

---

### EVD-04 — Dense views fail deterministically instead of emitting overlaps

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** v1.3.1 fix
- **Type:** lint
- **Command / Procedure:**

  ```bash
  python3 d4_linter.py --arch system.arch.yaml --views d4.views.yaml
  ```

- **Observed Result:** `D4-L061` is an error for label/node and label/label
  overlaps. A view that cannot place all labels cleanly fails rather than
  producing a clean warning count with unusable output.
- **Proof Artifact:** [`docs/linter.md`](../linter.md) §7.2
- **Notes:** `D4-L059` remains a warning for excessive crossings; split the view
  if the crossing count is high.

---

### EVD-05 — Full gate and determinism

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** v1.3.1 release
- **Type:** test / lint
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/ -q
  ./scripts/check.sh
  python3 scripts/check-doc-links.py
  ```

- **Observed Result:** `235 passed`; `All D4 checks passed.`; `checked 91 files;
  broken links: 0`.
- **Proof Artifact:** local gate log; tag CI after the release commit.
- **Notes:** Draw.io and theme goldens were regenerated for the new label
  placement and theme tokens.

---

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| L3 agents has no overlapping labels | EVD-02, EVD-03 | [x] |
| L3 telemetry is legible | EVD-03 | [x] |
| Wide theme does not produce false non-orthogonal errors | EVD-02, EVD-03 | [x] |
| Labels truncate with the full text available | EVD-02 | [x] |
| Dense views fail deterministically on overlap | EVD-04 | [x] |
| Full gate and determinism | EVD-05 | [x] |

## Deferred

- Edge bundling and label lanes for very dense views.
- The data-platform L2-control view remains a dense view; split it further or
  accept the remaining crossing warning.
