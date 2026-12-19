# Tasks: PLAN-D4-017 (v2.10)

**Status:** released — v2.10.0 published
**Last updated:** 2026-12-19
**Plan:** [`plan-v2.10.md`](plan-v2.10.md)
**Decisions:** DEC-D4-089

## Summary

All nine follow-ups from data-platform verification 055, shipped in
v2.10.0: reader-profile consistency (height-aware outer cap, label-height
placement ladder with in-bounds preference), D4-L058 vertical fit,
published-bounds `canvas_size`, page-template fixes.

## Phase 1 — Reader-profile consistency (052 items 3+4)

### T-1.1 — Height-aware outer width cap — **done**
### T-1.2 — Placement ladder in label heights, fine offsets, largest-first,
in-bounds preference — **done**
### T-1.3 — D4-L058 vertical fit — **done**
### T-1.4 — `canvas_size` min..max extents — **done**

## Phase 2 — Page template (055 items 7–9)

### T-2.1 — Empty-column rule for every column — **done**
### T-2.2 — Per-relationship label/protocol/sync/status rows — **done**
### T-2.3 — Constant Sync/Status dropped — **done**
### T-2.4 — `d4-table-wrap` scroll wrappers + `.d4-muted code` nowrap — **done**

## Phase 3 — Docs, tests, release

### T-3.1 — Contracts, decisions, changelog, goldens — **done**
### T-3.2 — Tests (cap budget, D4-L058 vertical, negative extents, page
template rules) — **done**
### T-3.3 — Release `v2.10.0` and pilot re-verification request — **done**

---

## Done definition

- [x] 055 items addressed; pilot snapshot verified 0 errors across variants.
- [x] Gate and CI green; `v2.10.0` released.
