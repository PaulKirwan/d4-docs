# Plan: D4 v2.11 — Anatomy Candidate

**Plan ID:** PLAN-D4-018
**Status:** released — v2.11.0 published
**Author:** Architecture
**Date:** 2026-12-19
**Parent:** [`plan-v2.10.md`](plan-v2.10.md) · [v2.10.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.10.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.11.md`](tasks-v2.11.md)
**Decisions:** DEC-D4-090

## 1. Why v2.11

Review 049 (P2) asked for candidate themes to review on contact sheets
before any default change: reader-first anatomy (small muted ID, larger
title), class-separated fills, chip edge labels, muted connectors. This
release adds the optional theme tokens that let a theme express that, and
ships the candidate theme — opt-in only, defaults unchanged.

## 2. Scope (shipped in v2.11.0)

- Tokens: `typography.id_size`, `palette.id_text`, `layout.label_align`,
  `layout.node_padding`, `edges.stroke`, `edges.width`,
  `edges.label_background`, `edges.label_border`.
- Draw.io applies styled anatomy spans, left alignment/padding, connector
  styling, and edge-label background/border when anatomy tokens are set;
  themes without them render byte-identically.
- `palette.id_text` contrast validated (≥ 3:1 vs canvas).
- `themes/anatomy-candidate.yaml` (white cards on `#F1F5F9`, accent hue per
  class, muted ID/title anatomy, chip edge labels, slate connectors).
- Tests, schema, theming/contract docs, DEC-D4-090.

## 3. Deferred

- Default switch to the candidate (awaiting the pilot's contact-sheet
  review); P4 font strategy; ΔE/canvas-distinctness loader rule (the modern
  default intentionally shares the canvas fill with components).

## 4. Definition of done

- [x] Tokens schema-validated and applied by Draw.io; unsupported-token
      warnings for other adapters.
- [x] Candidate theme validates and renders; default output unchanged.
- [x] Docs/tests/goldens/gate/CI green; `v2.11.0` released.
