# Plan: D4 v2.4 — Actor Slot Labels

**Plan ID:** PLAN-D4-013
**Status:** released — v2.4.0 published
**Author:** Architecture
**Date:** 2026-12-19
**Parent:** [`plan-v2.3.md`](plan-v2.3.md) · [v2.3.1 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.3.1)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.4.md`](tasks-v2.4.md)
**Decisions:** DEC-D4-081

---

## 1. Why v2.4

Data-platform v2.1.1 adoption feedback (agent-comms 047) verified that the
fixed 40×80 actor glyphs restored natural proportions, but reported a
collision: the companion label cell is only 20 px tall (`node_height 100 −
glyph 80`) while three 12 px label lines need ≈ 43 px, so the text overflows
≈ 23 px below the slot and the bottom edge ports — which resolve to the
original layout-box bottom — start inside the actor's label text in 9 of 12
actor-bearing views. Edge labels also overlay actor labels because the modeled
label box does not contain the overflowed text. The pilot asked to reserve
slot height for the label below the glyph.

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v2.3** | **Visual/Print Polish** | External fill, cross-boundary width everywhere, classic theme |
| **v2.3.1** | **PlantUML `@enduml` fix** | Server-side PlantUML rendering unblocked |
| **v2.4** | **Actor Slot Labels** | Actor slots reserve label height; ports clear the text |

## 3. Objective

- Person nodes rendered with the `actor` shape get a slot tall enough for the
  glyph **and** the full label: `max(node_height, glyph 80 + lines × 16)`.
- The label cell fits inside the slot with no overflow; bottom ports at the
  slot bottom sit below the text; edge-label obstacle placement models the
  real text area.
- Rows and columns size to the tallest node; row-gap channels use actual row
  heights, so views without actors keep byte-identical geometry.

## 4. Scope

### In scope

- `tools/d4_layout.py`: per-node heights (actor slot rule), `_place_layers`
  layer heights, side-wide outer row grid with cumulative row tops, height-
  aware `_row_gap`, per-side `rows_per_column` pitch.
- `tools/d4_compile.py`: actor glyph/label geometry derived from the slot
  (glyph 80 top-aligned, label cell fills the rest); shared actor constants
  move to `d4_layout`.
- Compiler contract §7.1; DEC-D4-081; CHANGELOG; version strings to `2.4.0`;
  regenerated artifacts and goldens; tests.

### Out of scope

- Per-view/per-subject warning budgets (planning input only).
- Port-side changes (ports stay on the layout-box perimeter).
- Non-actor `shapes.person` themes (unchanged single-cell nodes).
- Structurizr/Mermaid/PlantUML adapters (box-independent).

## 5. Phases

### Phase 1 — Layout and renderer (High)

**Changes:**

- Actor slot height: `max(node_height, ACTOR_GLYPH_HEIGHT + lines × 16)`
  using the node's actual label parts (3 lines ≈ 48 px → slot 128 at the
  default `node_height: 100`).
- `_place_layers` advances layers by the tallest node; boxes keep per-node
  heights; inner channels already derive from actual boxes.
- Outer columns: per-side pitch from the side's tallest slot; side-wide row
  grid (row tops cumulative across columns so rows stay aligned); `_row_gap`
  reads the row's actual top/height — identical values when all heights are
  uniform.
- Renderer: glyph 80 clamped to the slot; label cell from the glyph bottom to
  the slot bottom.

**Verification:** unit tests for the slot rule, row grid, and channels;
uniform-height views unchanged.

### Phase 2 — Docs, tests, artifacts, release (Medium)

**Changes:**

- Contract §7.1 (actor slot rule), DEC-D4-081, CHANGELOG, `2.4.0` versions.
- Regenerate payment/minimal artifacts, theme-fixture and system-map
  goldens; full gate and tag CI; release; data-platform comms and adoption.

**Verification:** full gate and tag CI pass; release published.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | Actor slots reserve label height; row/channel math becomes height-aware | accepted — DEC-D4-081 |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Layout change shifts existing geometry | H | M | Views without actors produce identical geometry; goldens regenerated and inspected |
| Row channels misalign across columns | M | H | Side-wide row grid keeps row tops aligned across columns; geometry checker validates every route |
| Canvas grows for actor-heavy views | M | L | One extra 28 px band per actor slot; acceptable for readability |

## 8. Definition of done

- Actor labels fit inside their slots; ports and edge labels clear the text.
- Views without actors keep identical geometry.
- Contract/spec/decisions/changelog updated; artifacts regenerated at `2.4.0`.
- Full gate and tag CI pass; `v2.4.0` tagged and released.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
