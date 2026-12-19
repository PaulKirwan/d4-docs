# Tasks: PLAN-D4-015 (v2.6)

**Status:** v2.6.0 released; pilot adoption requested
**Last updated:** 2026-12-19
**Plan:** [`plan-v2.6.md`](plan-v2.6.md)
**Decisions:** DEC-D4-084

## Summary

Reader-first sizing from review 049 (P1): `layout.display_width` token,
` display-width=<n>` provenance field, D4-L062 effective-font budget, and the
shipped `themes/reader.yaml` profile.

## Tasks

### T-1 — Token, header, and header verification

- **Status:** done
- **Acceptance:**
  - [x] `layout.display_width` added to the theme schema (default absent).
  - [x] Provenance header gains ` display-width=<n>` when declared
        (contract §5); HEADER_RE/check_header verify it against the theme
        (D4-L020 on drift, both directions).

### T-2 — D4-L062 and body-size-scaled label metrics

- **Status:** done
- **Acceptance:**
  - [x] D4-L062 warning when `body_size × display_width / natural width < 9`
        for Draw.io artifacts under a declared width.
  - [x] `d4_geometry.geometry_findings` scales the 6.5 px character width and
        16 px line height with the theme body size; the linter passes the
        theme's body size (existing calls unchanged at 12 px).

### T-3 — Reader profile theme

- **Status:** done
- **Acceptance:**
  - [x] `themes/reader.yaml`: body 14 / title 18, wrap 1100,
        display_width 688; documented in `theming.md`.

### T-4 — Docs, tests, artifacts, release

- **Status:** done
- **Acceptance:**
  - [x] `tests/test_reader_profile.py` (5 tests): header field on/off,
        budget warning and pass cases, header drift; full gate passes.
  - [x] Contract/decision/changelog/spec rows updated; PLAN-D4-015 indexed.
  - [x] Reference artifacts and goldens regenerated at `2.6.0`.
  - [x] Full gate and tag CI pass; `v2.6.0` tagged and released.
  - [x] Comms 040 with adoption request; pilot evidence updated.

---

## Done definition

- [x] Reader-first sizing is measurable and enforceable at the standard level.
- [x] Spec/docs/artifacts/goldens/tests are updated.
- [x] `./scripts/check.sh` passes.
- [x] `v2.6.0` tagged and released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.6.0>
