# Plan: D4 v2.10 — Reader-Profile Consistency and Published Bounds

**Plan ID:** PLAN-D4-017
**Status:** released — v2.10.0 published
**Author:** Architecture
**Date:** 2026-12-19
**Parent:** [`plan-v2.7.md`](plan-v2.7.md) · [v2.9.1 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.9.1)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.10.md`](tasks-v2.10.md)
**Decisions:** DEC-D4-089

## 1. Why v2.10

Data-platform verification 055 confirmed v2.9.1's gate (0 D4-L061 in five
variants, page template complete) and listed nine follow-ups: the outer
width cap stacked columns past the scaled viewport, wide-offset rungs placed
labels 300–500 px from their edge, D4-L058 ignored vertical overflow,
`canvas_size` ignored negative extents, and page-template gaps (empty-column
rule only for Standards, aggregated label/protocol repeated per row, table
wider than the content column).

## 2. Scope (all shipped in v2.10.0, DEC-D4-089)

- Height-aware outer width cap (columns added back before breaching the
  scaled hard-viewport height budget).
- Placement ladder in label heights with fine granularity: standard ±2h
  (full then compact), wide ±4h, escape ±8/16/24h; labels placed
  largest-first; in-bounds preference inside the node-box union.
- D4-L058 vertical fit (estimated wrapped lines vs box height).
- `canvas_size` min..max extents including edge-label boxes.
- Page template: empty columns for every column, per-relationship
  label/protocol/sync/status, constant Sync/Status dropped, table scroll
  wrappers, `.d4-muted code` nowrap.

## 3. Out of scope (next hosted items)

- P2 anatomy candidate themes (contact-sheet re-review), P4 font strategy,
  dark palettes; 050 items 8–11 (pilot-owned publishing recipe items).

## 4. Definition of done

- [x] All nine 055 items addressed; pilot snapshot 0 errors in current and
      reader variants.
- [x] Spec/contracts/theming/linter/publishing docs updated; DEC-D4-089;
      tests; goldens regenerated.
- [x] Full gate, main CI and tag CI green; `v2.10.0` released.
