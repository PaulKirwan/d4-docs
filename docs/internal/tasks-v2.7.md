# Tasks: PLAN-D4-016 (v2.7)

**Status:** v2.7.0 (Phase 1) and v2.8.0 (Phase 2) released
**Last updated:** 2026-12-19
**Plan:** [`plan-v2.7.md`](plan-v2.7.md)
**Decisions:** DEC-D4-085 (to record)

## Summary

Budget-aware placement and the generated page template, from pilot reviews
052 (reader-profile blockers) and 050 (page template). The v2.6.1 patch
ships the interim safeguards: no co-located labels, a shared-anchor
compile warning, and the reader profile documented as opt-in pending this
work.

## Phase 1 — Budget-aware placement (052 items 1–5) — **done in v2.7.0**

### T-1.1 — Placement obstacle model scales with the type scale — **done (metrics scaled v2.7.0; full label-aware ladder v2.9.0, DEC-D4-087)**
### T-1.2 — Node width fits the type scale (or wrap cap) — **done (reader node_width 280)**
### T-1.3 — Outer column width cap (`outer_max_width`) — **done**
### T-1.4 — Viewport budget vs type scale — **done (scaled with body size)**
### T-1.5 — Published-bounds D4-L062 — **done (edge-label boxes in bounds; geometry-estimate wording)**

Acceptance gate: the pilot's 21-view model at `node_width: 340` with reader
tokens lints with 0 errors — **verified on the pilot's 21 views: 0 errors at 340 and 240 (v2.9.0); pilot three-theme re-run requested**.

## Phase 2 — Page template (050 items 1–7) — **done in v2.8.0**

### T-2.1 — Titles, metadata, view names — **done (DEC-D4-086)**
### T-2.2 — Table hooks + `templates/publishing/` CSS recipe — **done (d4-docs.css; publishing.md §7)**
### T-2.3 — Column/relationship/note restructuring — **done (flat one-row-per-rel; dropped empty columns; human Kind labels)**
### T-2.4 — Class legend block (also 049 P3.16) — **done (theme-styled chips)**

Phase 2 shipped as v2.8.0 (page template is a feature, hence a minor bump).

## Phase 3 — Docs, release, adoption

Contract/template updates, DEC-D4-085/086, goldens, gate, releases (v2.7.0,
v2.8.0), pilot re-review with contact sheets — **re-verification pending**.

---

## Done definition

- [x] Pilot 21-view model lints clean under the reader profile (verified
      on a read-only copy of their snapshot in v2.9.0/v2.10.0; their own
      three-theme re-run is requested in comms 046).
- [x] Page template items shipped (v2.8.0, refined in v2.10.0); pilot
      re-review requested in comms 046/047.
- [x] Spec/docs/artifacts/goldens/tests are updated.
- [x] `./scripts/check.sh` passes; `v2.7.0` tagged and released (and
      v2.8.0–v2.11.0).
