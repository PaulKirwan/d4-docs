# Tasks: PLAN-D4-016 (v2.7)

**Status:** planned
**Last updated:** 2026-12-19
**Plan:** [`plan-v2.7.md`](plan-v2.7.md)
**Decisions:** DEC-D4-085 (to record)

## Summary

Budget-aware placement and the generated page template, from pilot reviews
052 (reader-profile blockers) and 050 (page template). The v2.6.1 patch
ships the interim safeguards: no co-located labels, a shared-anchor
compile warning, and the reader profile documented as opt-in pending this
work.

## Phase 1 — Budget-aware placement (052 items 1–5)

### T-1.1 — Placement obstacle model scales with the type scale
### T-1.2 — Node width fits the type scale (or wrap cap)
### T-1.3 — Outer column width cap (`outer_max_width`)
### T-1.4 — Viewport budget vs type scale
### T-1.5 — Published-bounds D4-L062 (or explicit geometry-only wording)

Acceptance gate: the pilot's 21-view model at `node_width: 340` with reader
tokens lints with 0 errors.

## Phase 2 — Page template (050 items 1–7)

### T-2.1 — Titles, metadata, view names
### T-2.2 — Table hooks + `templates/publishing/` CSS recipe
### T-2.3 — Column/relationship/note restructuring
### T-2.4 — Class legend block (also 049 P3.16)

## Phase 3 — Docs, release, adoption

Contract/template updates, DEC-D4-085, goldens, gate, release, pilot
re-review with contact sheets.

---

## Done definition

- [ ] Pilot 21-view model lints clean under the reader profile.
- [ ] Page template items shipped and re-reviewed.
- [ ] Spec/docs/artifacts/goldens/tests are updated.
- [ ] `./scripts/check.sh` passes; `v2.7.0` tagged and released.
