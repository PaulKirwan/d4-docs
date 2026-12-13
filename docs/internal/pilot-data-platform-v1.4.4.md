# Evidence Log: v1.4.4 SVG export and boundary labels

**Related:** [Specification](../specification.md) · [Docs index](../README.md) · [v1.4 plan](plan-v1.4.md) · [v1.3.2 evidence](pilot-data-platform-v1.3.2.md)

**Subject:** data-platform feedback 040
**Maintained by:** Architecture
**Purpose:** Confirm the v1.4.4 boundary-title alignment, document the SVG
export fallback for published artifacts, and record the deferred edge-aware
label-placement work.

---

### EVD-01 — v1.4.4 boundary title is top-aligned

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** data-platform feedback 040; v1.4.4
- **Type:** test
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/test_drawio_structure.py -q
  ```

- **Observed Result:** The boundary cell style contains
  `html=1;whiteSpace=wrap;verticalAlign=top;`. The structural regression test
  asserts the style. The data-platform browser and cairosvg exports show the
  boundary title in the top padding, clear of child nodes and edges.
- **Proof Artifact:** [`tests/test_drawio_structure.py`](../../tests/test_drawio_structure.py)
- **Notes:** This applies to L2 system boundaries and L3 focus-container
  boundaries.

---

### EVD-02 — Published SVG export keeps the text fallback

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** data-platform feedback 040
- **Type:** documentation
- **Command / Procedure:** The recommended published-artifact export is:

  ```bash
  drawio --no-sandbox --export --format svg --theme light \
    --border 10 --size diagram --embed-svg-fonts false \
    --output docs/architecture/L2.svg docs/architecture/L2.drawio
  ```

  Do not pass `--optimize-svg`; it keeps HTML labels and drops the
  `<text>`/`<tspan>` fallback used by Inkscape, librsvg, Office, and cairosvg.

- **Observed Result:** The data-platform export path uses the fallback flags plus
  `scripts/finalize-architecture-svg.py` to remove Draw.io's "Text is not SVG"
  notice and fail if no fallback text is present.
- **Proof Artifact:** [`docs/tooling.md`](../tooling.md) §5.1 and
  [`docs/publishing.md`](../publishing.md) §4.1
- **Notes:** Browser previews can use optimized SVG; published artifacts must
  not.

---

### EVD-03 — Edge-aware label placement deferred to v1.5

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** data-platform feedback 040
- **Type:** planning
- **Command / Procedure:** The data-platform removed ten portal navigation edges
  from L2-control; the canvas height fell by ~190 px and long edges were
  reduced, but the current placement heuristic then put
  `e-rel-eng-portal-01` and `e-rel-portal-chaos-01` labels in a `D4-L061`
  collision. The labels avoid nodes and other labels, but not other edges'
  segments.

- **Observed Result:** L2-control remains a 52-crossing warning; the view is
  kept as-is for this increment. The data-platform will split access and
  delivery views next.
- **Proof Artifact:** the v1.4.4 `L2-control` artifacts and
  [`docs/internal/2026-12-13/README.md`](2026-12-13/README.md)
- **Notes:** Edge-aware label placement (avoid other edges' segments) is added
  to the v1.5 scope as an optional refinement; it is not required for the
  current acceptance.

---

### EVD-04 — Full gate

- **Date:** 2026-12-13
- **Author:** Architecture
- **Traceability:** v1.4.4
- **Type:** test / lint
- **Command / Procedure:**

  ```bash
  python3 -m pytest tests/ -q
  ./scripts/check.sh
  python3 scripts/check-doc-links.py
  ```

- **Observed Result:** `276 passed`; `All D4 checks passed.`; docs links clean.
- **Proof Artifact:** local gate log; v1.4.4 CI run.

---

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| Boundary title is top-aligned and clear of children | EVD-01 | [x] |
| Published SVG export keeps the text fallback | EVD-02 | [x] |
| Edge-aware label placement is tracked | EVD-03 | [x] |
| Full gate and determinism | EVD-04 | [x] |

## Deferred

- Edge-aware label placement (avoid other edges' segments): v1.5.
- L2-control split into access and delivery views: data-platform follow-up.
- Edge bundling and label lanes remain deferred.
