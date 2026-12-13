# Evidence Log: v1.3.2 / v1.4.3 label renderer mapping fix

**Related:** [Specification](../specification.md) · [Docs index](../README.md) · [v1.3 plan](plan-v1.3.md) · [v1.3.1 evidence](pilot-data-platform-v1.3.1.md)

**Subject:** data-platform acceptance feedback 037
**Maintained by:** Architecture
**Purpose:** Proof that the Draw.io edge-label position is decoded with the same
mxGraph convention the renderer uses, and that the rendered L3 views are free of
label collisions.

**Acceptance:** data-platform feedback 039 (2026-12-13) accepted the v1.4.3
rendered views: L3 agents and L3 telemetry are collision-free, L3 pipelines is
clean at 340, and `D4-L061` is zero. The v1.3 rendered-label issue is closed.

---

### EVD-01 — The geometry check and the renderer disagreed

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** data-platform feedback 037; v1.4.1 artifacts
- **Type:** bug reproduction
- **Command / Procedure:**

  ```bash
  drawio --export --format svg \
    --output /tmp/opencode/L3-telemetry.svg \
    L3-telemetry.drawio
  ```

  The SVG was parsed for the label background `<image>` boxes and the node
  `<rect>` boxes.

- **Observed Result:** `d4_geometry` reported 0 `D4-L061` errors on the v1.4.1
  artifacts. The renderer SVG showed:
  - L3 telemetry: 13 label/label overlaps and 3 label/node overlaps;
  - L3 agents: 2 label/label overlaps and 3 label/node overlaps.

- **Proof Artifact:** the v1.4.1 `.drawio`/`.svg` files from feedback 037.
- **Notes:** The PNGs showed the same collisions, so the formal check was wrong,
  not the renderer.

---

### EVD-02 — Root cause: mxGraph label `x` is in `[-1, 1]`

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** v1.3.2/v1.4.3 fix
- **Type:** manual-verification
- **Command / Procedure:**

  A minimal edge from a node at `x=100` to a node at `x=500` was exported with
  labels at `x=-0.5`, `x=0`, and `x=0.5`.

- **Observed Result:** The renderer placed the labels at 25%, 50%, and 75% of
  the edge respectively. The compiler had treated `x` as a `[0, 1]` path ratio,
  so `x=0.5` was placed at 75% while the obstacle check used 50%.

- **Proof Artifact:** the minimal reproduction and SVG label centers.
- **Notes:** The label `mxPoint as="offset"` remains a pixel offset.

---

### EVD-03 — Compiler and linter now use the same mapping

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** v1.3.2/v1.4.3 fix
- **Type:** test
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/test_labels.py -q
  ```

- **Observed Result:** `6 passed`. The tests cover action truncation, collision
  avoidance, wide themes, label offsets, fractional port rounding, and the
  mxGraph `x` mapping (`-0.5` → 25%, `0` → 50%, `0.5` → 75%).
- **Proof Artifact:** [`tests/test_labels.py`](../../tests/test_labels.py)
- **Notes:** The compiler writes `x = 2 * ratio - 1`; the geometry parser
  decodes `(x + 1) / 2`.

---

### EVD-04 — Fixed L3 views are clean in the renderer

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** data-platform acceptance
- **Type:** manual-verification / SVG parsing
- **Command / Procedure:**

  ```bash
  python3 tools/d4_compile.py render \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --target drawio --level 3 \
    --focus SYS-DATA-PLATFORM.CNT-AGENTS \
    --theme /tmp/opencode/dp-v13/nw340.theme.yaml \
    --out /tmp/opencode/dp-v13/L3-agents-fixed.drawio
  python3 tools/d4_compile.py render \
    --arch /tmp/opencode/data-platform-v13/system.arch.yaml \
    --target drawio --level 3 \
    --focus SYS-DATA-PLATFORM.CNT-TELEMETRY \
    --theme /tmp/opencode/dp-v13/nw340.theme.yaml \
    --out /tmp/opencode/dp-v13/L3-telemetry-fixed.drawio
  drawio --export --format svg --output /tmp/opencode/L3-agents-fixed.svg \
    /tmp/opencode/dp-v13/L3-agents-fixed.drawio
  drawio --export --format svg --output /tmp/opencode/L3-telemetry-fixed.svg \
    /tmp/opencode/dp-v13/L3-telemetry-fixed.drawio
  ```

- **Observed Result:** Parsing the SVG label background boxes:
  - L3 agents: 0 label/label overlaps, 0 label/node overlaps;
  - L3 telemetry: 0 label/label overlaps, 0 label/node overlaps.

  `d4_geometry` also reports 0 `D4-L061` errors for both.
- **Proof Artifact:** the exported SVGs and the label-box parser output.
- **Notes:** This is renderer-level evidence, not just the D4 geometry model.

---

### EVD-05 — Old artifacts now fail correctly

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** v1.3.2/v1.4.3 fix
- **Type:** lint
- **Command / Procedure:**

  ```bash
  python3 d4_linter.py --arch system.arch.yaml --views d4.views.yaml
  ```

- **Observed Result:** On the v1.4.1 artifacts, `D4-L061` reports the real
  collisions (L3 telemetry 19 findings, L3 agents 3, L2-control 32). On the
  regenerated v1.4.3 artifacts, the payment and L3 views report zero
  `D4-L061` errors.
- **Proof Artifact:** [`docs/linter.md`](../linter.md) §7.2
- **Notes:** Dense L2-control still has a crossing warning; the data-platform is
  splitting it further.

---

### EVD-06 — Full gate

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** v1.3.2/v1.4.3 release
- **Type:** test / lint
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/ -q
  ./scripts/check.sh
  python3 scripts/check-doc-links.py
  ```

- **Observed Result:** `275 passed`; `All D4 checks passed.`; `checked 99 files;
  broken links: 0`.
- **Proof Artifact:** local gate log; tag CI after the release commit.

---

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| The formal check matches the renderer | EVD-01–EVD-04 | [x] |
| L3 agents has no rendered label collisions | EVD-04 | [x] |
| L3 telemetry is legible | EVD-04 | [x] |
| Old artifacts fail correctly | EVD-05 | [x] |
| Full gate and determinism | EVD-06 | [x] |

## Deferred

- L2-control remains a dense view; split access and delivery flows further.
- Edge bundling and label lanes are still deferred.
