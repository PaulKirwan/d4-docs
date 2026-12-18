# Plan: D4 v2.3 — Visual/Print Polish

**Plan ID:** PLAN-D4-012
**Status:** released — v2.3.0 published
**Author:** Architecture
**Date:** 2026-12-18
**Parent:** [`plan-v2.2.md`](plan-v2.2.md) · [v2.2.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.2.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.3.md`](tasks-v2.3.md)
**Decisions:** DEC-D4-079, DEC-D4-080

---

## 1. Why v2.3

Data-platform v2.1 adoption feedback (agent-comms 046) accepted the default
visual style with three polish notes: external and component fills are close
and boundary/component share a fill, so a slightly stronger external fill
would help monochrome/print; mono printing finds pale fills and the 1.5px red
cross-boundary edges faint, so a slightly heavier cross-boundary width
(1.75–2) would be a useful option; and a `classic.yaml` theme was offered for
projects that want the pre-v2.1 look. v2.3 delivers all three.

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v2.2** | **Scoped Warning Budgets** | Per-code/per-section warning budgets |
| **v2.3** | **Visual/Print Polish** | Stronger default external fill, cross-boundary width applied by every adapter, vendored `classic.yaml` |
| v2.3+ | Budget dimensions | Per-view/per-subject budgets (planning input only) |

## 3. Objective

- The default theme's external fill is distinct from component and boundary
  fills and stays WCAG AA (≥ 4.5:1) with its text.
- `palette.cross_boundary.width` is applied by **every** diagram adapter:
  Mermaid and Draw.io (already), PlantUML (new, via `AddRelTag
  $lineThickness`), Structurizr (already, rounded thickness).
- A vendored `themes/classic.yaml` reproduces the pre-v2.1 default look
  (v1.x palette, 2px element strokes, rectangle component/external, white
  canvas, no custom font stack) for projects that prefer it.
- Docs and spec describe the new default fill, the print recipe, and the
  classic theme.

## 4. Scope

### In scope

- `tools/d4_theme.py`: default `external.fill` `#F1F5F9` → `#E2E8F0`.
- `tools/d4_compile.py`: PlantUML cross-boundary rel tag gains
  `$lineThickness={cross_boundary.width}`.
- `themes/classic.yaml` shipped at the repository root and documented.
- Spec §4.1/§9, `theming.md`, compiler contract §8, decisions, CHANGELOG,
  version strings to `2.3.0`, regenerated artifacts and goldens.
- Tests: classic theme validation/render smoke, external-fill contrast and
  distinction, PlantUML thickness assertion.

### Out of scope

- Per-view/per-subject warning-budget dimensions (v2.3+ input).
- Icons/logos, theme inheritance, per-sidecar themes.
- Deprecated and cross-boundary colors (feedback: do not lighten further).
- Font bundling/installation for CI (documented fallback is accepted).

## 5. Phases

### Phase 1 — Theme and adapter changes (High)

**Changes:**

- Default external fill `#E2E8F0` (contrast 8.40:1 with `#334155`; distinct
  from component `#F8FAFC` and boundary `#F8FAFC`).
- PlantUML `AddRelTag("cross_boundary", ..., $lineThickness=<width>)` using
  the theme token (C4-PlantUML 2.10.0 supports it; no minimum bump).
- `themes/classic.yaml`: pre-v2.1 palette, element `border_width: 2`,
  cross-boundary width `2`, rectangle component/external shapes, `#FFFFFF`
  canvas, no `font_family`.

**Verification:** theme validation, adapter smoke tests, contrast checks.

### Phase 2 — Docs, tests, artifacts, release (Medium)

**Changes:**

- Spec §4.1 palette row + typography/canvas paragraph, `theming.md` (classic
  theme + print recipe), compiler contract §8 (PlantUML thickness),
  DEC-D4-079/080, CHANGELOG, `2.3.0` version strings.
- Regenerate payment artifacts and theme-fixture goldens; add classic-theme
  tests; full gate and tag CI; release; data-platform adoption note.

**Verification:** full gate and tag CI pass; release published.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | Stronger default external fill; cross-boundary width applied by every adapter | accepted — DEC-D4-079 |
| D2 | The pre-v2.1 look ships as a vendored `themes/classic.yaml` | accepted — DEC-D4-080 |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Default fill change regresses readability | L | M | Contrast verified 8.40:1; payment/data-platform artifacts regenerated and inspected |
| PlantUML `$lineThickness` unsupported in pinned renderer | L | M | Parameter exists in C4-PlantUML 2.10.0+; Structurizr CLI validation unchanged |
| Classic theme drifts from the historical look | M | L | Values copied from the pre-v2.1 compiler contract table; golden smoke test |

## 8. Definition of done

- Default external fill strengthened and AA-compliant.
- Cross-boundary width is theme-driven in all four diagram adapters.
- `themes/classic.yaml` validates, renders, and is documented.
- Spec/docs/artifacts/goldens/tests updated; artifacts regenerated at `2.3.0`.
- Full gate and tag CI pass; `v2.3.0` tagged and released.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
