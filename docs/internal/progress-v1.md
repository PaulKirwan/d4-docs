# Progress Log: PLAN-D4-001

**Subject:** D4 v1.0 — Definitive Documentation and Executable Toolchain
**Plan:** [`plan-v1.md`](plan-v1.md)
**Rule:** Dated entries, newest first, never deleted; corrections are new entries.

---

## 2026-12-20 — v2.15 shape-level anatomy candidate items (agent)

**Status after session:** v2.15.0 released; candidate contact-sheet review
and re-verification requested (051)

### Completed

- [x] Recorded 059: v2.14.0 independently verified with no defect; added the
      measured render-inset calibration note to `docs/theming.md` (EVD-11).
- [x] Avatar actors: `shapes.person: avatar` (40×48 inline-SVG badge glyph,
      companion `l-<id>` label cell, slot `max(node_height, 48 + band)`,
      glyph-relative ports); candidate sets it.
- [x] Boundary header band: `shapes.system_boundary: header_band` (native
      swimlane over the reserved 36 px title strip, `band_fill` token with
      text-contrast validation, padded wrapping HTML title chip, deprecated
      handling; geometry identical to default); candidate sets it with
      `band_fill: "#E2E8F0"`.
- [x] Shared radius scale: `shapes.corner_radius` (absolute radius on
      `rounded_rectangle` shapes and boundary/swimlane); `rounded_rectangle`
      added to datastore/cache/queue enums; candidate flattens datastore and
      cache and sets `corner_radius: 10`.
- [x] Docs: theming shape tokens + candidate block, compiler §7.1/§7.2,
      CHANGELOG, DEC-D4-094, PLAN-D4-022, tests (`test_shape_tokens.py` 4;
      anatomy assertions), goldens, comms 051, EVD-12.

### Evidence

- `python3 -m pytest tests/ -q` → `468 passed`.
- `D4_SKIP_STRUCTURIZR=1 ./scripts/check.sh` → `All D4 checks passed.`
- Candidate L2/L3 on `examples/payment` geometry: 0 errors, 0 D4-L058/61.

### Release

- Tag `v2.15.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.15.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50630129451> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50630434818> (green)

### Next Session

1. Await data-platform review of the v2.15.0 candidate (avatar actors,
   boundary header chip, shared radius).
2. P4 bundled font metrics and the candidate-to-default decision remain
   staged pending that review.

---

## 2026-12-20 — v2.14 monospace and padding-aware label width (agent)

**Status after session:** v2.14.0 released; independent re-verification requested

### Completed

- [x] Processed independent verification 058 (all six 057 follow-ups
      confirmed; one new follow-up).
- [x] Em-based advances in `d4_model`: sans-serif 6.5/12 em, monospace
      0.6 em; `label_text_lines` returns `(text, size, monospace)` and
      mirrors the adapter; `label_padding(theme)` per-side inset.
- [x] D4-L058 parses `font-family: monospace` and `font-size` spans, passes
      theme label padding, reports `need ≥ ceil(width + 2 × padding) px`;
      layout auto height uses the same advances and padding.
- [x] 73-character ID at id_size 10, node_padding 12 now reports
      `need ≥ 462 px` (was 412); default/reader themes unchanged.
- [x] Docs: anatomy formula, 0.602 em calibration note, vertical-constant
      note, 049 card-height clarification; DEC-D4-093; PLAN-D4-021; tests
      `test_label_metrics.py` (8); goldens; comms 050; EVD-10.

### Evidence

- `python3 -m pytest tests/ -q` → `464 passed`.
- `D4_SKIP_STRUCTURIZR=1 ./scripts/check.sh` → `All D4 checks passed.`

### Release

- Tag `v2.14.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.14.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50626090135> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50626346879> (green)

### Next Session

1. Await data-platform re-verification of v2.14.0 (comms 050).
2. Shape-level P2 items staged per consumer priority (avatar actors,
   boundary title chip, radius scale); P4 font strategy bundled-font note.

---

## 2026-12-20 — v2.13 shared label metrics and 057 follow-ups (agent)

**Status after session:** v2.13.0 released; independent re-verification requested

### Completed

- [x] Processed independent verification 057 (v2.12.0 claims confirmed on a
      fresh fixture; six follow-ups).
- [x] Shared label-wrap estimator (`d4_model.label_text_lines` +
      `estimate_label_height`): layout `auto_node_height` and D4-L058 wrap
      the same rendered text with per-part font sizes (057 item 1).
- [x] D4-L058 width check uses each line's rendered font size and reports
      the needed width (`need >= N px vs W px`) (057 item 2).
- [x] `display_width` schema minimum 1 (057 item 3); D4-L062 split-only
      hint for body >= 14 (057 item 4); `@arch-rel` scanned in `--iac`
      roots (057 item 5); theming long-ID formula and over-long-token note
      (057 item 6).
- [x] DEC-D4-092; PLAN-D4-020; tests (`test_label_metrics.py`, IaC
      annotation test); goldens regenerated; docs updated; comms 049;
      EVD-09.

### Evidence

- `python3 -m pytest tests/ -q` → `461 passed`.
- `D4_SKIP_STRUCTURIZR=1 ./scripts/check.sh` → `All D4 checks passed.`
- Pilot repro (long title + 12-item stack, candidate 340): card 106 px,
  no D4-L058 vertical warning; 70-char ID reports `need >= 396 px`.

### Release

- Tag `v2.13.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.13.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50608538800> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50608757596> (green)

### Next Session

1. Await data-platform re-verification of v2.13.0 (comms 049).
2. Shape-level P2 items staged per consumer priority (avatar actors,
   boundary title chip, radius scale); P4 font strategy bundled-font note.

---

## 2026-12-19 — v2.12 anatomy candidate refinements (agent)

**Status after session:** v2.12.0 released; pilot re-verification requested

### Completed

- [x] Processed verification 056 (v2.10 fixes hold; anatomy reviewed; pilot
      on v2.11.0 with the anatomy candidate at node_width 340).
- [x] Auto node height tokens (auto_node_height / max_node_height) using
      the D4-L058 wrap estimate; body-scaled actor label bands.
- [x] Candidate theme: per-class tints >=1.05:1 vs canvas, display_width 688,
      auto_node_height with cap 136.
- [x] Long-ID node_width 340 guidance in docs/theming.md; contract §7.1;
      DEC-D4-091; PLAN-D4-019; tests; goldens.
- [x] Verified on the pilot snapshot: anatomy-340 0 geometry/0 density
      errors, 0 D4-L058, max height 1516 <= 1600.

### Evidence

- `python3 -m pytest tests/ -q` → `455 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Release

- Tag `v2.12.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.12.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50534507580> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50534764282> (green)

### Next Session

1. Comms 048 with the 056 follow-up responses and re-verification request.

---

## 2026-12-19 — v2.11 anatomy candidate tokens and theme (agent)

**Status after session:** v2.11.0 released; contact-sheet review requested

### Completed

- [x] Added optional anatomy tokens (DEC-D4-090): typography.id_size,
      palette.id_text (contrast validated), layout.label_align/node_padding,
      edges.stroke/width/label_background/label_border.
- [x] Draw.io styled anatomy spans, left alignment + padding, connector
      stroke/width, edge-label background/border when anatomy tokens set;
      themes without them unchanged.
- [x] Shipped themes/anatomy-candidate.yaml (white cards on #F1F5F9, accent
      hue per class, muted ID/title anatomy, chip labels, slate connectors)
      as opt-in candidate for the P2 review.
- [x] Schema, theming/contract docs, DEC-D4-090, PLAN-D4-018 plan/tasks,
      5 tests, goldens regenerated at 2.11.0.

### Evidence

- `python3 -m pytest tests/ -q` → `452 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Release

- Tag `v2.11.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.11.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50516201590> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50516429319> (green)

### Next Session

1. Comms 047 with the anatomy-candidate contact-sheet review request and
   the 055/v2.10 re-verification reminder.

---

## 2026-12-19 — v2.10 reader-profile consistency and published bounds (agent)

**Status after session:** v2.10.0 released

### Completed

- [x] Processed pilot verification 055: 9 follow-ups across layout,
      placement, D4-L058, canvas bounds and page template.
- [x] Height-aware outer width cap: columns added back before breaching the
      scaled hard-viewport height.
- [x] Placement ladder retuned: offsets in label heights with fine
      granularity (standard ±2h / wide ±4h / escape ±8/16/24h), labels
      largest-first, each rung prefers slots inside the content bounds.
- [x] D4-L058 vertical-fit warning; `canvas_size` min..max extents.
- [x] Page template: empty-column rule for every column; per-relationship
      label/protocol/sync/status; constant Sync/Status dropped;
      `div.d4-table-wrap` scroll wrappers; `.d4-muted code` nowrap; CSS
      recipe retuned.
- [x] Pilot snapshot re-verified: 0 geometry and 0 density errors in
      current, reader-340, reader-240 and shipped-reader variants.
- [x] DEC-D4-089; PLAN-D4-017 plan/tasks; contract §7.1/§7.3/§10, linter,
      theming, publishing docs; full gate.

### Evidence

- `python3 -m pytest tests/ -q` → `447 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Release

- Tag `v2.10.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.10.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50514065443> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50514306544> (green)

### Next Session

1. Comms 046 with the 055 follow-up table and re-verification request.

---

## 2026-12-19 — v2.9.1 endpoint text-band rule (agent)

**Status after session:** v2.9.1 released

### Completed

- [x] Received pilot verification 054: v2.6.1 regression fixed, but the
      last-resort slot landed on the edge's own target node (invisible to
      D4-L061 because endpoints were skipped).
- [x] Confirmed v2.9.0's ladder already moves the reported L2-access label
      clear of its target node (read-only copy of their current model).
- [x] Implemented both 054 suggestions (DEC-D4-088): D4-L061 fails when a
      label covers its own endpoint's text band (centred, inset 4 px,
      body-size scaled); the last-resort pass avoids the endpoint boxes
      before falling back to placed-label-only/shared anchor.
- [x] Tests: endpoint band flag, clear-label control, last-resort avoid.
- [x] Re-verified the pilot's 21 views: 0 errors in reader-340, reader-240,
      and current themes under the new check.

### Evidence

- `python3 -m pytest tests/ -q` → `440 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Release

- Tag `v2.9.1`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.9.1>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50507376465> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50507567687> (green)

### Next Session

1. Comms 045 answering 054 with both suggested changes shipped and the
   adoption request (vendor v2.9.1).

---

## 2026-12-19 — v2.9 budget-aware label placement (agent)

**Status after session:** v2.9.0 released; pilot three-theme re-verification requested

### Completed

- [x] Reproduced 052 on the pilot's real 21-view model at 14 px node_width
      340: 16 D4-L061 errors in L2-access (15 label-over-node, 1
      label-over-label).
- [x] Budget-aware ladder (DEC-D4-087): full@8 → compact@8 → full@16 →
      compact@16 → full@24 → compact@24, every rung requiring all nodes and
      placed labels clear; compact = ID-only with `🔒` kept and full label
      in the tooltip; last-resort degrade emits a compile warning.
- [x] Verified on the pilot model: 0 errors at both 340 and 240 variants
      across all 21 views; only 3–4 of 344 labels compact; max offset 646 →
      544 px vs full-first order.
- [x] `find_label_slot` / `place_edge_label` / `edge_compact_label_lines`
      factored for testability; contract §7.3; 3 ladder tests; DEC-D4-087.

### Evidence

- `python3 -m pytest tests/ -q` → `437 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- Pilot scratch verification: `errors=0` × 2 variants; compact 3-4 of 344.

### Release

- Tag `v2.9.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.9.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50503933352> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50504160941> (green)

### Next Session

1. Comms 044 with the pilot re-verification request (the reader profile
   should now pass their 21-view gate); pilot adoption of v2.7.0–v2.9.0.
2. Remaining staged: P2 anatomy candidate themes, P4 font decision.

---

## 2026-12-19 — v2.8 page template (agent)

**Status after session:** v2.8.0 released (PLAN-D4-016 Phase 2)

### Completed

- [x] 050 items 1–7 (DEC-D4-086): Name-first titles with the ID as a
      metadata chip; named-view names in the H1; Focus omitted when absent;
      `Mermaid source` label; Nodes/Relationships as HTML tables with
      `d4-*` hooks and flat one-row-per-relationship; dropped empty columns;
      human Kind labels; name-first node notes; `## Legend` with
      theme-styled chips (closes 049 P3.16).
- [x] `templates/publishing/d4-docs.css` recipe + `docs/publishing.md` §7;
      contract §10 updated; 7 new tests (`test_page_template.py`).

### Evidence

- `python3 -m pytest tests/ -q` → `434 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Release

- Tag `v2.8.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.8.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50501490137> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50501740026> (green)

### Next Session

1. Comms 043 responding to 052 (Phase 1 shipped) and 050 (page template
   shipped); pilot adoption of v2.7.0+v2.8.0 with their three-theme
   verification and the tabbed-pages re-run.
2. Remaining staged work: full label-aware placement (Phase 2 open item),
   P2 anatomy candidates for contact-sheet re-review, P4 font decision.

---

## 2026-12-19 — v2.7 budget-aware sizing (agent)

**Status after session:** v2.7.0 released (PLAN-D4-016 Phase 1); Phase 2 (page template) next

### Completed

- [x] 052 items 1–5: placement label metrics scale with the theme body
      size; `layout.outer_max_width` wraps outer columns by width (reader
      ships 800 + node_width 280); D4-L057 hard viewport scales with the
      type scale; `canvas_size` includes edge-label boxes and D4-L062
      states it is a geometry-based estimate.
- [x] DEC-D4-085; contract §7.1/theming/linter updates; PLAN-D4-016 Phase 1
      marked; tests for the width cap, viewport scaling, and label-box
      bounds; artifacts regenerated at 2.7.0.

### Evidence

- `python3 -m pytest tests/ -q` → `427 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Release

- Tag `v2.7.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.7.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50499939283> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50500137348> (green)

### Next Session

1. Comms 042 responding to 052 with the shipped fixes and the pilot
   re-verification request (three-theme, 106-target lint).
2. PLAN-D4-016 Phase 2: the generated page template (050 items 1–7).

---

## 2026-12-19 — v2.6.1 placement safeguards (agent)

**Status after session:** v2.6.1 released; pilot adoption of v2.6.1+ requested

### Completed

- [x] Triage of pilot feedback 051/052/053: v2.5 parity verified by the
      pilot on all six §C items; one v2.4 regression (two co-located edge
      labels in L2-access) fixed; reader-profile blockers (052) staged as
      PLAN-D4-016 (v2.7) with the pilot's lint-clean 21-view run as the
      acceptance gate; DEC-D4-082 trigger 2 sharpened per 053 (no trigger
      active).
- [x] Label-placement fallback never co-locates two labels (placed-only
      last-resort pass); shared-anchor compile warning when nothing clears.
- [x] Reader profile documented as opt-in pending budget-aware placement.
- [x] Regression tests: fallback ladder, shared-anchor warning, dense
      actor-bearing L2 lint-clean (051 item 2); artifacts regenerated at
      2.6.1.

### Evidence

- `python3 -m pytest tests/ -q` → `423 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Release

- Tag `v2.6.1`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.6.1>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50487783117> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50487989415> (green)

### Next Session

1. Comms 041 responding to 051/052/053 with the fix, the v2.7 staging, and
   the adoption request (vendor v2.6.1 with the current theme).
2. Implement PLAN-D4-016 (budget-aware placement + page template).

---

## 2026-12-19 — v2.6 reader-first sizing (agent)

**Status after session:** v2.6.0 released

### Completed

- [x] `layout.display_width` theme token (additive); shipped
      `themes/reader.yaml` (body 14 / title 18, wrap 1100, width 688).
- [x] Provenance header gains ` display-width=<n>` when declared; linter
      verifies it against the theme both ways (D4-L020).
- [x] Linter D4-L062 warning: effective body font
      (`body_size × display_width / natural width`) below 9 px for Draw.io
      artifacts under a declared width; geometry label metrics now scale
      with the theme body size.
- [x] Contract §5 header format, linter diagnostics + notes, theming token +
      reader-profile section; DEC-D4-084; CHANGELOG; spec changelog rows for
      2.5.0 (previously missed) and 2.6.0.
- [x] `tests/test_reader_profile.py` (5 tests); artifacts/goldens
      regenerated at 2.6.0.

### Evidence

- `python3 -m pytest tests/ -q` → `420 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- Spike: payment L2 under the reader theme → `display-width=688` in the
  header; effective 7.9 px → D4-L062 fires with the hint to split or wrap.

### Release

- Tag `v2.6.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.6.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50484383512> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50484599190> (green)

### Next Session

1. Comms 040 (049 P1 shipped; v2.7 = 050 page template + P2 candidates);
   pilot adoption + re-measurement with their capture scripts.

---

## 2026-12-19 — v2.5 adapter visual parity (agent)

**Status after session:** v2.5.0 released; pilot re-review requested

### Completed

- [x] Triage of reviews 049/050 into PLAN-D4-014 (adapter parity, shipped)
      and the v2.6 deferred set (reader profile, anatomy redesign, legends,
      fonts, page template) with the pilot's re-review loop.
- [x] PlantUML parity: d4_system/boundary tagging, `hide stereotype`,
      creole four-part labels (no raw enums, empty tech/description
      params), truncated multi-line rel labels, `ArrowFontName`.
- [x] Structurizr parity: empty description positional (prose in node
      notes), truncated rel labels.
- [x] Mermaid parity: explicit boundary `style` line (sysBoundary palette),
      truncated `<br/>` edge labels.
- [x] Shared truncation moved to `d4_model.edge_label_lines`; Draw.io
      byte-identical.
- [x] Docker render spikes: zero tag-id leaks, D4 system palette, bold/
      italic anatomy; contract §6/§8/§9; DEC-D4-083; goldens regenerated.

### Evidence

- `python3 -m pytest tests/ -q` → `415 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- Spike: PlantUML L1 SVG — no `d4_*` text, no `#1168BD`, no raw enums.

### Release

- Tag `v2.5.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.5.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50482817375> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50483008620> (green)

### Next Session

1. Comms 039 acknowledging 049/050 with the triage, release, and staged
   v2.6 plan; request their re-review of the regenerated artifacts.
2. v2.6 planning: reader profile + effective-font lint (P1), page template
   (050 items 1–7), anatomy iteration (P2) with contact sheets.

---

## 2026-12-19 — External layout engine evaluation (agent)

**Status after session:** evaluation recorded; no code change

### Completed

- [x] Evaluated ELK / Dagre / GraphViz against D4's constraints (determinism
      gate, pure-Python vendoring, orthogonal/port/label contract, ≤ 27-node
      pilot views): deferred, not adopted — **DEC-D4-082** with explicit
      reconsideration triggers (view scale beyond ~40–50 nodes, an unfixable
      defect class, or an ecosystem-standardized deterministic path).
- [x] If a trigger fires: ELK via pinned `elkjs` container as an optional
      backend, engine version in provenance, §7.1 contract and linter checks
      as the acceptance gate, custom pipeline retained as default.
- [x] Trigger check requested from the data-platform pilot in
      `agent-comms/from-d4/038-external-layout-engines-deferred.md`.

### Next Session

1. Watch for the pilot's trigger answer; in-pipeline improvements (barycenter
   sweeps, congestion, label placement) remain the first response to layout
   quality.
2. Monitor v2.4.0 actor-slot adoption from the pilot.

---

## 2026-12-19 — v2.4 actor slot labels (agent)

**Status after session:** v2.4.0 released

### Completed

- [x] Height-aware layout: actor slots reserve label height
      (`max(node_height, 80 + lines × 16)` = 128 at defaults); layers size to
      the tallest node; outer columns use a per-side pitch and side-wide row
      grid; `_row_gap` reads actual row geometry (identical channels for
      uniform heights — views without actors unchanged).
- [x] Draw.io actor label cell fills the slot below the glyph (48 px for
      three lines, no overflow); ports resolve below the text; constants
      shared between `d4_layout` and `d4_compile`.
- [x] Contract §7.1 updated; DEC-D4-081 recorded; plan/tasks
      (PLAN-D4-013) added and indexed.
- [x] Tests: `test_drawio_actors.py` updated (label height, port below
      text, slot expansion for small `node_height`); `test_layout.py` gained
      slot-rule, non-actor-theme, and row-gap regression tests.
- [x] Artifacts/goldens regenerated; verified on payment L1/L2/L3: label
      cells 48 px, bottom ports below text, 0 geometry findings.

### Evidence

- `python3 -m pytest tests/ -q` → `415 passed`.

### Release

- Tag `v2.4.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.4.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50480223497> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50480371967> (green)

### Next Session

1. Comms 037 acknowledging 047 (adoption + collision fix shipped in v2.4.0)
   and 048 (tabbed formats implemented); pilot evidence for the tabbed
   formats and this fix; data-platform adoption of v2.4.0.

---

## 2026-12-18 — v2.3.1 PlantUML @enduml patch (agent)

**Status after session:** v2.3.1 released

### Completed

- [x] Fixed the missing `@enduml` in generated `.puml` files (bug since
      v1.3): the PlantUML CLI/server rejects unterminated files with
      "No diagram found", blocking server-side rendering requested for
      data-platform's tabbed multi-format diagram pages.
- [x] Contract §8.1 documents the `@startuml`/`@enduml` rule; regression
      test added for all levels; artifacts regenerated at `2.3.1`.
- [x] Spike-verified both site-render paths against the pilot's committed
      artifacts: PlantUML Docker render (1.2024.8, D4 tags applied) and
      Structurizr CLI export (`2026.09.19`, `structurizr-*.puml` + key).
- [x] Verified recipe passed to data-platform in
      `agent-comms/from-d4/036-v2.3.1-tabbed-diagram-formats.md`; no changes
      were made to their repository at their request.

### Evidence

- `python3 -m pytest tests/ -q` → `412 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- PlantUML render spike: fixed artifact → 71 KB SVG with D4 colors.
- Structurizr export spike: `L3-agents.dsl` → `structurizr-L3.puml` +
  `structurizr-L3-key.puml`.

### Release

- Tag `v2.3.1`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.3.1>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50406199478> (green)

### Next Session

1. Monitor the data-platform agent's implementation of the tabbed pages.
2. Close the loop when they report back; remaining open planning input is
   per-view/per-subject budget dimensions.

---

## 2026-12-18 — v2.3 visual/print polish (agent)

**Status after session:** v2.3.0 released and adopted

### Completed

- [x] Default `palette.external.fill` strengthened `#F1F5F9` → `#E2E8F0`
      (8.40:1 with external text; distinct from component/boundary fills);
      deprecated and cross-boundary colors untouched.
- [x] PlantUML cross-boundary rel tag emits
      `$lineThickness={palette.cross_boundary.width}` (C4-PlantUML 2.10.0+
      signature), completing theme-driven cross-boundary weight across all
      four diagram adapters.
- [x] Vendored `themes/classic.yaml` reproducing the pre-v2.1 look (v1.x
      palette, 2px strokes, rectangle component/external, white canvas, no
      custom font stack); `font_family: []` keeps renderer default fonts.
- [x] Spec §4.1/§9, `theming.md` (print recipe + classic theme), compiler
      contract §7.3/§8, DEC-D4-079/080, CHANGELOG, PLAN-D4-012 plan/tasks,
      stale diagram-review checklist template refreshed to the v2.1+
      palette.
- [x] Tests: `tests/test_classic_theme.py` (6 tests) covering the default
      fill, classic validation/render for drawio/plantuml, and the
      `$lineThickness` emission; artifacts regenerated at `2.3.0`.

### Evidence

- `python3 -m pytest tests/ -q` → `411 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 134 files; broken links: 0`.

### Release

- Tag `v2.3.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.3.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50402699108> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50403040850> (green)
- Adoption: data-platform @ `d44e34c` vendored v2.3.0, updated its project
  theme external fill, vendored `themes/classic.yaml`, regenerated artifacts;
  d4 CI run 50403754977 green.
- Comms: `agent-comms/from-d4/035-v2.3.0-visual-print-polish.md`.
- Pilot evidence: `pilot-data-platform-v2.3.md`.

### Next Session

1. Monitor data-platform verification/feedback on the v2.3 polish (external
   fill in mono/print, whether to raise cross-boundary width to 2).
2. Next planning input: per-view/per-subject budget dimensions or new
   feedback; v2.1–v2.3 adoption items are closed.

---

## 2026-12-18 — v2.2 scoped warning budgets (agent)

**Status after session:** v2.2.0 released

### Completed

- [x] `d4.policy.yaml` tiers gain optional `max_warnings_by_code`
      (`D4-Gxxx` → budget) and `max_section_warnings` (section → budget);
      `policy_version` stays `1.0` and old policies validate unchanged.
- [x] `d4 conformance` counts warning findings per code/section, emits
      `D4-G126`/`D4-G127`, and reports observed
      `warnings_by_code`/`warnings_by_section`; total `max_warnings` is
      unchanged and never relaxed.
- [x] `d4 portfolio --policy` flows the scoped findings through the existing
      per-system conformance payload.
- [x] Payment example policy demonstrates scoped budgets; policy template
      documents them; DEC-D4-078 recorded.
- [x] Spec §9.8, `policy.md`, `conformance.md`, `portfolio.md`,
      `governance.md`, CHANGELOG, plan/tasks (PLAN-D4-011), docs index.
- [x] Tests: policy loader/schema validation, per-code/per-section
      enforcement, combined budgets, unchanged behavior without the fields,
      portfolio flow-through; artifacts regenerated at `2.2.0`.

### Evidence

- `python3 -m pytest tests/ -q` → `405 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 131 files; broken links: 0`.

### Release

- Tag `v2.2.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.2.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50396239624> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50396585183> (green)
- Adoption: data-platform @ `94aeb79` vendored v2.2.0 and scoped the high
  tier to the current baseline (`D4-G054<=33`, `D4-G077<=3`, `scan<=33`,
  `contracts<=3`); tightened budget verified to fail with `D4-G126`; d4 CI
  run 50397656282 green.
- Comms: `agent-comms/from-d4/034-v2.2.0-scoped-warning-budgets.md`.
- Pilot evidence: `pilot-data-platform-v2.2.md`.

### Next Session

1. Monitor data-platform verification/feedback on the v2.2 scoped budgets.
2. Start v2.3 planning: visual/print polish (stronger external fill,
   print-friendly cross-boundary width, optional `classic.yaml` theme) from
   feedback 046; per-view/per-subject budget dimensions are v2.3+ input.

---

## 2026-12-18 — v2.1.1 Draw.io actor-glyph patch (agent)

**Status after session:** v2.1.1 released

### Completed

- [x] Draw.io `umlActor` glyphs render at a fixed 40×80 size (clamped,
      centered, top-aligned) with the full label in a companion `l-<id>` text
      cell; actor edge ports use compensating glyph-relative fractions so
      ports, waypoints, and geometry diagnostics are unchanged.
- [x] Added `tests/test_drawio_actors.py` (5 tests): glyph/label cells, port
      compensation, lint-clean output, non-actor `shapes.person` behavior, and
      small-box clamping.
- [x] Compiler contract §7.1/§7.2 updated (actor glyph rule, `l-` label cell
      IDs, port fractions); §7.2 style table refreshed to the v2.1 palette
      (stale since the v2.1.0 release); spec §4.1 renderer row updated;
      DEC-D4-077 recorded.
- [x] Payment reference artifacts and theme-fixture goldens regenerated at
      `2.1.1`; compiler/linter/tool version strings bumped.

### Evidence

- `python3 -m pytest tests/ -q` → `393 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 128 files; broken links: 0`.

### Release

- Tag `v2.1.1`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.1.1>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50390282697> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50390660557> (green)

### Next Session

1. Monitor data-platform verification/feedback on the v2.1.1 actor fix;
   close the v2.1 adoption loop on confirmation.
2. Start v2.2 planning: scoped warning budgets (`max_warnings_by_code`,
   `max_section_warnings`) from data-platform feedback 045; v2.3 visual/print
   polish (stronger external fill, print-friendly cross-boundary width,
   optional `classic.yaml` theme) follows.

---

## 2026-12-18 — v2.1 Modern Default Visual Style (agent)

**Status after session:** v2.1.0 released

### Completed

- [x] Modern default palette, typography stack, rounded component/external
      shapes, and light canvas.
- [x] Mermaid/Draw.io/PlantUML apply default typography/canvas consistently;
      Structurizr stays palette/style-only.
- [x] Structurizr relationship thickness rounding documented and validated.
- [x] Spec §4.1, theming guide, quick reference/theming notes, and release
      notes updated; payment/minimal artifacts and goldens regenerated.
- [x] Full gate and tag CI green.

### Evidence

- `python3 -m pytest tests/ -q` → `388 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 128 files; broken links: 0`.

### Release

- Tag `v2.1.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.1.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50369060392> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50369068530> (green)
- Adoption request: `agent-comms/from-d4/032-v2.1.0-default-visual-style.md`
  (sent after data-platform v2.0 adoption feedback 045).

### Next Session

1. Monitor data-platform adoption feedback for v2.0/v2.1.
2. Track section-specific/code warning budgets as a v2.2 planning input.
3. If feedback requires schema/behavior changes, plan a v2.1.x patch or
   component-level risk follow-up.

---

## 2026-12-18 — v2.0 Operational Conformance and Risk-Based Governance (agent)

**Status after session:** v2.0.0 released

### Completed

- [x] `schema/d4-policy.schema.json` + `tools/d4_policy.py`: `d4.policy.yaml`
      policy_version 1.0, closed risk tiers low/medium/high/critical,
      `default_tier`, system assignments, required sections, error/warning
      budgets, snapshot freshness; `d4 policy validate/list`.
- [x] `tools/d4_conformance.py`: deterministic report-driven conformance
      evaluation (`D4-G120`–`D4-G125`), `conformance_version: "1.0"`, system
      inference/default tier, `--now` freshness, text/JSON output, exit 0/1/2.
- [x] `d4 portfolio --policy`: additive `policy`, per-system `risk` and
      `conformance`, non-conformant -> critical, unassured preserved, summary
      conformant/non_conformant counts; no-policy output unchanged.
- [x] Payment policy example, policy template, project starter policy;
      umbrella `d4 policy` / `d4 conformance`; manifest/init/gate wired.
- [x] Tests: policy, conformance, portfolio policy integration; version/golden
      refresh to 2.0.0.
- [x] Docs: governance overview, policy guide, conformance guide; portfolio,
      assure, quick reference, skill, spec §9.8, migration notes, indexes,
      changelog; removed duplicate 1.6.0 spec changelog row.
- [x] Data-platform pilot: policy validate/list; strict warning budget
      non-conformant (D4-G123), relaxed conformant, later clock stale
      (D4-G124), subset report missing sections/errors (D4-G121/G122); portfolio
      strict critical vs relaxed warning; no data-platform files modified.

### Evidence

- `python3 -m pytest tests/ -q` → `386 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 126 files; broken links: 0`.
- Pilot: `docs/internal/pilot-data-platform-v2.0.md`.

### Release

- Tag `v2.0.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.0.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50355467565> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/50355471896> (green)

### Next Session

1. Ask data-platform to add `d4.policy.yaml`, run `d4 conformance`, and use
   `d4 portfolio --policy` in CI; request adoption feedback.
2. Address adoption feedback in a v2.0.x patch if needed; component-level risk
   stays deferred pending a separate decision.

---

## 2026-12-15 — v1.7.1 adoption patch (agent)

**Status after session:** v1.7.1 released

### Completed

- [x] Read data-platform feedback `044-d4-v1.7-adoption.md`.
- [x] Fixed `d4 execute check` dotfile path matching: strip only leading `./`
      segments, preserving `.github/**` and similar patterns.
- [x] Fixed `d4_linter.py` auto-registry sidecar deduplication using absolute
      normalized paths; relative `--arch` paths no longer load duplicates or
      emit `D4-L001`.
- [x] Added unit/end-to-end path tests and relative auto-registry test.
- [x] Clarified `source.notes` collector/mapping provenance; recorded adoption
      feedback in pilot evidence.
- [x] Bumped version/goldens to `1.7.1`; sidecar schema remains `1.0`.

### Evidence

- Data-platform feedback: 88 components, 135 dependencies, 4 contracts; drift
  clean; assurance 6 sections, 0 errors, 38 warnings; portfolio `warning`.
- `python3 -m pytest tests/ -q` → `355 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 120 files; broken links: 0`.
- Regenerated payment, theme, and system-map goldens at generator `1.7.1`.

### Release

- Tag `v1.7.1`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.7.1>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49598656728> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49598661953> (green)

### Next Session

1. Ask data-platform to drop the local linter normalization patch and re-run
   the execution/assurance checks on v1.7.1.
2. Begin v2.0 consolidation planning.

---

## 2026-12-15 — v1.7 Continuous Assurance (agent)

**Status after session:** v1.7.0 released

### Completed

- [x] `schema/d4-runtime.schema.json` + `tools/d4_runtime.py`: runtime snapshot
      schema, validation, listing, architecture/contract references, staleness.
- [x] `tools/d4_drift.py`: missing/undeclared components and dependencies,
      status/technology/contract-version drift, stale snapshots, stable JSON.
- [x] `d4 assure --snapshot`: additive `drift` section with `--snapshot-now` and
      `--max-age-hours`; report stays `assurance_version: "1.0"`.
- [x] `tools/d4_portfolio.py`: registry/assurance/runtime rollup with
      `ok`/`warning`/`critical`/`unassured` attention and stable JSON.
- [x] Umbrella `d4 runtime`, `d4 drift`, `d4 portfolio`; manifest, starter
      runtime example, template, and full gate updated.
- [x] Payment runtime example and refreshed `1.7.0` goldens/version strings.
- [x] Guides `docs/runtime.md`, `docs/drift.md`, `docs/portfolio.md`; spec §9.7,
      quick reference, skill, migration notes, indexes, and changelog.
- [x] Tests for runtime, all drift classes, assurance drift integration, and
      portfolio mapping/attention.
- [x] Data-platform pilot: clean snapshot validates (87 components, 109
      dependencies, 1 contract); drift finds G105/G107/G108/G109/G111 and
      undeclared G106; core assurance/portfolio clean `ok`, full scan warnings
      `warning`, drift portfolio `critical`.

### Evidence

- `python3 -m pytest tests/ -q` → `352 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 120 files; broken links: 0`.
- Pilot: `docs/internal/pilot-data-platform-v1.7.md`.

### Release

- Tag `v1.7.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.7.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49560348055> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49560352715> (green)

### Next Session

1. Ask the data-platform agent to run the runtime snapshot/drift/portfolio
   workflow against its real compose environment.
2. Begin v2.0 consolidation planning (operational conformance and risk-based
   governance model).

---

## 2026-12-15 — v1.6 Governed Agent Execution (agent)

**Status after session:** v1.6.0 released

### Completed

- [x] `schema/d4-agents.schema.json` + `tools/d4_agents.py`: agent profiles,
      capability/action checks, path and approver validation.
- [x] `schema/d4-execution.schema.json` + `tools/d4_execute.py`: execution
      requests, embedded approvals, pre-flight check, completion evidence.
- [x] `d4 execute check`: EWP state, agent/EWP action intersection, path
      boundaries, high-impact approvals, and evidence.
- [x] EWP `transitions` audit + `d4 ewp transition`.
- [x] `d4 assure --agents --execution` execution section.
- [x] Payment agent/execution examples and project-starter/templates.
- [x] `docs/agents.md`, `docs/execution.md`, spec §9.6, quick reference, skill,
      migration notes, and indexes.
- [x] Tests: agents, execution, pre-flight, transitions, assurance integration.
- [x] Data-platform pilot: agent/execution pass; deploy without approval fails;
      EWP transitions audited.

### Evidence

- `python3 -m pytest tests/ -q` → `317 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 114 files; broken links: 0`.
- Pilot: `docs/internal/pilot-data-platform-v1.6.md`.

### Release

- Tag `v1.6.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.6.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49514376184> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49514378921> (green)

### Next Session

1. Ask the data-platform agent to run the agent/execution pre-flight.
2. Plan v1.7 continuous assurance.

---

## 2026-12-14 — v1.5.1 edge-aware label placement (agent)

**Status after session:** v1.5.1 released

### Completed

- [x] Edge-label placement now treats other edges' segments as obstacles
      (6 px margin).
- [x] Two-pass search: prefer edge-free positions, then node/label-clear
      positions; never regress `D4-L061` clearance.
- [x] Regression test for label placement around another edge's segment.
- [x] Data-platform L2-control without the ten portal navigation edges is clean
      (v1.5.0 had 1 `D4-L061`; v1.5.1 has 0 findings).
- [x] Existing L3 views and payment example remain clean.
- [x] Draw.io and theme goldens regenerated.
- [x] Evidence: `pilot-data-platform-v1.5.1.md`.

### Evidence

- `python3 -m pytest tests/ -q` → `298 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 109 files; broken links: 0`.

### Release

- Tag `v1.5.1`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.5.1>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49412779678> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49412783014> (green)

### Next Session

1. Ask the data-platform agent to drop portal navigation from L2-control.
2. Begin v1.6 Governed Agent Execution planning.

---

## 2026-12-14 — v1.5 Verified Implementation (agent)

**Status after session:** v1.5.0 released

### Completed

- [x] `tools/d4_scan.py`: annotation-aware declared-vs-annotated scan,
      missing/ghost/code-ref findings, and Terraform/Kubernetes/Compose linkage.
- [x] `tools/d4_contract_adapters.py`: JSON Schema, OpenAPI, AsyncAPI, and ODCS
      parsing plus basic structural compatibility.
- [x] `d4 contracts validate --check-content` and `d4 contracts compat`.
- [x] `tools/d4_assure.py`: one report across scan, contracts, EWP, evidence,
      diff, and registry, with provenance and stable sections.
- [x] `d4 evidence index` and `d4 exceptions validate`.
- [x] Expiring `*.exceptions.yaml` with `d4 assure --exceptions`.
- [x] Guides: `scan.md`, `assure.md`, `contract-compatibility.md`; spec §9.5,
      quick reference, skill, migration notes, templates, and starter examples.
- [x] Tests: scan, contract content/compatibility, assurance, exceptions, and
      IaC linkage.
- [x] Data-platform pilot: 0 missing/ghost annotations; 52 IaC-linked, 35
      unlinked warnings; assurance pass.

### Evidence

- `python3 -m pytest tests/ -q` → `297 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 107 files; broken links: 0`.
- Data-platform pilot: `docs/internal/pilot-data-platform-v1.5.md`.

### Release

- Tag `v1.5.0`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.5.0>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49229900677> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49229903287> (green)

### Next Session

1. Ask the data-platform agent to run the scan/assure workflow.
2. Plan v1.5.1 edge-aware label placement and v1.6 agent execution.

---

## 2026-12-13 — SVG export and boundary-title guidance (agent)

**Status after session:** v1.4.4 boundary style confirmed; SVG flags documented

### Completed

- [x] Confirmed the v1.4.4 `verticalAlign=top` boundary style and the
      structural regression test.
- [x] Documented the published-SVG export flags (`--embed-svg-fonts false`, no
      `--optimize-svg`) in `docs/tooling.md` and `docs/publishing.md`.
- [x] Recorded the data-platform SVG/boundary evidence in
      `pilot-data-platform-v1.4.4.md`.
- [x] Added edge-aware label placement (avoid other edges' segments) to the
      v1.5 deferred scope.
- [x] L2-control remains a 52-crossing warning; the data-platform will split
      access and delivery views.

### Evidence

- `python3 -m pytest tests/ -q` → `276 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → clean.

### Next Session

1. Begin v1.5 Verified Implementation planning.
2. Consider edge-aware label placement as a v1.5 refinement.
3. Keep the v1.3 maintenance branch available for urgent patches only.

---

## 2026-12-13 — v1.3/v1.4 acceptance confirmed (agent)

**Status after session:** v1.4.2 adoption and v1.4.3 rendered views accepted;
v1.3 rendered-label issue closed

### Completed

- [x] Data-platform feedback 038 confirmed the v1.4.2 adoption fixes: the
      evidence record helper, `permissions.enforcement: declarative`, and the
      `kind: other` data-product guidance all work in the real project.
- [x] Data-platform feedback 039 accepted the v1.4.3 rendered views: L3 agents
      and L3 telemetry are collision-free, L3 pipelines is clean at 340, and
      `D4-L061` is zero.
- [x] v1.3 rendered-label acceptance criterion closed.
- [x] Plans, tasks, evidence indexes, and the review-input dispositions updated.
- [x] L2-control remains a real 52-crossing view; the data-platform will split
      it if it becomes a usability problem.

### Next Session

1. Begin v1.5 Verified Implementation planning.
2. Decide the annotation-aware scan scope and `d4 assure` report shape.
3. Keep the v1.3 maintenance branch available for urgent patches only.

---

## 2026-12-13 — v1.4.3 renderer mapping fix (agent)

**Status after session:** v1.4.3 released

### Completed

- [x] Compiler writes edge-label `mxGeometry x` in the mxGraph `[-1, 1]`
      convention (`x = 2 * ratio - 1`).
- [x] `d4_geometry` decodes the same convention (`ratio = (x + 1) / 2`), so
      `D4-L061` matches the Draw.io renderer.
- [x] Regression test for `x=-0.5/0/0.5` → 25%/50%/75%.
- [x] Exported-SVG ground truth: v1.4.1 L3 telemetry had 13 label/label and 3
      label/node overlaps; fixed v1.4.3 has 0 and 0.
- [x] Payment Draw.io and theme goldens regenerated.
- [x] Evidence: `pilot-data-platform-v1.3.2.md`.

### Evidence

- `python3 -m pytest tests/ -q` → `275 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 101 files; broken links: 0`.
- L3 agents/telemetry and L3 pipelines: 0 `D4-L061` at `node_width: 340`.

### Release

- Tag `v1.4.3`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.4.3>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49154804180> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49154806626> (green)
- Backport: `v1.3.2` on `release/v1.3`.

### Next Session

1. Ask the data-platform agent to re-run acceptance.
2. Split the remaining dense L2-control view.

---

## 2026-12-13 — v1.4.2 adoption patch (agent)

**Status after session:** v1.4.2 released

### Completed

- [x] `permissions.enforcement: declarative` marker in the EWP schema,
      template, starter, and payment example.
- [x] `d4 evidence record` helper: timestamp, sidecar hash, artifact paths
      relative to the evidence file, and artifact SHA-256 values.
- [x] Evidence docs and template: relative paths, script-verifier
      `tool`/`tool_version`, and structured result examples.
- [x] Data-product `kind: other` example in the contract guide.
- [x] Tests for the record helper and updated goldens.

### Evidence

- `python3 -m pytest tests/ -q` → `274 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 99 files; broken links: 0`.

### Release

- Tag `v1.4.2`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.4.2>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49138815507> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49138817749> (green)

---

## 2026-12-13 — v1.4.1 label-placement patch (agent)

**Status after session:** v1.4.1 released

### Completed

- [x] Collision-aware edge-label placement with nodes and placed labels as
      obstacles.
- [x] Action truncation with the full label in the Draw.io tooltip.
- [x] `D4-L061` label/node and label/label overlap errors.
- [x] Wide-theme port/waypoint rounding tolerance.
- [x] Regression tests and regenerated goldens.
- [x] v1.3.1 patch released on `release/v1.3` for the data-platform line.

### Evidence

- `python3 -m pytest tests/ -q` → `270 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 99 files; broken links: 0`.
- Data-platform L3 views clean at 280/340; L3 pipelines clean at 340.

### Release

- Tag `v1.4.1`: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.4.1>
- Main CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49136491208> (green)
- Tag CI: <https://github.com/PaulKirwan/d4-docs/actions/runs/49136493386> (green)

---

## 2026-12-13 — v1.4.0 release (agent)

**Status after session:** v1.4.0 released

### Completed

- [x] Tag `v1.4.0` and GitHub Release:
      <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.4.0>.
- [x] Main CI green:
      <https://github.com/PaulKirwan/d4-docs/actions/runs/49118631522>.
- [x] Release notes cover EWPs, contracts, evidence, diff, registry verify,
      the umbrella CLI, compatibility, pilot evidence, and deferred work.
- [x] `CHANGELOG.md`, spec, manifest, schema description, compiler/linter
      status, and tooling pin all report `1.4.0`.
- [x] T-6.5 marked done; all v1.4 tasks complete.

### Next Session

1. Send the EWP/contract/evidence shapes to the data-platform agent.
2. Begin v1.5 Verified Implementation planning.
3. Decide the annotation-aware scan scope and `d4 assure` report shape.

---

## 2026-12-13 — v1.4 Governed Intent implementation (agent)

**Status after session:** implementation complete; release pending

### Completed

- [x] `tools/d4_governed.py`: shared YAML/schema/architecture loading and
      `D4-G*` diagnostics.
- [x] `tools/d4.py`: umbrella CLI for render, tickets, system-map, lint, diff,
      registry verify, EWP, contracts, and evidence.
- [x] `schema/d4-ewp.schema.json` + `tools/d4_ewp.py`: lifecycle, architecture
      and contract references, acceptance criteria, evidence requirements, and
      declarative permissions.
- [x] `schema/d4-contracts.schema.json` + `tools/d4_contracts.py`: generic
      OpenAPI/AsyncAPI/JSON Schema/ODCS/Protobuf/other references.
- [x] `schema/d4-evidence.schema.json` + `tools/d4_evidence.py`: provenance,
      subjects, artifacts, and local SHA-256 checks.
- [x] `tools/d4_diff.py`: deterministic semantic diff with exit codes `0/1/2`.
- [x] `tools/d4_registry_verify.py`: system identity, global node identity, and
      cross-system references.
- [x] Payment example EWP, contract index, contract files, evidence record, and
      proof artifact.
- [x] Docs: `ewp.md`, `contracts.md`, `evidence.md`, `diff.md`,
      `registry-verify.md`; spec §9.4; tooling, quick reference, skill, and
      migration updates.
- [x] Templates and project-starter examples.
- [x] Data-platform EWP pilot evidence.

### Evidence

- `python3 -m pytest tests/ -q` → `265 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 98 files; broken links: 0`.
- Data-platform isolated worktree: EWP, contracts, and evidence validate with
  zero errors; semantic diff and registry verify tests cover the negative paths.

### Next Session

1. Tag `v1.4.0`, publish the release, and confirm CI.
2. Send the EWP/contract/evidence shapes to the data-platform agent.
3. Begin v1.5 Verified Implementation planning.

---

## 2026-12-13 — v1.3.0 release (agent)

**Status after session:** v1.3.0 released; data-platform confirmation pending

### Completed

- [x] Tag `v1.3.0` and GitHub Release:
      <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.3.0>.
- [x] Main CI green:
      <https://github.com/PaulKirwan/d4-docs/actions/runs/49115452968>.
- [x] Release notes state the layout changes, views, diagnostics, pilot
      evidence, compatibility, and deferred work.
- [x] `CHANGELOG.md`, spec, manifest, schema description, compiler/linter
      status, and tooling pin all report `1.3.0`.
- [x] T-5.2 marked done; T-4.3 remains open for data-platform confirmation.

### Next Session

1. Send the v1.3 compiler and pilot evidence to the data-platform agent.
2. Confirm acceptance and close T-4.3.
3. Begin v1.4 Governed Intent planning.

---

## 2026-12-13 — v1.3 layered layout, views, and geometry checks (agent)

**Status after session:** implementation complete; v1.3.0 release pending

### Completed

- [x] `tools/d4_layout.py`: deterministic layered layout (SCC condensation,
      longest-path ranking, barycenter ordering, layer wrapping, outer columns).
- [x] `tools/d4_compile.py`: Draw.io uses the layout, exact ports, orthogonal
      waypoints, wrapped edge labels as `edgeLabel` child cells, and
      position-aware label placement.
- [x] `tools/d4_views.py` + `schema/d4-views.schema.json`: named, filtered
      views via `d4.views.yaml`; compiler, `compile-all.py`, and linter support.
- [x] `tools/d4_geometry.py`: Draw.io geometry parsing, `D4-L058` label
      width/overlap, `D4-L059` edge-through-node/non-orthogonal/crossings, and
      viewport measurement for `D4-L057`.
- [x] Theme tokens: `max_layer_width`, `outer_max_height`, `label_max_chars`,
      `label_max_lines`; `gap_y` default 60.
- [x] Goldens regenerated for the new layout; theme goldens regenerated for the
      expanded default theme.
- [x] Docs: `views.md`, `theming.md`, `compiler.md`, `linter.md`,
      `quick-reference.md`, `skills/d4/SKILL.md`.
- [x] Pilot evidence: `docs/internal/pilot-data-platform-v1.3.md`.

### Evidence

- `python3 -m pytest tests/ -q` → `230 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- `python3 scripts/check-doc-links.py` → `checked 89 files; broken links: 0`.
- Data-platform isolated worktree (`3ce4a7f`): L2 2080×1696 (split required),
  L3 telemetry 1460×1176, L3 agents 1800×856; split views 1780×1216 and
  1780×1056; no node overlaps or edge-through-node segments.
- Wide theme (`node_width: 340`): L3 telemetry 1760×1176, L3 agents 2400×856;
  `D4-L058`/`D4-L059` clean.

### Next Session

1. Send the v1.3 compiler and pilot evidence to the data-platform agent.
2. Confirm acceptance, tag `v1.3.0`, and publish the release.
3. Update the release record and close PLAN-D4-004.

---

## 2026-12-13 — v1.3 Phase 1: readability fixtures and budgets (agent)

**Status after session:** Phase 1 complete; view scoping next

### Completed

- [x] High-density L2/L3 fixtures in `tests/test_readability.py`.
- [x] `tools/d4_readability.py` with per-level warning/hard budgets.
- [x] `D4-L057` density diagnostic in the linter.
- [x] Default budgets reject the 25-container/117-edge L2 shape and pass the
      14-node L3 agents view.
- [x] Linter contract and plan/tasks updated.

### Evidence Added

- `python3 -m pytest tests/test_readability.py -q` → `3 passed`.
- `python3 -m pytest tests/ -q` → `215 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Next Session

1. T-2.1: `d4.views.yaml` schema/loader.
2. T-2.2: compiler and compile-all view support.
3. T-3.1: deterministic layered layout.

---

## 2026-12-13 — v1.3 re-scoped to diagram readability (agent)

**Status after session:** v1.3 plan/tasks/decisions drafted; implementation
starting with fixtures and readability budgets

### Completed

- [x] [`plan-v1.3.md`](plan-v1.3.md): readable diagrams at scale.
- [x] [`tasks-v1.3.md`](tasks-v1.3.md): 15 tasks across five phases.
- [x] [`2026-12-13/README.md`](2026-12-13/README.md): review dispositions and
      roadmap shift.
- [x] DEC-D4-037–041: v1.3 scope, built-in layout, view config, readability
      budgets, waypoints.
- [x] Governed Intent (EWPs, diff, contracts, evidence) moves to v1.4;
      Verified Implementation to v1.5.

### Next Session

1. T-1.1: high-density fixtures from the data-platform shapes.
2. T-1.2: readability budgets and defaults.
3. T-1.3: `D4-L057` density diagnostic.

---

## 2026-12-12 — v1.2.0 release (agent)

**Status after session:** v1.2.0 released

### Released

- Annotated tag `v1.2.0`.
- GitHub Release:
  <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.2.0>.
- Tag-triggered CI passed:
  <https://github.com/PaulKirwan/d4-docs/actions/runs/49036163186>.

### Included

- System-scoped EXT/PER identity and qualified annotations.
- Per-sidecar root-to-system mapping, including test names.
- Registry-level Mermaid system map with `registry-sha256` provenance.
- `--system-map` linter validation and cross-system boundary audit.
- Two-system golden and 20-system scale test.

### Deferred to v1.3

- Model import and broader interop beyond the existing Structurizr DSL export.
- Relationship contract fields (D5/D6), per DEC-D4-036.

### Evidence Added

- `python3 -m pytest tests/ -q` → `212 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- Tag CI passed.

---

## 2026-12-12 — v1.2 Phase 2: system map and cross-system audit (agent)

**Status after session:** Phase 2 complete; interop/contracts next

### Completed

- [x] `tools/d4_system_map.py`: registry hash, cross-system aggregation, and
      deterministic Mermaid rendering.
- [x] `d4_compile.py system-map --registry ... --target mermaid`.
- [x] `d4_linter.py --system-map` validates systems, edges, and registry hash.
- [x] Cross-system boundary audit (`D4-L055`, `D4-L056`) with the existing
      `--fail-on-boundary`/security-label behavior.
- [x] Committed two-system golden and a 20-system scale test.

### Evidence Added

- `python3 -m pytest tests/test_system_map.py -q` → `8 passed`.
- Per-sidecar L1/L2/L3 goldens unchanged.

### Next Session

1. Resolve D5/D6 and implement the interop/contracts phase.
2. Prepare v1.2 release after Phase 3.

---

## 2026-12-12 — v1.2 Phase 1: system-scoped identity and annotations (agent)

**Status after session:** Phase 1 complete; Phase 2 next

### Completed

- [x] EXT/PER identity is `(system.id, ID)` in the linter registry.
- [x] Qualified annotations (`SYS-ID/EXT-ID`, `SYS-ID/REL-ID`) are accepted.
- [x] Short annotations resolve through the sidecar root mapping; ambiguous
      shared-root annotations fail with `D4-L054`.
- [x] Test names resolve through each sidecar's test root.
- [x] Doctor accepts qualified annotations.
- [x] Two-system fixture and upgrading guidance added.

### Evidence Added

- `python3 -m pytest tests/test_v12_identity.py -q` → `4 passed`.
- Single-system linter fixtures remain green.

### Next Session

1. T-2.1: system-map command and Mermaid output.
2. T-2.3: `--system-map` linter validation.
3. T-2.4: cross-system boundary audit.

---

## 2026-12-12 — v1.2 plan and first decisions (agent)

**Status after session:** v1.2 plan/tasks drafted; Phase 1 decisions accepted

### Completed

- [x] [`plan-v1.2.md`](plan-v1.2.md): multi-repository visualization and interop.
- [x] [`tasks-v1.2.md`](tasks-v1.2.md): Phase 1/2/4 task breakdown.
- [x] DEC-D4-033: EXT/PER identity is `(system.id, ID)`.
- [x] DEC-D4-034: qualified `SYS-ID/ID` annotations plus per-sidecar roots;
      ambiguous short annotations are `D4-L054`.
- [x] DEC-D4-035: registry-level Mermaid `system-map` and `--system-map`
      linter validation; per-sidecar views unchanged.

### Next Session

1. T-1.1: implement EXT/PER system identity.
2. T-1.2/T-1.3: qualified annotations and root-to-sidecar mapping.
3. T-2.1: system-map command.

---

## 2026-12-12 — v1.1.0 release (agent)

**Status after session:** v1.1.0 released

### Released

- Annotated tag `v1.1.0`.
- GitHub Release:
  <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.1.0>.
- Tag-triggered CI passed:
  <https://github.com/PaulKirwan/d4-docs/actions/runs/49018904357>.

### Included

- Configurable roots and documentation root (`d4.config.yaml`, `docs_dir`,
  `{docs}`).
- Theme system, provenance, contrast validation, and custom-theme goldens.
- Zensical publishing guide, template, nav validator, and CI snippet.
- Doctor preflight and discovery spike report.
- Registry validation for cross-system targets.
- Draw.io structural fix and checks from v1.0.1.
- Architecture governance/traceability positioning.

### Deferred to v1.2

- EXT/PER scoping, qualified annotations, config root-to-sidecar mapping.
- Registry-level system map and cross-system boundary audit.
- Interop/contracts (D5/D6).

### Evidence Added

- `python3 -m pytest tests/ -q` → `200 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`
- Tag CI passed.

---

## 2026-12-12 — v1.0.1 patch release (agent)

**Status after session:** v1.0.1 released from `release/v1.0`

### Released

- Annotated tag `v1.0.1` on the `release/v1.0` maintenance branch.
- GitHub Release:
  <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.0.1>.
- Tag-triggered CI passed:
  <https://github.com/PaulKirwan/d4-docs/actions/runs/49006274736>.

### Completed

- [x] Applied the Draw.io L3 boundary fix and structural linter checks to the
      v1.0.0 maintenance branch.
- [x] Added `tests/test_drawio_structure.py` and regenerated the L3 golden.
- [x] Verified the regenerated L3 artifact with the drawio-skill validator:
      0 errors, 0 warnings.
- [x] Kept v1.1 work on `main`; the patch contains only the Draw.io fix.

### Next Session

1. Continue v1.1 Phase 6 positioning/release planning.
2. Decide D4/D5/D6 if Phase 3/4 remain in the v1.1 scope.
3. Send the v1.0.1 fix note to data-platform.

---

## 2026-12-12 — v1.1 Zensical publishing support (agent)

**Status after session:** Phase 5 complete

### Completed

- [x] `docs/publishing.md`: docs root alignment, Zensical config, Mermaid
      fences, link validation, nav checks, local/CI build, and static hosting.
- [x] `templates/publishing/zensical.toml` pinned to
      `zensical/zensical:0.1.6`.
- [x] `templates/publishing/build-docs.sh` and `docs-ci.yml` snippets.
- [x] `scripts/check-docs-nav.py`: validates `docs_dir` alignment, D4 page
      coverage, and local nav targets.
- [x] `scripts/README.md` and manifest updates.

### Evidence Added

- `python3 -m pytest tests/test_publishing.py -q` → `5 passed`.
- `python3 -m pytest tests/ -q` → `194 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Next Session

1. Run the full gate and record the final test count.
2. Start Phase 6: positioning/release planning.
3. Prepare the v1.0.1 Draw.io patch release.

---

## 2026-12-12 — D10 Zensical support accepted (agent)

**Status after session:** D10 accepted; T-5.7/T-5.8 implementation open

### Completed

- [x] DEC-D4-030: guide, pinned `templates/publishing/zensical.toml`, nav
      validator, and CI build pattern; no `d4 docs` site generator.
- [x] Zensical `docs_dir` must match D4 `docs_dir`.
- [x] Nav remains project-owned in v1.1; the validator reports missing D4 pages
      rather than rewriting navigation.
- [x] Pin `zensical/zensical:0.1.6` and do not commit `site/`.

### Next Session

1. Implement T-5.7: `docs/publishing.md`, `templates/publishing/zensical.toml`,
   and a pinned build script/CI example.
2. Implement T-5.8: nav validator and CI docs build.

---

## 2026-12-12 — v1.1 configurable docs root (agent)

**Status after session:** T-5.6 done; Zensical template next

### Completed

- [x] `d4.config.yaml` supports `docs_dir` (default `docs`, `.d4-docs` allowed).
- [x] Render targets support `{docs}/...`; compiler, linter, and
      `compile-all.py` resolve it against the project root.
- [x] Explicit sidecar-relative outputs remain unchanged.
- [x] `d4_init.py --docs-dir` moves the scaffold and updates references.
- [x] Schema pattern accepts the `{docs}/` prefix; existing models remain valid.
- [x] Migration guidance added to getting-started and upgrading docs.

### Evidence Added

- `python3 -m pytest tests/test_docs_dir.py -q` → `6 passed`.
- `python3 -m pytest tests/ -q` → `189 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Next Session

1. T-5.7/T-5.8: Zensical guide/template, nav helper, and CI docs build.
2. Prepare the v1.0.1 Draw.io patch from the v1.0.0 maintenance branch.

---

## 2026-12-12 — D9 documentation root accepted (agent)

**Status after session:** D9 accepted; T-5.6/T-5.7 implementation open

### Completed

- [x] DEC-D4-029: `docs_dir` defaults to `docs`, may be `.d4-docs`, and render
      outputs can use the explicit `{docs}` token.
- [x] Existing sidecar-relative outputs remain valid; no automatic rebasing.
- [x] Zensical `docs_dir` must match D4's `docs_dir`.

### Next Session

1. Implement T-5.6: config `docs_dir`, `{docs}` resolution in compiler/linter/
   scripts, `d4_init.py --docs-dir`, and migration helper.
2. Implement T-5.7: Zensical guide/template.

---

## 2026-12-12 — v1.1 theme invariants and goldens (agent)

**Status after session:** T-5.5 done; theme phase complete

### Completed

- [x] Theme loader validates text/fill contrast against a 3:1 minimum.
- [x] Locked semantic tokens (for example a solid async arrow) fail schema
      validation.
- [x] `tests/fixtures/theme/` exercises every visual class with a custom theme.
- [x] Committed custom-theme goldens for Mermaid L2/L3, Draw.io L2, and PlantUML
      L2.
- [x] Custom-theme goldens include `theme-name`/`theme-sha256` provenance.

### Evidence Added

- `python3 -m pytest tests/test_theme_goldens.py -q` → `6 passed`.
- `python3 -m pytest tests/test_theme.py -q` → `15 passed`.
- `python3 -m pytest tests/ -q` → `182 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Next Session

1. Resolve D9 (documentation root) and D10 (Zensical support).
2. Prepare the v1.0.1 Draw.io patch release from the v1.0.0 maintenance branch.

---

## 2026-12-12 — v1.1 theme provenance and drift (agent)

**Status after session:** T-5.4 done; T-5.5 open

### Completed

- [x] Custom-theme artifacts emit `theme-name` and `theme-sha256` after
      `sidecar-sha256`; the default theme keeps the v1.0 header.
- [x] The linter parses optional theme fields and reports `D4-L053` for a missing
      theme context, a missing theme header, or a theme mismatch.
- [x] Theme selection from `d4.config.yaml` is used by the linter for drift.
- [x] Updated spec §4.6, compiler/linter contracts, and theming docs.

### Evidence Added

- `python3 -m pytest tests/test_theme_drift.py -q` → `6 passed`.
- `python3 -m pytest tests/ -q` → `174 passed`.
- `./scripts/check.sh` → `All D4 checks passed.`

### Next Session

1. T-5.5: add contrast/semantic-invariant failure fixtures.
2. Resolve D9 (documentation root) and D10 (Zensical support).

---

## 2026-12-12 — v1.1 theme application to adapters (agent)

**Status after session:** T-5.3 done; T-5.4/T-5.5 open

### Completed

- [x] Mermaid class definitions and cross-boundary link styles use the theme.
- [x] Draw.io node/edge styles, layout dimensions, shapes, typography, and
      canvas background use the theme.
- [x] PlantUML element/relationship tags, shapes, typography, and background use
      the theme.
- [x] Structurizr element/relationship styles and shapes use the theme.
- [x] Markdown pages and the architecture index embed the themed Mermaid view.
- [x] Unsupported renderer tokens produce compiler warnings.

### Evidence Added

- `python3 -m pytest tests/test_theme_render.py -q` → `9 passed`.
- `python3 -m pytest tests/ -q` → `168 passed`.
- `./scripts/check.sh` → `All D4 checks passed.` (default goldens unchanged).

### Next Session

1. T-5.4: add `theme-name`/`theme-sha256` provenance and linter drift checks.
2. T-5.5: add the semantic-invariant/contrast failure fixture.
3. Resolve D9 (documentation root) and D10 (Zensical support).

---

## 2026-12-12 — v1.1 theme loader implemented (agent)

**Status after session:** T-5.1/T-5.2 done; adapter application and provenance
remain

### Completed

- [x] `schema/d4-theme.schema.json` — theme token schema.
- [x] `tools/d4_theme.py` — built-in default theme, loading, schema validation,
      `extends: default`, recursive merge, canonical theme hash, and CLI/config
      selection.
- [x] `d4.config.yaml` gains `theme`; the linter and compiler accept `--theme`
      and the compiler accepts `--config`/`--no-config`.
- [x] `templates/project/themes/default.yaml` and a commented theme entry in the
      project config.
- [x] `docs/theming.md`, compiler/linter contract updates, and `tests/test_theme.py`.

### Evidence Added

- `python3 -m pytest tests/test_theme.py -q` → `13 passed`.
- `python3 -m pytest tests/ -q` → `159 passed`.
- `./scripts/check.sh` → `All D4 checks passed.` (including Structurizr).

### Next Session

1. T-5.3: apply the resolved theme to Mermaid, Draw.io, PlantUML, Structurizr,
   and Markdown.
2. T-5.4: add `theme-name`/`theme-sha256` provenance and drift checks.
3. T-5.5: add custom-theme goldens and a semantic-invariant failure fixture.

---

## 2026-12-12 — v1.1 presentation requirements added to the plan (agent)

**Status after session:** D8 accepted; D9 and D10 open

### Completed

- [x] Added Phase 5 to [`plan-v1.1.md`](plan-v1.1.md): diagram themes,
      configurable documentation root, and Zensical publishing guidance.
- [x] Added decisions D8 (theme model), D9 (documentation root), and D10
      (Zensical support).
- [x] Added Phase 5 tasks T-5.1–T-5.8 and Phase 6 release tasks to
      [`tasks-v1.1.md`](tasks-v1.1.md).
- [x] Recorded the data-platform Zensical setup as the reference evidence:
      `zensical.toml`, `docs_dir = "docs"`, Mermaid custom fences, link
      validation, and the pinned `zensical/zensical:0.1.6` image.
- [x] Accepted DEC-D4-028: separate `d4.theme.yaml` referenced by
      `d4.config.yaml`; built-in default; semantic invariants locked; custom
      themes add `theme-name`/`theme-sha256` provenance.

### Next Session

1. Implement T-5.1/T-5.2: default theme tokens, `tools/d4_theme.py`, and config
   reference.
2. Decide D9: default `docs/` vs `.d4-docs/`, and whether `docs_dir` rebases
   render outputs or only controls the scaffold/publishing helper.
3. Decide D10: guidance/template vs generated nav/site adapter.

---

## 2026-12-12 — Draw.io structural fix from drawio-skill review (agent)

**Status after session:** patch ready for v1.0.1

### Completed

- [x] Fixed `tools/d4_compile.py::render_drawio`: L3 edge endpoints that touch
      the focus container now reference the `b-…` boundary cell instead of a
      nonexistent `n-…` node.
- [x] Added `check_drawio_structure` to the linter: duplicate cell IDs
      (`D4-L052`), missing parent references (`D4-L051`), and dangling edge
      endpoints (`D4-L050`).
- [x] Added `tests/test_drawio_structure.py` and regenerated
      `examples/payment/diagrams/architecture-L3-api.drawio`.
- [x] Updated compiler/linter contracts.

### Evidence Added

- `data-platform/skills/drawio-skill/scripts/validate.py` on the old L3 golden
  found two `E-DANGLING-END` errors; the regenerated golden scores 0 errors,
  0 warnings.
- The same validator found the same bug in data-platform `L3-spark.drawio`
  (`REL-SPARK-TELEMETRY-01`), confirming the real-world impact.
- `python3 -m pytest tests/test_drawio_structure.py -q` → `4 passed`.

### Next Session

1. Run the full gate and tag `v1.0.1` from a maintenance branch.
2. Send the finding and fix to data-platform.
3. Consider the drawio-skill validator as a non-blocking second CI opinion.

---

## 2026-12-12 — v1.1 Phase 2a: cross-sidecar registry (agent)

**Status after session:** Phase 2a implemented; Phase 2b–2e open

### Completed

- [x] DEC-D4-027 accepted the registry + implicit `system.id` namespace model.
- [x] `tools/d4_registry.py` — registry loading, validation, local path
      resolution, discovery, and `system_of()`.
- [x] `d4_model.validate_model` accepts registered cross-system targets and
      rejects unregistered systems, missing nodes, and cross-system sources.
- [x] `d4_linter.py` — `--registry`/`--no-registry`, registry sidecars, system-ID
      matching (`D4-L048`), relationship identity `(system.id, REL-ID)`, and
      multi-system relationship warning (`D4-L049`).
- [x] Per-sidecar compiler accepts cross-system targets syntactically and omits
      those edges from L1/L2/L3 views; the registry-level system map is Phase 2c.
- [x] `tests/test_registry.py` — 14 tests for loading, discovery, resolution,
      unregistered systems, missing nodes, sources, duplicates, and compiler
      omission.
- [x] `docs/internal/tasks-v1.1.md` and contract updates.

### Evidence Added

- `python3 -m pytest tests/test_registry.py -q` → `14 passed`.
- `python3 -m pytest tests/ -q` → `141 passed`.
- `./scripts/check.sh` → `All D4 checks passed.` (including Structurizr).

### Next Session

1. Decide EXT/PER scoping (T-2.6).
2. Implement qualified annotations and config-to-sidecar root mapping (T-2.7,
   T-2.8).
3. Build the Mermaid system map (T-2.9).

---

## 2026-12-12 — v1.1 Phase 2 design: cross-sidecar model (agent)

**Status after session:** design proposal ready for D2/D3 review

### Completed

- [x] [`design-cross-sidecar.md`](design-cross-sidecar.md) — registry of
      independently owned sidecars, implicit `system.id` namespace for
      relationship IDs, consumer-owned cross-system relationships, local paths
      only, and a registry-level `system-map` view.
- [x] Preserved backward compatibility: existing sidecars, short `REL-*` IDs,
      annotations, and L1/L2/L3 diagrams remain valid. No schema-major break.
- [x] Defined validation rules, rendering stages, migration impact, and open
      questions.

### Next Session

1. Review and accept or amend D2/D3.
2. If accepted, record DEC-D4-027 and create `tasks-v1.1.md` Phase 2a.
3. Keep cross-system rendering behind the system-map target until the registry
   and validation are proven.

---

## 2026-12-12 — v1.1 Phase 1: root configuration (agent)

**Status after session:** in-progress (Phase 1 implemented; v1.1 decisions D2–D7
open)

### Completed

- [x] DEC-D4-026 — accepted `d4.config.yaml` with top-level and per-sidecar
      roots, CLI override, auto-discovery, and `--no-config`.
- [x] `tools/d4_config.py` — config loading, validation, path resolution,
      discovery, and root precedence.
- [x] `d4_linter.py` — `--config`/`--no-config`, automatic discovery, and
      CLI-over-config root resolution.
- [x] `templates/project/d4.config.yaml` and `d4_init.py` scaffold/manifest
      integration.
- [x] `tests/test_config.py` — loading, precedence, discovery, duplicate and
      invalid configs, linter integration, and CLI override.
- [x] Documentation — linter contract §3.1, getting-started, troubleshooting,
      quick reference, upgrading, project starter, and spec §7 pointer.

### Evidence Added

- `python3 -m pytest tests/test_config.py -q` → `11 passed`.
- data-platform at commit `fa363a9`, using the new linter and a temporary
  config → `0 errors`, 62 warnings (6 boundary + 56 fresh-clone mtime
  advisories). Explicit `--config` and auto-discovery both passed.
- The data-platform main working tree has unrelated in-progress edits; validation
  used an isolated `git worktree` at the recorded pilot commit.

### Next Session

1. Decide D2/D3 (cross-sidecar model and ID grammar).
2. Decide D4 (discovery scope).
3. Create `tasks-v1.1.md` once the remaining decisions are accepted.

---

## 2026-12-12 — Phase 6 planning and audit intake (agent)

**Status after session:** v1.0.0 released. Phases 0–5 complete; Phase 6 has only
T-6.8 decision acceptance open.

### Released

- Annotated tag `v1.0.0` pushed.
- GitHub Release:
  <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.0.0>.
- Tag-triggered CI passed:
  <https://github.com/PaulKirwan/d4-docs/actions/runs/48990960251>.

### Completed

- [x] T-6.1 — created the review index for `docs/internal/2026-12-12/`, recorded
      DEC-D4-022–025, and linked the review inputs, hardening plan, audit, and
      pilot evidence from `docs/README.md` and `AGENTS.md`.
- [x] T-6.2 — created [`audit-v1.md`](audit-v1.md) mapping spec §§2–9,
      compiler §§2–14, linter §§2–11, schema, scripts, and CI to implementation
      and tests. P0 gaps: version consistency and tag-triggered CI. Full gate
      passed locally, including Structurizr CLI validation.
- [x] T-6.5 (draft) — created [`pilot-data-platform.md`](pilot-data-platform.md)
      from the data-platform testbed at commit `fa363a9`: 21 containers,
      51 components, 135 relationships, 56 render targets, 52 tickets, 155
      `plan_refs`; compile-all 56 FRESH/56 OK; correct lint 0 errors/6 warnings;
      incomplete roots produce 62 false `D4-L011` errors.
- [x] T-6.3 — added `tests/test_versions.py`, `tests/test_large_model.py`
      (100 containers / 1,000 components / 1,000 relationships), and documented
      repeatable `--src`/`--iac` roots and the false L011 failure mode.
- [x] T-6.4 — moved `.agents`, `.windsurf`, `.clinerules`, `.roo`, `.continue`,
      `.junie`, `.amazonq`, and `.kilocode` under
      `integrations/agent-harnesses/`; kept `.opencode` at root; added manifest
      source → destination mappings, `--all-harnesses`, `--no-skill` coverage,
      and the layout guard test.
- [x] T-6.6 — added root `CHANGELOG.md`, the release checklist in
      `CONTRIBUTING.md`, `v*` tag CI triggers, and removed the CI Structurizr
      skip.
- [x] T-6.5 — pilot report links the v1.1 plan; findings feed DEC-D4-022 and
      the configuration-first priority.
- [x] T-6.8 (draft) — created [`plan-v1.1.md`](plan-v1.1.md) with scoped phases,
      evidence-driven ordering, and open decisions D1–D7.

### In progress

- T-6.8 — accept the v1.1 decisions and create `tasks-v1.1.md`.

### Blocked / Decisions Needed

- None blocked. Phase 6 decisions are recorded in DEC-D4-022–025.

### Next Session

1. Close T-6.2 by running `./scripts/check.sh` and recording the result.
2. T-6.3: add `tests/test_versions.py`, the large-model fixture, and the
   repeatable-root guidance.
3. T-6.4: build `integrations/agent-harnesses/` and the manifest mapping.

### Evidence Added

- CI run
  [48990773462](https://github.com/PaulKirwan/d4-docs/actions/runs/48990773462)
  passed on 2026-12-12 (full gate, positive lint; Structurizr enabled).
- `./scripts/check.sh` → `All D4 checks passed.` (2026-12-12), including
  Structurizr CLI validation with Docker.
- `python3 -m pytest tests/ -q` → `107 passed` before the Phase 6 tests;
  `tests/test_versions.py`, `tests/test_large_model.py`, and
  `tests/test_repo_layout.py` add version, scale, and layout coverage.
- data-platform `scripts/compile-all.py --check` → exit 0, 56 FRESH, 56 OK.
- data-platform lint with full roots → `{"errors": 0, "warnings": 6}`.
- data-platform lint with incomplete roots → `{"errors": 62, "warnings": 6}`,
  all `D4-L011`.
- `d4_init.py --target`, `--all-harnesses`, `--no-skill`, and `--update` covered
  by `tests/test_init.py` (5 tests).

---

## 2026-12-05 — Implementation session (agent)

**Status after session:** on-track (Phases 0–4 complete; Phase 5 pilot/tag open)

### Completed

- [x] T-1.1–T-1.4 — `schema/d4-arch.schema.json` (draft 2020-12),
      `schema/CHANGELOG.md`, reference sidecar `examples/payment/system.arch.yaml`
      with nine render targets, `tests/test_schema.py`.
- [x] T-2.1–T-2.7 — `tools/d4_compile.py` (Mermaid/Draw.io/PlantUML/Structurizr/Markdown adapters,
      provenance headers, ticket mode) with shared logic in
      `tools/d4_model.py`; determinism verified for all nine
      target×level combinations; `tests/test_compiler.py`.
- [x] T-3.1–T-3.7 — root linter rewritten to the v1.0 contract (global ID
      registry, annotation formats incl. IaC and test names, zoom-aware
      two-directional diagram checks, `model-sha256` drift, boundary audit);
      `tests/test_linter.py`.
- [x] T-4.1 — `examples/payment/src|tests|iac` fixtures annotating every active
      entity; positive lint run is clean (exit 0).
- [x] T-4.2 — sixteen goldens under `examples/payment/diagrams/` plus
      `examples/payment/tickets.md`; exact-match golden tests pass.
- [x] T-4.3 — eleven negative fixtures under `tests/fixtures/negative/`, each
      failing with exactly one intended diagnostic; stale-artifact,
      malformed-header, missing-artifact, and boundary-change cases built in
      the tests.
- [x] T-4.4 — `.github/workflows/d4.yml` (pinned Python/deps; full gate).
- [x] T-5.2 — README quick start and troubleshooting entries.

### In Progress

- T-4.5 — full-gate evidence: local gate green
  (`python3 -m pytest tests/ -q` → 64 passed, 2026-12-05); CI run URL pending
  the first push to GitHub.

### Blocked / Decisions Needed

- None blocked. Implementation interpretations recorded as DEC-D4-015
  (shared model module, diagnostic codes D4-L030–L043, boundary diff
  semantics, sidecar-relative artifact paths, ghost rules).

### Next Session

1. Push to GitHub and record the first CI run URL (closes T-4.5).
2. Run the T-5.3 pilot (one real repo: sidecar → compile → lint → tickets),
   visual check of Draw.io/PlantUML output in their pinned tools, then tag
   `v1.0.0`.

### Evidence Added

- Local full gate: `python3 -m pytest tests/ -q` → `64 passed`
  (schema, compiler, linter, goldens, negative fixtures, boundary audit).
- Positive lint: exit 0 with D4-L010 advisories only.
- Determinism: compile-twice byte-compare green for all sixteen goldens.

---
