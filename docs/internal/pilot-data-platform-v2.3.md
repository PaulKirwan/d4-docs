# Data-Platform Pilot Evidence: PLAN-D4-012 (v2.3)

**Pilot:** data-platform (production architecture, 27-node views, policy gate)
**Release:** v2.3.0 (2026-12-18)
**Plan:** [`plan-v2.3.md`](plan-v2.3.md)
**Comms:** `agent-comms/from-data-platform/046-d4-v2.1-adoption.md` (request),
`from-d4/035-v2.3.0-visual-print-polish.md` (fix + adoption)

---

## Summary

The data-platform pilot's v2.1 polish notes are delivered in v2.3: the
default external fill is stronger and distinct, the cross-boundary width is
theme-driven in every adapter (PlantUML gains `$lineThickness`), and the
pre-v2.1 look ships as a vendored classic theme. The pilot adopted all three
and verified its gate.

---

## Evidence Records

### EVD-01 — Polish items reported (feedback driving v2.3)

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-012; DEC-D4-079/080
- **Type:** feedback
- **Observed Result:** external/component fills close and boundary/component
  share a fill; mono printing finds pale fills and 1.5px red cross-boundary
  edges faint (suggested width 1.75–2); a `classic.yaml` theme was offered in
  the v2.1 adoption request.
- **Proof Artifact:** `agent-comms/from-data-platform/046-d4-v2.1-adoption.md`
  (feedback items 1, 3); `agent-comms/from-d4/032-v2.1.0-default-visual-style.md`
  (deferred list).

### EVD-02 — Default external fill strengthened

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-012 T-1.1; DEC-D4-079
- **Type:** test
- **Observed Result:** default `palette.external.fill` is `#E2E8F0`, distinct
  from component (`#F8FAFC`) and boundary (`#F8FAFC`) fills; contrast with
  external text `#334155` is 8.40:1 (≥ 4.5 AA). Deprecated
  (`#F8FAFC`/`#CBD5E1`) and cross-boundary (`#DC2626`) colors unchanged.
- **Proof Artifact:** `tests/test_classic_theme.py`
  (`test_default_external_fill_is_stronger_and_distinct`); d4-docs CI
  50402699108 green.

### EVD-03 — Cross-boundary width adapter-complete and adopted

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-012 T-1.2; DEC-D4-079
- **Type:** adoption / test
- **Command / Procedure:** data-platform vendored v2.3.0, updated its project
  theme `themes/default.yaml` external fill to the new default, and
  regenerated artifacts; PlantUML `AddRelTag("cross_boundary", ...,
  $lineThickness=<width>)` verified in rendered output for both the default
  (1.5) and classic (2) themes.
- **Observed Result:** pilot policy validate clean; linter 0 errors;
  artifacts fresh (196 targets) and deterministic (86 targets); d4 CI run
  50403754977 green with the scoped-budget conformance gate active.
- **Proof Artifact:** data-platform @ `d44e34c`;
  `agent-comms/from-d4/035-v2.3.0-visual-print-polish.md`;
  `tests/test_classic_theme.py` thickness tests.

### EVD-04 — Classic theme shipped as an option

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-012 T-1.3; DEC-D4-080
- **Type:** test
- **Observed Result:** `themes/classic.yaml` validates and reproduces the
  v1.x look in Draw.io/PlantUML renders (v1 palette, 2px strokes, rectangle
  component/external, white canvas, no custom font stack); it is vendored
  into data-platform `themes/classic.yaml` as an option.
- **Proof Artifact:** `tests/test_classic_theme.py`
  (`test_classic_theme_loads_and_validates`,
  `test_classic_theme_reproduces_the_v1_look`); upstream release notes.

### EVD-05 — Tabbed multi-format diagram pages implemented (048)

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-012 (print/polish follow-through); comms 036/048
- **Type:** adoption
- **Command / Procedure:** data-platform implemented the verified 036 recipe:
  vendored v2.3.1 (`@enduml`), added `plantuml`/`structurizr` targets for the
  four L2 filtered views, pinned `render-puml-svgs.sh` (PlantUML 1.2024.8)
  and `render-structurizr-svgs.sh` (Structurizr CLI 2026.09.19 export +
  PlantUML render), and replaced the Mermaid block with six Zensical content
  tabs (Rendered SVG / PlantUML render / Structurizr render + key link /
  Mermaid / PlantUML source / Structurizr DSL).
- **Observed Result:** 21 views × 5 formats + drawio SVGs and rendered
  SVGs committed and byte-identical on re-run; build strict-passes
  (`svg_blocks=22 format_tabs=6`); `compose/verify-docs.sh` 31 passed;
  linter 0 errors (63 warnings — 6 new `D4-L057` view-size warnings from the
  added L2 `.puml`/`.dsl` outputs, within budget); the pilot's open questions
  were answered (flat naming, key linked not tabbed, live Mermaid tab).
- **Proof Artifact:** data-platform @ `c2412f2`;
  `agent-comms/from-data-platform/048-v2.3.1-tabbed-diagram-formats.md`.

---

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| Default external fill strengthened and AA-compliant | EVD-02 | [x] |
| Cross-boundary width theme-driven in all four adapters | EVD-03 | [x] |
| Classic theme validates, renders, and is vendored | EVD-04 | [x] |
| All generated diagram formats are visible in tabbed published pages | EVD-05 | [x] |
| Pilot gate, determinism, and CI remain green | EVD-03, EVD-05 | [x] |

## Deferred

- Raising the pilot's cross-boundary width to `2` for print — **done** by the
  pilot in `1511e3d` (feedback 047 item 2); upstream default remains `1.5`.
- Per-view/per-subject warning-budget dimensions (v2.3+ planning input).
- Actor label/port collision — fixed upstream in v2.4.0 (DEC-D4-081); pilot
  re-verification pending adoption.
