# Plan: D4 v2.15 — Shape-Level Anatomy Candidate Items

**Plan ID:** PLAN-D4-022
**Status:** released — v2.15.0 published
**Author:** Architecture
**Date:** 2026-12-20
**Parent:** [`plan-v2.14.md`](plan-v2.14.md) · [v2.14.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.14.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.15.md`](tasks-v2.15.md)
**Decisions:** DEC-D4-094

## 1. Why v2.15

Verification 059 confirmed v2.14.0 with no defect. The staged shape-level P2
anatomy items (049 item 9) remain, in the consumer's priority order from 057:
avatar actors, boundary header band/title chip, shared radius scale (and
flattened datastore/cache cylinders). Emoji markers were declined.

## 2. Scope (shipped in v2.15.0)

- `shapes.person: avatar` — 40×48 inline-SVG avatar glyph, companion label
  cell, slot `max(node_height, 48 + lines × 16)`.
- `shapes.system_boundary: header_band` — native swimlane 36 px header band
  over the layout's reserved title strip, `palette.<class>.band_fill`
  (contrast-validated), padded wrapping title chip.
- `shapes.corner_radius` — one absolute px radius for rounded shapes and the
  boundary/swimlane; `rounded_rectangle` added to datastore/cache/queue enums;
  candidate flattens datastore/cache into rounded cards.
- Candidate theme sets all of the above; default/classic unchanged; docs
  059 calibration note.

## 3. Definition of done

- [x] All three shape-level P2 items implemented opt-in; tests
  (`tests/test_shape_tokens.py`, `tests/test_anatomy_theme.py`).
- [x] Full gate and CI green; `v2.15.0` released; pilot review requested.
