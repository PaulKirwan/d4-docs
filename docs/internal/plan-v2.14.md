# Plan: D4 v2.14 — Monospace and Padding-Aware Label Width

**Plan ID:** PLAN-D4-021
**Status:** released — v2.14.0 published
**Author:** Architecture
**Date:** 2026-12-20
**Parent:** [`plan-v2.13.md`](plan-v2.13.md) · [v2.13.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.13.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.14.md`](tasks-v2.14.md)
**Decisions:** DEC-D4-093

## 1. Why v2.14

Data-platform independent verification 058 confirmed all six 057 follow-ups
and found that the needed width reported by `D4-L058` under-estimated
monospace ID lines on anatomy themes: 412 px reported for a 73-character ID
still overflowed a real Draw.io render by ~41 px. Two causes: the
sans-serif 6.5 px / 12 px constant applied to a `font-family: monospace`
line at `id_size`, and a fixed 16 px allowance against the candidate's
`node_padding: 12` per side. Two informational notes (vertical estimate
conservatism, the 049 card-height figure) were also recorded.

## 2. Scope (shipped in v2.14.0)

- `d4_model` em advances: sans-serif 0.542 em, monospace 0.6 em; per-line
  `(text, size, monospace)` lines; `label_padding(theme)` per-side inset;
  shared height estimator uses both.
- `D4-L058` parses `font-family: monospace` from spans, passes the theme's
  label padding, and reports `need ≥ ceil(width + 2 × padding) px`.
- `docs/theming.md`: anatomy formula
  `node_width ≥ 0.6 × id_size × longest ID line + 2 × node_padding`,
  0.602 em calibration note, vertical-constant note; linter/compiler
  contracts updated.

## 3. Definition of done

- [x] 058 item 1 fixed; 058 items 2–3 documented; tests
  (`tests/test_label_metrics.py`), docs, decision updated.
- [x] Full gate and CI green; `v2.14.0` released.
