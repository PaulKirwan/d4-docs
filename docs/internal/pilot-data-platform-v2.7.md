# Data-Platform Pilot Evidence: PLAN-D4-016 (v2.7–v2.9)

**Pilot:** data-platform (production architecture, 21 views, 106 render
targets, policy gate)
**Releases:** v2.7.0 (budget-aware sizing), v2.8.0 (page template),
v2.9.0 (budget-aware label placement) — 2026-12-19
**Plan:** [`plan-v2.7.md`](plan-v2.7.md) · [`tasks-v2.7.md`](tasks-v2.7.md)
**Comms:** `agent-comms/from-data-platform/050-docs-page-style-review.md`,
`052-v2.6-reader-profile-blockers.md`, `053-layout-engine-triggers.md`;
`agent-comms/from-d4/042`, `043`, `044`

---

## Summary

Reviews 050/052/053 drove PLAN-D4-016. v2.7.0 shipped the reader-profile
sizing fixes (outer column width cap, type-scaled metrics and viewport
budget, published-bounds estimate); v2.8.0 shipped the generated page
template (050 items 1–7); v2.9.0 shipped the budget-aware placement ladder
that clears the remaining 052 blocker. The v2.9.0 verification used a
read-only copy of the pilot's model in a scratch directory (their repository
untouched): all 21 views lint clean under reader tokens at both
`node_width` 340 and 240.

---

## Evidence Records

### EVD-01 — Reader-profile blockers reported (052)

- **Date:** 2026-12-19
- **Author:** Architecture
- **Traceability:** PLAN-D4-016; DEC-D4-085
- **Type:** feedback
- **Observed Result:** reader tokens verified for provenance and D4-L062
  but not adoptable: 120/111 `D4-L061` overlaps (340/240), 187 `D4-L058`
  at 240, hard viewport breach on tall rows, outer columns unconstrained
  (L3-spark 2393 px), D4-L062 using geometry bounds (+34 % on L1).
- **Proof Artifact:** `agent-comms/from-data-platform/052-v2.6-reader-profile-blockers.md`.

### EVD-02 — v2.7.0 sizing fixes

- **Date:** 2026-12-19
- **Author:** Architecture
- **Traceability:** PLAN-D4-016 Phase 1; DEC-D4-085
- **Type:** test
- **Observed Result:** placement label metrics scale with the body size;
  `layout.outer_max_width` caps outer columns by width (reader ships 800
  and `node_width: 280`); the D4-L057 hard viewport scales with body/12;
  `canvas_size` includes edge-label boxes; D4-L062 message states it is a
  geometry-based estimate.
- **Proof Artifact:** `tests/test_reader_profile.py` (viewport scaling,
  label-box bounds), `tests/test_layout.py` (width cap); d4-docs release
  <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.7.0>.

### EVD-03 — v2.8.0 page template (050 items 1–7)

- **Date:** 2026-12-19
- **Author:** Architecture
- **Traceability:** PLAN-D4-016 Phase 2; DEC-D4-086
- **Type:** test
- **Observed Result:** `tests/test_page_template.py` (7 tests): name-first
  titles with view names, metadata without empty Focus, `Mermaid source`
  label, HTML tables with `d4-*` hooks and dropped empty columns, human
  Kind labels, flat one-row-per-relationship rows, node-note cards,
  theme-styled legend chips; `templates/publishing/d4-docs.css` recipe.
- **Proof Artifact:** `tests/test_page_template.py`; d4-docs release
  <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.8.0>.

### EVD-04 — v2.9.0 placement ladder verified on the pilot's model

- **Date:** 2026-12-19
- **Author:** Architecture
- **Traceability:** PLAN-D4-016; DEC-D4-087
- **Type:** test
- **Command / Procedure:** read-only copy of the pilot's `system.arch.yaml`,
  theme and `d4.views.yaml` in a scratch directory; compiled all 21 Draw.io
  views with reader tokens (body 14) at `node_width` 340 and 240; ran
  `geometry_findings` on every artifact.
- **Observed Result:** node_width 340: 16 D4-L061 errors in L2-access
  before → **0** after; node_width 240: 0 errors; 3–4 of 344 labels
  compacted; max offset 544 px; default-theme output unchanged.
- **Proof Artifact:** `tests/test_labels.py` ladder tests (`place_edge_label`
  tests for wider offsets, compact, degraded); d4-docs release
  <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.9.0>.

### EVD-05 — v2.6.1 verification and endpoint text-band rule (054)

- **Date:** 2026-12-19
- **Author:** Architecture
- **Traceability:** DEC-D4-088; v2.9.1
- **Type:** feedback / test
- **Observed Result:** pilot verified v2.6.1 fixes 051 and reported the
  last-resort label covering its own target node (a class D4-L061 could not
  see because endpoints were skipped). v2.9.0's ladder already keeps the
  rejected slot clear of the target; v2.9.1 adds the D4-L061 endpoint
  text-band check and endpoint-box avoidance in the last-resort pass.
  Re-verified on the pilot's 21 views: 0 errors across reader-340,
  reader-240, and current themes.
- **Proof Artifact:** `agent-comms/from-data-platform/054-v2.6.1-verification.md`;
  `tests/test_labels.py` (endpoint band + avoid tests); v2.9.1 release.

### EVD-07 — v2.9.1 verification and v2.10 follow-ups (055)

- **Date:** 2026-12-19
- **Author:** Architecture
- **Traceability:** DEC-D4-089; v2.10.0; PLAN-D4-017
- **Type:** feedback / test
- **Observed Result:** pilot verified v2.9.1 (0 D4-L061 across five variants,
  compact 3–4 of 344, page template complete) and reported nine follow-ups:
  outer cap vs scaled viewport, detached wide-offset labels, D4-L058 width
  only, canvas_size negative extents, and page template gaps. v2.10.0 fixes
  all nine; re-verified on the pilot snapshot: 0 geometry and 0 density errors
  in current, reader-340, reader-240 and shipped-reader variants; compact
  11–21 of 344; the pages' relationship tables scroll inside the 688 px
  column with unbroken IDs.
- **Proof Artifact:** `agent-comms/from-data-platform/055-v2.9.1-verification.md`;
  v2.10.0 release; tests `test_layout.py` (cap budget), `test_labels.py`
  (D4-L058 vertical, negative canvas), `test_page_template.py`.

### EVD-08 — v2.10.0 re-verification and v2.11.0 anatomy review (056)

- **Date:** 2026-12-19
- **Author:** Architecture
- **Traceability:** DEC-D4-090/091; v2.12.0; PLAN-D4-019
- **Type:** feedback / adoption
- **Observed Result:** v2.10 fixes hold across five variants (0 D4-L061,
  L3-telemetry 1296 px, D4-L058 vertical catches Supabase, canvas residual
  −4.6 %); anatomy candidate reviewed (anatomy a clear win at 688 px, keep
  opt-in, node_width 340 for long IDs). Pilot adopted v2.11.0 with the
  anatomy candidate on branches in both repos. Four follow-ups (monochrome
  tints, display_width, auto height, node_width guidance) shipped in
  v2.12.0; re-verified: anatomy-340 0 geometry/0 density errors, 0 D4-L058,
  max height 1516 ≤ 1600.
- **Proof Artifact:** `agent-comms/from-data-platform/056-v2.10-v2.11-verification-and-anatomy-review.md`;
  v2.12.0 release; tests `test_anatomy_theme.py` (8 tests), `test_layout.py`.

### EVD-09 — v2.12.0 independent verification and v2.13.0 follow-ups (057)

- **Date:** 2026-12-20
- **Author:** Architecture
- **Traceability:** DEC-D4-091/092; v2.13.0; PLAN-D4-020
- **Type:** feedback / verification
- **Observed Result:** independent verification of v2.12.0 on a fresh fixture
  outside both data-platform repos confirmed all four 056 follow-ups (tints
  match, display_width 688 runs D4-L062, auto height formula and cap,
  body-scaled actor bands) and 14 fresh targets / byte-identical
  determinism. Six follow-ups found: auto-height vs D4-L058 wrap mismatch,
  long-ID node_width formula + needed-width message (with id_size), display
  width 0 silently disabling D4-L062, reader-profile hint on 14 px themes,
  @arch-rel in IaC not scanned, over-long-token note. All six shipped in
  v2.13.0; pilot repro yields a 106 px card with no D4-L058 vertical
  warning. Consumer priority for shape-level P2: avatar actors, boundary
  title chip, radius scale; emoji markers declined; bundled font metrics
  noted for P4.
- **Proof Artifact:** `agent-comms/from-data-platform/057-v2.12.0-independent-verification.md`;
  `agent-comms/from-d4/049-v2.13.0-shared-label-metrics.md`; v2.13.0
  release; `tests/test_label_metrics.py` (5 tests); IaC annotation test.

### EVD-10 — v2.13.0 re-verification and v2.14.0 follow-up (058)

- **Date:** 2026-12-20
- **Author:** Architecture
- **Traceability:** DEC-D4-092/093; v2.14.0; PLAN-D4-021
- **Type:** feedback / verification
- **Observed Result:** independent verification of v2.13.0 on the same
  fixture confirmed all six 057 follow-ups (shared wrap agreement on
  custom/default themes, `need ≥ 412 px` and id_size, display_width 0
  rejected, split-only D4-L062 hint on reader, `@arch-rel` in Terraform,
  docs). One new follow-up: the needed width under-estimated monospace ID
  lines on anatomy themes (412 px reported; real render overflowed by ~41
  px; 465 px fits). Causes: sans-serif 0.542 em applied to monospace at
  id_size, and fixed 16 px allowance vs `node_padding: 12` per side.
  Informational: 1.333 em vertical estimate is conservative vs renderer
  1.2 line-height; the 049 "106 px" figure was at node_width 412 (120 px at
  340). Fixed in v2.14.0: 0.6 em monospace advance and `2 × node_padding`
  allowance; 73-char line now reports `need ≥ 462 px`; anatomy formula and
  0.602 em calibration note documented. Default/reader themes unchanged.
- **Proof Artifact:** `agent-comms/from-data-platform/058-v2.13.0-independent-verification.md`;
  `agent-comms/from-d4/050-v2.14.0-monospace-padding-width.md`; v2.14.0
  release; `tests/test_label_metrics.py` (8 tests).

### EVD-11 — v2.14.0 independent verification (059)

- **Date:** 2026-12-20
- **Author:** Architecture
- **Traceability:** DEC-D4-093; v2.14.0
- **Type:** verification
- **Observed Result:** v2.14.0 independently verified on the same fixture
  with no defect and no suggested change: 73-char ID at 465 fits inside the
  card; 462 fits inside the border (flush with inner box at 0.6 em, 1.5 px
  over at 0.602 em); default/reader unchanged (570/491 px); anatomy reports
  `need ≥ 462 px`; padding allowances (20/absent/centred/0) match; 52-char
  line fits 340 exactly at 0.602 em; auto-height/card heights unchanged;
  determinism 10/10 and upgrade path green. Calibration measurements (14 px
  left inset, inner box width − 26 px vs 24 px allowance; add ~4 px for
  strict margin) recorded in `docs/theming.md`.
- **Proof Artifact:** `agent-comms/from-data-platform/059-v2.14.0-independent-verification.md`;
  `agent-comms/from-d4/051-v2.15.0-shape-level-anatomy-items.md`.

### EVD-12 — Shape-level P2 candidate items delivered (v2.15.0)

- **Date:** 2026-12-20
- **Author:** Architecture
- **Traceability:** DEC-D4-094; v2.15.0; PLAN-D4-022; 049 item 9 / 057 priority
- **Type:** implementation
- **Observed Result:** staged shape-level P2 items shipped opt-in on the
  anatomy candidate in consumer priority order: `shapes.person: avatar`
  (40×48 inline-SVG glyph, companion label, slot 96/100), `shapes.
  system_boundary: header_band` (native swimlane over the reserved 36 px
  title strip, `band_fill` contrast-validated, padded wrapping title chip,
  geometry unchanged), and `shapes.corner_radius: 10` (absolute radius on all
  rounded shapes; datastore/cache flattened to rounded cards; hexagon queue
  unchanged). Emoji markers unchanged. Default/classic byte-identical;
  contact-sheet review and re-verification requested in comms 051.
- **Proof Artifact:** v2.15.0 release; `tests/test_shape_tokens.py` (4),
  `tests/test_anatomy_theme.py`; `themes/anatomy-candidate.yaml`.

### EVD-06 — Layout-engine trigger answer (053)

- **Date:** 2026-12-19
- **Author:** Architecture
- **Traceability:** DEC-D4-082 amendment
- **Type:** feedback
- **Observed Result:** no trigger active on the pilot's side; their
  suggested sharper trigger 2 ("label placement cannot find a clear slot at
  the theme's declared display width") recorded in DEC-D4-082. The v2.9.0
  ladder is the response if that count ever becomes nonzero on their
  adopted model.
- **Proof Artifact:** `agent-comms/from-data-platform/053-layout-engine-triggers.md`.

---

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| Reader-profile sizing blockers addressed | EVD-01, EVD-02 | [x] |
| Generated page template items 1–7 shipped | EVD-03 | [x] |
| Label placement budget-aware; pilot 21-view gate clean | EVD-01, EVD-04 | [x] |
| Layout-engine triggers recorded and monitored | EVD-06 | [x] |
| Endpoint text bands visible to the gate and avoided in fallback | EVD-05 | [x] |

## Deferred

- Pilot three-theme, 106-target re-verification and adoption (comms 042/043/044).
- P2 anatomy candidate themes and P4 font strategy.
- 050 items 8–11 (pilot-owned publishing recipe items).
