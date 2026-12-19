# Tasks: PLAN-D4-019 (v2.12)

**Status:** released — v2.12.0 published
**Last updated:** 2026-12-19
**Plan:** [`plan-v2.12.md`](plan-v2.12.md)
**Decisions:** DEC-D4-091

## Summary

056 follow-ups: monochrome-safe candidate tints, display_width on the
candidate, opt-in auto node height from wrapped lines, body-scaled actor
label bands, long-ID node_width guidance.

## Tasks

### T-1.1 — Auto node height tokens — **done**
- [x] Schema/layout: `auto_node_height`, `max_node_height`; wrapped-line
      estimate matching D4-L058; capped growth.
- [x] Body-scaled `actor_label_band` (loader + renderer).

### T-1.2 — Candidate theme refinements — **done**
- [x] Per-class tints ≥1.05:1 vs `#F1F5F9` canvas; text ≥3:1 on fill.
- [x] `layout.display_width: 688`; `auto_node_height: true`,
      `max_node_height: 136`.

### T-1.3 — Docs, tests, release — **done**
- [x] Theming `node_width: 340` long-ID guidance and token docs; contract
      §7.1; DEC-D4-091; changelog; spec row; goldens.
- [x] Tests `tests/test_anatomy_theme.py` (8 total); gate and CI green.
- [x] `v2.12.0` released; comms 048 review/adoption request.

---

## Done definition

- [x] Four 056 items addressed.
- [x] Docs/tests/gate/CI green; `v2.12.0` released.
