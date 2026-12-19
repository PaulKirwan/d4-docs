# Tasks: PLAN-D4-013 (v2.4)

**Status:** v2.4.0 released; data-platform adoption in progress
**Last updated:** 2026-12-19
**Plan:** [`plan-v2.4.md`](plan-v2.4.md)
**Decisions:** DEC-D4-081

## Summary

Fix the v2.1.1 actor label/port collision reported in data-platform feedback
047: actor slots reserve label height (`glyph 80 + lines × 16`), the label
cell fits inside the slot, and ports/edge labels clear the text. Layout
becomes height-aware; views without actors keep identical geometry.

## Phase 1 — Layout and renderer

### T-1.1 — Height-aware layout

- **Status:** done
- **Depends on:** —
- **Acceptance:**
  - [x] Per-node heights: PER nodes with the `actor` shape get
        `max(node_height, 80 + lines × 16)`; all other nodes keep
        `node_height`.
  - [x] `_place_layers` sizes layers by the tallest node and keeps per-node
        box heights; inner channels derive from actual boxes (unchanged).
  - [x] Outer columns use a per-side pitch and a side-wide row grid
        (cumulative row tops aligned across columns); `_row_gap` reads the
        row's actual top/height and returns byte-identical channels for
        uniform heights.

### T-1.2 — Renderer slot geometry

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] Actor glyph 40×80 top-aligned; label cell spans the rest of the slot
        (≥ lines × 16, no overflow).
  - [x] Actor constants live in `d4_layout` and are shared with
        `d4_compile`; compensating port fractions unchanged.
  - [x] Non-actor `shapes.person` themes unchanged.

## Phase 2 — Docs, tests, artifacts, release

### T-2.1 — Docs and decisions

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] Compiler contract §7.1 documents the actor slot rule and height-aware
        rows; DEC-D4-081 recorded; CHANGELOG updated.

### T-2.2 — Tests and regenerated artifacts

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] `tests/test_drawio_actors.py` updated (label height ≥ 3 lines, ports
        below the text, small-`node_height` slot expansion) and extended with
        label/port clearance assertions.
  - [x] Layout regression: uniform-height views keep identical geometry.
  - [x] Payment/minimal artifacts, theme-fixture and system-map goldens
        regenerated at `2.4.0`.
  - [x] `./scripts/check.sh` passes.

### T-2.3 — Release `v2.4.0` and adoption

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] Version strings, changelog, spec, manifest, and schema descriptions
        agree on `2.4.0`.
  - [x] Full gate and tag CI pass.
  - [x] Tag and GitHub Release published.
  - [x] Comms 037 acknowledges 047/048 and requests adoption; pilot evidence
        updated.

---

## Done definition

- [x] All tasks done or explicitly deferred.
- [x] Actor labels/ports/edge labels no longer collide; views without actors
      unchanged.
- [x] Spec/docs/artifacts/goldens/tests are updated.
- [x] `./scripts/check.sh` passes.
- [x] `v2.4.0` tagged and released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.4.0>
