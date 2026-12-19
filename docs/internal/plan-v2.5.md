# Plan: D4 v2.5 — Adapter Visual Parity

**Plan ID:** PLAN-D4-014
**Status:** released — v2.5.0 published
**Author:** Architecture
**Date:** 2026-12-19
**Parent:** [`plan-v2.4.md`](plan-v2.4.md) · [v2.4.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.4.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v2.5.md`](tasks-v2.5.md)
**Decisions:** DEC-D4-083

---

## 1. Why v2.5

Data-platform reviews 049/050 audited all 84 committed SVGs across four
renderers at page/mobile/print scale. The diagrams are correct and
traceable, but the four adapters draw one model in four visual languages:
PlantUML renders the L1 system in the C4 default blue, leaks tag ids as
stereotypes and raw enums as technology lines, draws relationship labels in
a serif face wrapped at ~20 characters; Structurizr renders sidecar
description prose inside every element; Mermaid ignores the D4 boundary
style on clusters; and only Draw.io applies the label truncation budget.
The reviews' P3 (one visual contract across adapters) and P1 item 2
(truncation everywhere) are concrete, verifiable adapter defects — v2.5
fixes them. The reader-profile (P1), anatomy redesign (P2), legends, and
fonts are deferred to the next round with the pilot's re-review loop.

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v2.4** | **Actor Slot Labels** | Ports/labels clear actor text |
| **v2.5** | **Adapter Visual Parity** | Same model, same anatomy, same label budget in all adapters |
| v2.6 | Reader profile + page template | P1 sizing/lint, P2 anatomy iteration, 050 page-template items |

## 3. Objective

- PlantUML elements render with the D4 palette (tagged system/boundary), no
  leaked tag ids or raw enums, the same four-part label anatomy as Draw.io,
  the theme font on relationship labels, and the shared label truncation
  budget.
- Structurizr elements render without sidecar prose; relationship labels use
  the shared truncation budget.
- Mermaid boundary clusters render with the D4 boundary palette; edge labels
  honor the truncation budget.
- Draw.io output is unchanged (it already had all of this).

## 4. Scope

### In scope

- `tools/d4_compile.py`:
  - PlantUML: `d4_system` element tag (system + boundary, deprecated-aware),
    `hide stereotype`, four-part creole labels from `node_parts`, empty tech
    param (stereotype moves into the label), truncated multi-line
    relationship labels, explicit arrow-label font.
  - Structurizr: no description in element declarations; truncated
    relationship labels.
  - Mermaid: explicit `style <boundary>` line for L2/L3 clusters; truncated
    edge labels.
  - Shared truncation: `edge_label_lines` in `d4_model` (moved from the
    Draw.io helpers); all adapters consume it.
- Compiler contract §6/§8/§9; DEC-D4-083; CHANGELOG; version strings to
  `2.5.0`; regenerated artifacts and goldens; tests; docker render spikes.

### Out of scope (next round, v2.6, with pilot re-review)

- Reader profile/`max_width` token, effective-font-size lint rule,
  display-width provenance (P1 items 1, 3, 4).
- Node anatomy redesign: title alignment, ID badge styling, chip edge
  labels, avatar actors, connector/arrowhead restyle, emoji replacement
  (P2 items 5–10).
- Class legends for every adapter (P3 item 16).
- Font strategy (P4).
- Generated-page template (050 D4 items 1–7) and the pilot's publishing
  recipe items (050 items 8–11, which the pilot owns).

## 5. Phases

### Phase 1 — PlantUML parity (High)

**Changes:** `d4_system` tag + `hide stereotype` + creole four-part labels +
truncated rel labels + arrow font. Verified by docker render spikes
(tag-id leaks disappear, system box uses the D4 palette, bold/italic
anatomy renders).

### Phase 2 — Structurizr and Mermaid parity (High)

**Changes:** Structurizr drops element descriptions; Mermaid emits the
boundary `style` line; both consume the shared truncation budget.

### Phase 3 — Docs, tests, artifacts, release (Medium)

**Changes:** contract updates, DEC-D4-083, CHANGELOG, versions, goldens,
gate, release, comms 039, pilot evidence.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | All adapters share one label anatomy and one truncation budget | accepted — DEC-D4-083 |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| C4 stereotype hiding breaks legend text | L | M | `hide stereotype` verified in docker spike; legend unaffected |
| Mermaid `<br/>` labels depend on htmlLabels | M | M | Default mermaid config has htmlLabels on; Zensical default confirmed |
| Structurizr positional args shift when description is dropped | M | H | Keep the positional slot with an empty string; contract §9 updated |
| Truncation changes linter ID expectations | L | M | Prefix groups keep every relationship ID visible (existing drawio contract) |

## 8. Definition of done

- All four adapters render one anatomy, one palette, one label budget.
- Spike evidence: PlantUML renders with D4 tags and no leaks.
- Contract/decisions/changelog updated; artifacts regenerated at `2.5.0`.
- Full gate and tag CI pass; `v2.5.0` tagged and released.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
