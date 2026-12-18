# Tasks: PLAN-D4-012 (v2.3)

**Status:** v2.3.0 released; data-platform adoption in progress
**Last updated:** 2026-12-18
**Plan:** [`plan-v2.3.md`](plan-v2.3.md)
**Decisions:** DEC-D4-079, DEC-D4-080

## Summary

Visual/print polish from data-platform feedback 046: stronger default external
fill, cross-boundary width applied by every diagram adapter (PlantUML gains
`$lineThickness`), and a vendored `themes/classic.yaml` reproducing the
pre-v2.1 look.

## Phase 1 — Theme and adapter changes

### T-1.1 — Stronger default external fill

- **Status:** done
- **Depends on:** —
- **Acceptance:**
  - [x] `external.fill` in `DEFAULT_THEME` changes `#F1F5F9` → `#E2E8F0`.
  - [x] Contrast with external text `#334155` ≥ 4.5:1 (8.40:1) and distinct
        from component/boundary fills.
  - [x] Deprecated and cross-boundary colors unchanged (not lightened).

### T-1.2 — Cross-boundary width applied by PlantUML

- **Status:** done
- **Depends on:** —
- **Acceptance:**
  - [x] `AddRelTag("cross_boundary", ...)` emits
        `$lineThickness={palette.cross_boundary.width}`.
  - [x] C4-PlantUML 2.10.0 signature supports `$lineThickness`; no
        minimum-version bump.

### T-1.3 — Vendored `themes/classic.yaml`

- **Status:** done
- **Depends on:** —
- **Acceptance:**
  - [x] `themes/classic.yaml` reproduces the pre-v2.1 default: v1.x palette,
        element `border_width: 2`, cross-boundary width `2`, rectangle
        component/external, `#FFFFFF` canvas, no `font_family`.
  - [x] Theme validates (`d4 theme`-equivalent validation) and renders for
        Mermaid/Draw.io/PlantUML smoke checks.

## Phase 2 — Docs, tests, artifacts, release

### T-2.1 — Docs and spec

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] Spec §4.1 external row and typography/canvas paragraph updated;
        §9/renderer notes mention the classic theme and PlantUML thickness.
  - [x] `theming.md` documents the classic theme and the print recipe;
        compiler contract §8 documents `$lineThickness`; DEC-D4-079/080
        recorded; CHANGELOG updated.

### T-2.2 — Tests and regenerated artifacts

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] Tests: classic theme validation/render smoke, external-fill contrast
        and distinction, PlantUML `$lineThickness` assertion.
  - [x] Payment artifacts and theme-fixture goldens regenerated at `2.3.0`.
  - [x] `./scripts/check.sh` passes.

### T-2.3 — Release `v2.3.0`

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] Version strings, changelog, spec, manifest, and schema descriptions
        agree on `2.3.0`.
  - [x] Full gate and tag CI pass.
  - [x] Tag and GitHub Release published.
  - [x] Release notes state added, changed, and deferred items.
  - [ ] Data-platform adoption note passed in the comms channel.

---

## Done definition

- [x] All tasks done or explicitly deferred.
- [x] Default fill strengthened; cross-boundary width adapter-complete;
      classic theme shipped and documented.
- [x] Spec/docs/artifacts/goldens/tests are updated.
- [x] `./scripts/check.sh` passes.
- [x] `v2.3.0` tagged and released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.3.0>
