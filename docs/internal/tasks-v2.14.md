# Tasks: PLAN-D4-021 (v2.14)

**Status:** released — v2.14.0 published
**Last updated:** 2026-12-20
**Plan:** [`plan-v2.14.md`](plan-v2.14.md)
**Decisions:** DEC-D4-093

## Tasks

### T-1.1 — Monospace advance and padding-aware width — **done**
- [x] `d4_model` em advances, per-line `(text, size, monospace)`,
      `label_padding(theme)`; layout auto height and D4-L058 share them.
- [x] D4-L058 parses `font-family: monospace` spans and passes theme label
      padding; needed width includes `2 × node_padding`.

### T-1.2 — Docs, tests, release — **done**
- [x] Theming anatomy formula, 0.602 em calibration note, vertical-constant
      note; linter/compiler docs; DEC-D4-093; plan/tasks.
- [x] Tests: `test_label_metrics.py` (8) covering anatomy monospace+padded
      width, linter padding threading, per-line monospace marking, padding
      scaling; gate and CI green.
- [x] `v2.14.0` released; comms 050.

---

## Done definition

- [x] 058 item 1 fixed; items 2–3 documented.
- [x] Docs/tests/gate/CI green; `v2.14.0` released.
