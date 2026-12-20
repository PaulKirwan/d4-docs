# Tasks: PLAN-D4-022 (v2.15)

**Status:** released — v2.15.0 published
**Last updated:** 2026-12-20
**Plan:** [`plan-v2.15.md`](plan-v2.15.md)
**Decisions:** DEC-D4-094

## Tasks

### T-1.1 — Avatar actors — **done**
- [x] `shapes.person: avatar` enum, 40×48 inline-SVG glyph style, layout
      `actor_glyph_size`/slot height, glyph-relative ports; candidate sets it.
- [x] Tests: avatar glyph geometry/style/label cell, slot 96 at node_height
      64, default 128 unchanged.

### T-1.2 — Boundary header band and title chip — **done**
- [x] `shapes.system_boundary: header_band` swimlane style (startSize 36,
      band_fill/swimlaneFillColor, radius, dashed), HTML chip label with
      wrapping alignment, deprecated palette handling.
- [x] `palette.<class>.band_fill` schema + text-contrast validation; tests:
      swimlane style/chip, geometry identical to default, band_fill rejected.

### T-1.3 — Shared radius scale and flat cards — **done**
- [x] `shapes.corner_radius` prefix (`absoluteArcSize=1;arcSize=<r>`);
      `rounded_rectangle` enum for datastore/cache/queue; candidate sets
      datastore/cache rounded_rectangle + corner_radius 10.
- [x] Tests: shared radius on cards, hexagon unaffected, rectangle stays
      sharp.

### T-1.4 — Docs, tests, release — **done**
- [x] docs/theming.md shape tokens + candidate + 059 inset note;
      docs/compiler.md §7.1/§7.2; CHANGELOG; DEC-D4-094; plan/tasks.
- [x] `tests/test_shape_tokens.py` (4) + candidate assertions; goldens;
      gate and CI green; `v2.15.0` released; comms 051; EVD-11/12.

---

## Done definition

- [x] Three shape-level P2 items shipped opt-in on the candidate.
- [x] Docs/tests/gate/CI green; `v2.15.0` released.
