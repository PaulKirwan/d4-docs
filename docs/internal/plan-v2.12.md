# Plan: D4 v2.12 — Anatomy Candidate Refinements

**Plan ID:** PLAN-D4-019
**Status:** released — v2.12.0 published
**Author:** Architecture
**Date:** 2026-12-19
**Parent:** [`plan-v2.11.md`](plan-v2.11.md) · [v2.11.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.11.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.12.md`](tasks-v2.12.md)
**Decisions:** DEC-D4-091

## 1. Why v2.12

Verification 056 confirmed the v2.10/v2.11 work and asked for four
refinements: a monochrome-safe class cue for the anatomy candidate, a
declared `display_width` (so `D4-L062` runs), an auto node height from
wrapped label lines so long tech stacks do not force a viewport-breaching
node_height, and long-ID `node_width` docs.

## 2. Scope (shipped in v2.12.0)

- `layout.auto_node_height` / `layout.max_node_height` tokens (opt-in).
- Body-scaled actor label bands (fixes reader-scale vertical overflow).
- Candidate: per-class tints ≥1.05:1 vs canvas, `display_width: 688`,
  `auto_node_height: true`, `max_node_height: 136`.
- `docs/theming.md` `node_width: 340` long-ID guidance; contract §7.1;
  DEC-D4-091; tests; goldens.

## 3. Definition of done

- [x] Four 056 items addressed; pilot snapshot: anatomy-340 0 geometry/0
      density errors, 0 D4-L058, max height 1516 ≤ 1600.
- [x] Docs/tests/gate/CI green; `v2.12.0` released.
