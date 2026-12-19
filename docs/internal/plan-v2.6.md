# Plan: D4 v2.6 — Reader-First Sizing

**Plan ID:** PLAN-D4-015
**Status:** released — v2.6.0 published
**Author:** Architecture
**Date:** 2026-12-19
**Parent:** [`plan-v2.5.md`](plan-v2.5.md) · [v2.5.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.5.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.6.md`](tasks-v2.6.md)
**Decisions:** DEC-D4-084

---

## 1. Why v2.6

Data-platform review 049 (§B) measured the largest single problem: at a
688 px docs column the generated diagrams render at a median 0.34 scale, so
a 12 px body lands at ≈ 4 px, and the linter's readability budget is
computed from Draw.io geometry only, so every render passes. P1 asked for a
reader profile, a display-width provenance field, and an effective-font-size
lint rule. v2.6 delivers exactly those; the page template (050 items 1–7)
and anatomy redesign (P2) follow in v2.7 with the pilot's re-review loop.

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v2.5** | **Adapter Visual Parity** | One anatomy/palette/label budget in all adapters |
| **v2.6** | **Reader-First Sizing** | Reader profile theme, display-width provenance, D4-L062 effective-font budget |
| v2.7 | Page template + anatomy | 050 D4 items 1–7; P2 candidates re-reviewed with contact sheets |

## 3. Objective

- The declared display width is part of artifact provenance.
- The linter enforces the review's ≥ 9 px effective body font bar at that
  width, with label metrics scaled to the theme body size.
- A shipped `themes/reader.yaml` profile makes the reader-first setting one
  line for publishers.

## 4. Scope

### In scope

- `layout.display_width` theme token (additive); `themes/reader.yaml`.
- Provenance ` display-width=<n>` header field + linter header verification.
- Linter `D4-L062` (warning) effective-font budget; body-size-scaled label
  metrics in `d4_geometry`.
- Contract docs (§5 header, linter diagnostics, theming tokens), DEC-D4-084,
  CHANGELOG, versions to `2.6.0`, regenerated artifacts, tests.

### Out of scope (PLAN-D4-016, v2.7)

- 050 D4 page-template items 1–7; publishing CSS recipe.
- P2 anatomy redesign candidates; per-adapter legends (P3.16); font
  strategy (P4).
- Parsing committed rendered SVGs to extend the budget to PlantUML/
  Structurizr/Mermaid natural sizes.

## 5. Phases

### Phase 1 — Token, header, and lint rule — **done**

`layout.display_width`, header field, header drift check, D4-L062,
body-size-scaled geometry metrics.

### Phase 2 — Reader profile theme, docs, tests, release — **done**

`themes/reader.yaml`, theming/linter/compiler contract updates, DEC-D4-084,
tests, goldens, gate, release.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | Reader-first sizing via declared display width + shipped profile + D4-L062 budget | accepted — DEC-D4-084 |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Dense views warn even under the reader profile | H | M | Warning-level by design; splitting the view is the fix (D4-L057) |
| Adopting the profile changes artifacts | M | L | Opt-in per theme; classic/default unchanged |
| Header field breaks older linters | L | H | Header change ships with matching linter; vendored pairs update together |

## 8. Definition of done

- Display width recorded in provenance and verified by the linter.
- D4-L062 fires on wide views under a declared width and passes narrow ones.
- Contract/decisions/changelog updated; artifacts regenerated at `2.6.0`.
- Full gate and tag CI pass; `v2.6.0` tagged and released.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
