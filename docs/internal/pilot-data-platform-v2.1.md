# Data-Platform Pilot Evidence: PLAN-D4-010 (v2.1 / v2.1.1)

**Pilot:** data-platform (production architecture, 27-node views, policy gate)
**Releases:** v2.1.0 (2026-12-18), v2.1.1 (2026-12-18)
**Plan:** [`plan-v2.1.md`](plan-v2.1.md)
**Comms:** `agent-comms/from-d4/032-v2.1.0-default-visual-style.md` (request),
`from-data-platform/046-d4-v2.1-adoption.md` (feedback),
`from-d4/033-v2.1.1-actor-glyph-fix.md` (fix + adoption)

---

## Summary

The data-platform pilot adopted the v2.1 default visual style with no renderer
issues other than stretched person actors in Draw.io, which the v2.1.1 patch
fixes. The pilot confirms the default style works on large real views and that
the actor fix preserves routing and diagnostics.

---

## Evidence Records

### EVD-01 — v2.1 default style adopted with default theme

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-010; feedback `046-d4-v2.1-adoption.md`
- **Type:** adoption
- **Command / Procedure:** data-platform vendored D4 v2.1.0 and regenerated
  all architecture artifacts with `theme_name=default`
  (`theme-sha256=682e77d6…`).
- **Observed Result:** L1/L2/L3 Draw.io, Mermaid, PlantUML, Structurizr, and
  Markdown all render with the v2.1 palette/typography/canvas; no renderer
  issues reported other than the actor note below; the 27-node L2-telemetry
  view stays within its warning budget.
- **Proof Artifact:** data-platform @ `ec9aca1`;
  `agent-comms/from-data-platform/046-d4-v2.1-adoption.md`.

### EVD-02 — Stretched actors reported (feedback driving v2.1.1)

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-010 (v2.1.1 patch); DEC-D4-077
- **Type:** feedback
- **Observed Result:** person actors in `.drawio` output rendered "very wide
  and stretched" (340×100 layout boxes stretch `umlActor`, which paints across
  its whole cell). Additional notes: external fill could be stronger and a
  print-friendly cross-boundary width (~1.75–2) would help — both deferred to
  v2.3 visual/print polish.
- **Proof Artifact:** `agent-comms/from-data-platform/046-d4-v2.1-adoption.md`.

### EVD-03 — v2.1.1 actor fix adopted and verified

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-010 (v2.1.1); DEC-D4-077
- **Type:** adoption / test
- **Command / Procedure:** data-platform vendored the v2.1.1 compiler/linter,
  regenerated all artifacts, then ran the geometry checker, linter,
  `compile-all --check`, and the determinism check.
- **Observed Result:** actors render at a fixed 40×80 draw.io-native size
  centered in their slots with the label in a companion `l-<id>` cell; edge
  routing unchanged. Geometry findings across all `.drawio` artifacts = 0;
  linter = 0 errors (57 warnings within budget); `compile-all --check` = 196
  targets fresh; determinism = 86 targets byte-identical.
- **Proof Artifact:** data-platform @ `8adfa21`;
  `agent-comms/from-d4/033-v2.1.1-actor-glyph-fix.md`.
- **Notes:** no theme change, so the pilot's `theme-sha256` pin stays valid;
  no migration was needed.

### EVD-04 — d4-docs gate and release

- **Date:** 2026-12-18
- **Author:** Architecture
- **Traceability:** PLAN-D4-010 (v2.1.1)
- **Type:** test / lint
- **Command / Procedure:** `python3 -m pytest tests/ -q`; `./scripts/check.sh`;
  `python3 scripts/check-doc-links.py`.
- **Observed Result:** `393 passed`; `All D4 checks passed.`; `checked 128
  files; broken links: 0`.
- **Proof Artifact:** main CI
  <https://github.com/PaulKirwan/d4-docs/actions/runs/50390282697> and tag CI
  <https://github.com/PaulKirwan/d4-docs/actions/runs/50390660557> green;
  release <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.1.1>;
  regression suite `tests/test_drawio_actors.py` (5 tests).

---

## Acceptance Criteria Coverage

| Criterion | Evidence IDs | Covered? |
| :--- | :--- | :--- |
| Default visual style is adopted on a real large-view project | EVD-01 | [x] |
| Adoption feedback is triaged into a patch or planned release | EVD-02 | [x] |
| Actor fix preserves routing, labels, and diagnostics on real views | EVD-03 | [x] |
| Full gate, determinism, and CI remain green | EVD-04 | [x] |

## Deferred

- Stronger external fill, print-friendly cross-boundary width, and an optional
  `classic.yaml` theme (v2.3 visual/print polish).
- Scoped warning budgets from 045 feedback (v2.2 planning input).
