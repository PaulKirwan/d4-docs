# Tasks: PLAN-D4-020 (v2.13)

**Status:** released — v2.13.0 published
**Last updated:** 2026-12-20
**Plan:** [`plan-v2.13.md`](plan-v2.13.md)
**Decisions:** DEC-D4-092

## Tasks

### T-1.1 — Shared label wrap estimator — **done**
- [x] `label_text_lines` / `estimate_label_height` in `d4_model`; layout
      auto height and D4-L058 both use them; per-line font sizes.
- [x] D4-L058 width reports needed width and uses rendered sizes.

### T-1.2 — Small fixes — **done**
- [x] `display_width` schema minimum 1.
- [x] D4-L062 split-only hint for body ≥ 14.
- [x] `@arch-rel` scanned in `--iac` roots.

### T-1.3 — Docs, tests, release — **done**
- [x] Theming long-ID formula and over-long-token note; linter/compiler/scan
      docs; DEC-D4-092; plan/tasks.
- [x] Tests: `test_label_metrics.py` (5), IaC annotation test in
      `test_linter.py`; gate and CI green.
- [x] `v2.13.0` released; comms 049.

---

## Done definition

- [x] All six 057 items addressed.
- [x] Docs/tests/gate/CI green; `v2.13.0` released.
