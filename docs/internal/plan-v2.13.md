# Plan: D4 v2.13 — Shared Label Metrics and 057 Follow-ups

**Plan ID:** PLAN-D4-020
**Status:** released — v2.13.0 published
**Author:** Architecture
**Date:** 2026-12-20
**Parent:** [`plan-v2.12.md`](plan-v2.12.md) · [v2.12.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.12.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.13.md`](tasks-v2.13.md)
**Decisions:** DEC-D4-092

## 1. Why v2.13

Independent verification 057 confirmed v2.12.0 and listed six follow-ups:
the auto-height and D4-L058 wrap mismatch, long-ID width formula and
needed-width message, `display_width: 0` silently disabling D4-L062, the
reader-profile hint on 14 px themes, `@arch-rel` in IaC files, and the
over-long-token note.

## 2. Scope (shipped in v2.13.0)

- Shared rendered-text label estimator (`d4_model.label_text_lines` +
  `estimate_label_height`) used by layout auto height and D4-L058; per-line
  font sizes parsed from the artifact spans.
- D4-L058 width warning prints `need ≥ N px`; `display_width` minimum 1;
  D4-L062 split-only hint at body ≥ 14; IaC `@arch-rel` scanning; theming
  long-ID formula and token note.

## 3. Definition of done

- [x] All six 057 items addressed; tests (`tests/test_label_metrics.py`,
  `tests/test_linter.py`); docs and decision updated.
- [x] Full gate and CI green; `v2.13.0` released.
