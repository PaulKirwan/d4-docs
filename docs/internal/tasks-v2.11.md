# Tasks: PLAN-D4-018 (v2.11)

**Status:** released — v2.11.0 published
**Last updated:** 2026-12-19
**Plan:** [`plan-v2.11.md`](plan-v2.11.md)
**Decisions:** DEC-D4-090

## Summary

Optional anatomy/edge presentation tokens and the opt-in
`themes/anatomy-candidate.yaml` for the pilot's P2 contact-sheet review.

## Tasks

### T-1.1 — Schema and theme validation — **done**
- [x] `typography.id_size`, `palette.id_text`, `layout.label_align`,
      `layout.node_padding`, `edges.stroke`, `edges.width`,
      `edges.label_background`, `edges.label_border` in the theme schema.
- [x] `palette.id_text` contrast validated against the canvas; unsupported
      token warnings updated for Mermaid/PlantUML/Structurizr.

### T-1.2 — Draw.io anatomy rendering — **done**
- [x] Styled spans (ID, title, stereotype, standards) when anatomy tokens
      are set; plain labels otherwise.
- [x] `align=left;spacingLeft/Right=<pad>` when left-aligned; connector
      stroke/width; label background/border.

### T-1.3 — Candidate theme — **done**
- [x] `themes/anatomy-candidate.yaml` (white cards on `#F1F5F9`, accent hue
      per class, muted ID/title, chip labels, slate connectors).
- [x] Tests: `tests/test_anatomy_theme.py` (5 tests).

### T-1.4 — Docs, release, review request — **done**
- [x] Theming/contract docs, DEC-D4-090, changelog, spec row, goldens.
- [x] Gate and CI green; `v2.11.0` released; contact-sheet review request
      passed to the pilot.

---

## Done definition

- [x] Candidate tokens and theme available without changing defaults.
- [x] Docs/tests/gate/CI green; `v2.11.0` released.
