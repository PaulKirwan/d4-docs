# Tasks: PLAN-D4-010 (v2.1)

**Status:** v2.1.0 and v2.1.1 released
**Last updated:** 2026-12-18
**Plan:** [`plan-v2.1.md`](plan-v2.1.md)
**Decisions:** DEC-D4-075–076
**Related:** [Specification](../specification.md) · [Diagram themes](../theming.md) · [Compiler contract](../compiler.md)

## Summary

| Phase | Tasks | Done |
| :--- | ---: | ---: |
| 1 — Default theme tokens | 2 | 2 |
| 2 — Docs, tests, artifacts, release | 3 | 3 |
| **Total** | **5** | **5** |

---

## Phase 1 — Default theme tokens

### T-1.1 — Modern default tokens

- **Status:** done
- **Depends on:** none
- **Acceptance:**
  - [x] `tools/d4_theme.py` default palette uses the new modern colors.
  - [x] Default typography carries a modern sans-serif font stack.
  - [x] Default `shapes.component` and `shapes.external` are rounded rectangles.
  - [x] Default canvas uses the light background.
  - [x] Template `themes/default.yaml` matches the builtin default.

### T-1.2 — Consistent adapter application

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] Mermaid applies the default font stack.
  - [x] Draw.io applies default font family/size and canvas background.
  - [x] PlantUML applies default font family/size and background.
  - [x] Structurizr retains its supported palette/style behavior and does not
        gain unsupported typography silently.
  - [x] Existing custom-theme fixture goldens still work.

---

## Phase 2 — Docs, tests, artifacts, release

### T-2.1 — Docs and spec

- **Status:** done
- **Depends on:** Phase 1
- **Acceptance:**
  - [x] Spec §4.1 documents the new palette/typography/canvas.
  - [x] Theming guide describes the refreshed default style.
  - [x] Quick reference or theming docs mention the font stack/canvas as
        appropriate.
  - [x] Changelog records added/changed/deferred items.

### T-2.2 — Tests and regenerated artifacts

- **Status:** done
- **Depends on:** T-1.2, T-2.1
- **Acceptance:**
  - [x] Default-theme tests assert the new palette/typography/canvas.
  - [x] Payment/minimal artifacts and goldens are regenerated at `2.1.0`.
  - [x] `./scripts/check.sh` passes.

### T-2.3 — Release `v2.1.0`

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] Version strings, changelog, spec, manifest, and schema descriptions agree
        on `2.1.0`.
  - [x] Full gate and tag CI pass.
  - [x] Tag and GitHub Release published.
  - [x] Release notes state added, changed, and deferred items.

---

## v2.1.1 actor-glyph patch (2026-12-18)

Data-platform adoption feedback (agent-comms 046) reported person actors
"very wide and stretched" in Draw.io output: `umlActor` paints across its
whole cell, so a 340×100 node box stretched the figure.

- [x] Draw.io person nodes with the default `actor` shape emit a fixed 40×80
      glyph (clamped to the box, horizontally centered, top-aligned) plus an
      `l-<id>` text label cell that keeps the layout-box width.
- [x] Draw.io actor edge ports use compensating glyph-relative fractions (not
      clamped) that resolve to the original layout-box port points; waypoints
      and orthogonality are unchanged.
- [x] Add `tests/test_drawio_actors.py`: glyph/label cells, port compensation,
      lint-clean output, non-actor `shapes.person` single-cell behavior, and
      glyph clamping to small layout boxes.
- [x] Compiler contract §7.1/§7.2 updated (actor glyph rule, label cell IDs,
      port fractions); §7.2 style table refreshed to the v2.1 palette; spec
      §4.1 Draw.io renderer row updated; DEC-D4-077 recorded.
- [x] Regenerate payment reference artifacts and theme-fixture goldens at
      `2.1.1`; bump compiler/linter/tool version strings.
- [x] Full gate passes.
- [x] `v2.1.1` released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.1.1>

## Done definition

- [x] All tasks done or explicitly deferred.
- [x] Default visual style is modernized without semantic or schema change.
- [x] Default typography/canvas tokens are applied across supported adapters.
- [x] Spec/docs/artifacts/goldens/tests are updated.
- [x] Existing custom themes remain supported.
- [x] `./scripts/check.sh` passes.
- [x] `v2.1.0` tagged and released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.1.0>
