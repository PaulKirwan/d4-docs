# Plan: D4 v2.7 — Budget-Aware Placement and Page Template

**Plan ID:** PLAN-D4-016
**Status:** implemented — v2.7.0 (Phase 1), v2.8.0 (page template), v2.9.0 (label-aware placement)
**Author:** Architecture
**Date:** 2026-12-19
**Parent:** [`plan-v2.6.md`](plan-v2.6.md) · [v2.6.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.6.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.7.md`](tasks-v2.7.md)
**Decisions:** DEC-D4-085 (to record on adoption)

---

## 1. Why v2.7

Pilot review 052 verified the v2.6 reader profile end to end (provenance,
header, D4-L062) but found it not adoptable on dense models: label placement
does not scale its obstacle model with the type scale (120/111 `D4-L061`
overlaps), narrow nodes cannot hold 14 px text (187 `D4-L058`), taller rows
breach the hard viewport, `max_layer_width` does not constrain outer
columns, and `D4-L062` under-reports because it uses geometry canvas bounds
rather than published bounds. Review 050 additionally staged the generated
page-template items. v2.7 addresses both; the v2.6.1 patch ships the
interim safeguards (no co-located labels, shared-anchor warning, reader
profile documented as opt-in).

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v2.6** | **Reader-First Sizing** | Display-width provenance, D4-L062, reader profile |
| **v2.6.1** | **Placement safeguards** | No co-located labels, shared-anchor warning, caveat docs |
| **v2.7** | **Budget-Aware Placement and Page Template** | 052 items 1–5 + 050 page template |

## 3. Scope (from pilot feedback)

### Placement and sizing (052 items 1–5)

1. **Budget-aware label placement (done v2.9.0, DEC-D4-087):** scale the obstacle model with the theme
   body size, guarantee a clear slot where one exists, and when none exists
   prefer tooltip/full-text degradation over emitting an overlap (the
   v2.6.1 shared-anchor warning becomes the trigger).
2. **Node width fits the type scale:** either a reader-profile node width
   that fits 14 px text or a text wrap cap inside node boxes so `D4-L058`
   does not fire.
3. **Outer column width cap:** wrap outer columns by width as well as height
   (`outer_max_width` or a total canvas cap) so the profile narrows views
   such as L3-spark.
4. **Viewport budget vs type scale:** cap row-height growth under the reader
   profile or scale the 2400×1600 hard viewport with the type scale.
5. **Published-bounds `D4-L062`:** compute from published bounds (including
   edge labels or the exported SVG) or state explicitly in the message that
   it is a geometry-only estimate.

### Page template (050 D4 items 1–7)

6. `Name — View` titles with the ID as a metadata chip; view names on
   filtered pages.
7. Omit empty `Focus`; rename `Raw Mermaid` → `Mermaid source`.
8. Table class hooks + a publishing CSS recipe in `templates/publishing/`.
9. Drop all-empty columns; no raw enum next to `Kind`.
10. Relationships: one row per relationship, group badge, collapsed ID
    details; From/To as name with muted ID.
11. Node notes as name/ID/description cards with an owner meta chip.
12. Class legend block under the figure (also closes 049 P3.16).

## 4. Non-goals

- External layout engines (DEC-D4-082 unchanged; trigger 2 sharpened per
  053 and not active).
- Dark palettes and icon fonts (publisher-side).

## 5. Definition of done

- The reader profile lints clean on the pilot's 21-view model at their
  `node_width: 340` (their adoption gate from 052).
- The page template items ship with contract/template updates and the
  pilot's re-review (contact sheets).
- Full gate and tag CI pass; `v2.7.0` tagged and released.

## 6. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
