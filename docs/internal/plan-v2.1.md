# Plan: D4 v2.1 — Modern Default Visual Style

**Plan ID:** PLAN-D4-010
**Status:** v2.1.0 released; v2.1.1 actor-glyph patch in progress
**Author:** Architecture
**Date:** 2026-12-18
**Parent:** [`plan-v2.0.md`](plan-v2.0.md) · [v2.0.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.0.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.1.md`](tasks-v2.1.md)
**Decisions:** DEC-D4-075–076

---

## 1. Why v2.1

The default diagram style was legible but visually dated. v2.1 refreshes the
**default** presentation only:

- a softer, more legible palette with clearer visual hierarchy;
- a modern sans-serif font stack applied consistently across adapters;
- rounded component/external nodes and a light canvas;
- softer border widths and cross-boundary prominence while keeping semantic
  invariants.

Projects can still override every token in a `d4.theme.yaml`; custom themes and
existing artifacts remain supported. No sidecar schema change.

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v2.0** | **Consolidation** | Governance policy, risk tiers, operational conformance |
| **v2.1** | **Modern Default Visual Style** | Default palette/typography/shapes/canvas and consistent adapter application |

## 3. Objective

- The built-in default theme has a modern, readable presentation.
- Typography and canvas tokens are applied consistently for default and custom
  themes, not only custom themes.
- Existing custom themes still work unchanged; the fixture theme keeps its own
  presentation.
- Reference artifacts and goldens are regenerated; docs and spec describe the
  new default visual contract.

## 4. Scope

### In scope

- `tools/d4_theme.py` default tokens.
- Adapter application of `typography.font_family`, `typography.body_size`, and
  `canvas.background` for the default theme.
- Default `shapes.component` / `shapes.external` rounded rectangles.
- Spec §4.1 palette/typography/canvas, theming docs, quick reference, tests,
  payment/minimal artifacts, goldens, release `v2.1.0`.

### Out of scope

- New theme schema fields, icons/logos, theme inheritance beyond `default`,
  or per-sidecar themes.
- Layout token changes; the layered layout remains v1.3.
- Semantic visual contract, IDs, anatomy, status suffixes, cross-boundary lock,
  async dashes, or linter diagnostics.
- Data-platform pilot/adoption request; this is a D4-internal visual patch.

## 5. Phases

### Phase 1 — Default theme tokens (High) — **done**

- Update the default palette, typography stack, rounded shapes, and canvas.
- Apply `typography.font_family`, `typography.body_size`, and
  `canvas.background` consistently in Mermaid, Draw.io, and PlantUML.
- Keep custom-theme behavior and warnings unchanged where a token is unsupported.

**Verification:** default Mermaid/Draw.io/PlantUML artifacts carry the new font
stack and canvas; custom fixture goldens are unchanged apart from the fixture’s
own tokens.

### Phase 2 — Docs, tests, artifacts, release (Medium) — **done**

- Update spec §4.1 and theming docs for the new default look.
- Update default-theme tests and regenerate payment/minimal artifacts and
  goldens.
- Bump versions to `2.1.0`, add changelog, tag and release.

**Verification:** full gate and tag CI pass; release published.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | v2.1 modernizes the default visual style without schema/model change | accepted — DEC-D4-075 |
| D2 | Default typography/canvas tokens are applied by adapters, not only custom themes | accepted — DEC-D4-076 |
| D3 | Draw.io actor glyphs render at a fixed size with a companion label cell | accepted — DEC-D4-077 (v2.1.1) |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Default style change regresses readability | M | M | Keep layout unchanged; regenerate and run linter/gate |
| Custom themes inherit unintended tokens | M | M | Fixture theme overrides all presentation classes; tests cover |
| Renderer-specific font behavior | M | M | Use a robust sans-serif stack; fallbacks remain |
| Scope creep into icons/logos | M | H | Explicit out-of-scope list; no schema change |

## 8. Definition of done

- Default theme tokens updated and applied consistently.
- Spec and docs describe the new default visual style.
- Payment/minimal artifacts and goldens are refreshed.
- Existing custom-theme behavior is preserved.
- Full gate and tag CI pass.
- `v2.1.0` is tagged and released.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
