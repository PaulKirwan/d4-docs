# Changelog

All notable changes to D4 are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.15.0] — 2026-12-20

**Status:** released. Tag `v2.15.0`.

The v2.15 release delivers the shape-level P2 anatomy items in consumer
priority order (057), all opt-in on the candidate theme; the default and
classic themes are unchanged. The sidecar schema remains `1.0`.

### Added

- **Avatar actors (057 priority 1).** New `shapes.person: avatar` renders a
  fixed 40×48 filled avatar glyph (inline SVG badge in the class
  fill/stroke/text colours, no external asset) with the companion `l-<id>`
  label cell below; slot height is `max(node_height, 48 + lines × 16)`.
- **Boundary header band and title chip (057 priority 2).** New
  `shapes.system_boundary: header_band` and optional
  `palette.<class>.band_fill` emit a native Draw.io swimlane whose 36 px
  header band occupies the layout's reserved title strip; the title is a
  padded chip (class fill/stroke/text, shared radius) that wraps with the
  label. Geometry is identical to the default theme.
- **Shared radius scale and flat datastore/cache cards (057 priority 3).**
  New `shapes.corner_radius` (px) applies one absolute radius
  (`absoluteArcSize=1;arcSize=<r>`) to all `rounded_rectangle` shapes and the
  boundary/swimlane; `rounded_rectangle` is now also valid for
  `datastore`/`cache`/`queue`.
- **Candidate theme.** Sets `person: avatar`, `system_boundary: header_band`
  with `band_fill: "#E2E8F0"`, `datastore`/`cache: rounded_rectangle`, and
  `corner_radius: 10`.
- **Docs.** Theming shape-token reference and candidate notes, compiler
  contract §7.1/§7.2, and the 059 measured render-inset calibration note
  (14 px left inset / inner box width − 26 px vs the 24 px allowance).

## [2.14.0] — 2026-12-20

**Status:** released. Tag `v2.14.0`.

The v2.14 release addresses the follow-up from data-platform independent
verification 058. The sidecar schema remains `1.0`.

### Fixed

- **Monospace and padding-aware width estimate (058 item 1):**
  `D4-L058` and the shared label-height estimator now use 0.6 em per
  character for lines rendered monospace (anatomy ID lines) instead of the
  sans-serif 0.542 em constant, and the inner allowance is
  `2 × layout.node_padding` for left-aligned labels (24 px for the anatomy
  candidate) instead of a fixed 16 px. A 73-character ID at `id_size: 10`,
  `node_padding: 12` now reports `need ≥ 462 px`; default and reader themes
  are unchanged.
- **Docs:** `docs/theming.md` gives the anatomy formula
  `node_width ≥ 0.6 × id_size × longest ID line + 2 × node_padding` with the
  0.602 em monospace calibration note, documents the 1.333 em vertical
  estimate constant as deliberately conservative vs the renderer's 1.2
  line-height (058 item 2), and notes the node_width context for the
  049 card height figure (058 item 3).

## [2.13.0] — 2026-12-20

**Status:** released. Tag `v2.13.0`.

The v2.13 release addresses the six follow-ups from data-platform
independent verification 057. The sidecar schema remains `1.0`.

### Fixed

- **Shared label-wrap estimator (057 item 1):** layout `auto_node_height`
  and the linter's `D4-L058` vertical check now wrap the same rendered text
  (bracketed stereotype, emoji standards) with the same per-part font sizes
  (ID at `id_size`, title at `title_size`, stereotype at body-1) via
  `d4_model.label_text_lines` + `estimate_label_height`; a capped node no
  longer warns on a wrap-count mismatch.
- **`D4-L058` width diagnostics (057 item 2):** the width check uses each
  line's rendered font size and reports the width the label needs
  (`need ≥ N px vs W px`).
- **`display_width: 0` rejected (057 item 3):** schema minimum is `1`, so a
  theme cannot silently disable `D4-L062`.
- **`D4-L062` hint (057 item 4):** with a theme body size of 14 px or more
  the hint recommends splitting the view instead of suggesting a reader
  profile.
- **`@arch-rel` in IaC (057 item 5):** relationship annotations are scanned
  in `--iac` roots as well as src, matching the linter contract table.
- **Docs (057 item 6):** `docs/theming.md` documents the long-ID formula
  (`node_width ≥ 6.5 × longest ID + 16 px`, scaled by body/12) and the
  over-long-token interaction with the vertical estimate.

## [2.12.0] — 2026-12-19

**Status:** released. Tag `v2.12.0`.

The v2.12 release addresses the four follow-ups from data-platform
verification 056: monochrome-safe candidate tints, `display_width` on the
candidate, auto node height for long labels, and long-ID `node_width`
guidance. The sidecar schema remains `1.0`.

### Added

- Optional `layout.auto_node_height` and `layout.max_node_height` tokens
  (v2.12): nodes grow to fit their wrapped label lines (same greedy estimate
  as the `D4-L058` vertical check), capped, so long tech stacks do not force
  a project-wide node_height increase that breaches the viewport.
- `actor_label_band` scales with the theme body size, so actor label cells
  fit at 14 px (fixes a `D4-L058` vertical warning at reader scales).

### Changed

- `themes/anatomy-candidate.yaml`: per-class light tints ≥1.05:1 against the
  `#F1F5F9` canvas (monochrome/print-safe), `layout.display_width: 688`
  (D4-L062 now runs), `layout.auto_node_height: true` with
  `max_node_height: 136`.
- `docs/theming.md`: `node_width: 340` guidance for long-ID models with the
  candidate; auto-height token docs; contract §7.1 updated.

## [2.11.0] — 2026-12-19

**Status:** released. Tag `v2.11.0`.

The v2.11 release adds optional anatomy tokens and ships an opt-in candidate
theme for the data-platform P2 contact-sheet review. The default theme and
existing outputs are unchanged; sidecar schema remains `1.0`.

### Added

- Optional theme tokens (DEC-D4-090): `typography.id_size`,
  `palette.id_text`, `layout.label_align` (`center`/`left`),
  `layout.node_padding`, and edge presentation tokens `edges.stroke`,
  `edges.width`, `edges.label_background`, `edges.label_border`.
- Draw.io styled anatomy: when anatomy tokens are set, node labels become
  styled spans (muted small monospace ID, title at title_size/title_weight,
  muted stereotype/standards), left alignment adds `align=left` with node
  padding, connectors take the theme stroke/width, edge labels get a
  background and hairline border.
- `palette.id_text` must reach ≥ 3:1 contrast against the canvas.
- `themes/anatomy-candidate.yaml` (opt-in): white cards on a `#F1F5F9`
  canvas, one accent hue per class, muted ID/title anatomy, chip edge labels
  and muted slate connectors.

### Compatibility

- Themes without anatomy tokens render exactly as before (default goldens
  byte-identical).
- Mermaid/PlantUML/Structurizr warn about anatomy and edge presentation
  tokens they cannot express.

## [2.10.0] — 2026-12-19

**Status:** released. Tag `v2.10.0`.

The v2.10 release addresses the follow-ups from data-platform verification
055: reader-profile consistency (height-aware outer cap, retuned placement
ladder in label heights with in-bounds preference), a D4-L058 vertical-fit
check, published-bounds `canvas_size` (negative extents), and page-template
fixes. The sidecar schema remains `1.0`.

### Changed

- **Outer width cap is height-aware:** if `outer_max_width` would stack
  outer columns past the scaled hard-viewport height, columns are added back.
- **Placement ladder retuned:** offsets in label heights with fine
  granularity — standard ±2h (full then compact), wide ±4h, escape
  ±8/16/24h; labels placed largest-first; each rung prefers slots inside the
  content bounds.
- **D4-L058 vertical fit:** warns when wrapped label lines are taller than
  the box (e.g. 8 lines ≈ 149 px in a 100 px box at 14 px).
- **`canvas_size` negative extents:** spans min..max coordinates so D4-L057
  and D4-L062 track published bounds.
- **Page template:** empty-column rule for every column (Technology);
  per-relationship label/protocol/sync/status rows; Sync/Status dropped when
  constant; `div.d4-table-wrap` scroll wrappers; `.d4-muted code` nowrap.

### Coverage

- Tests for the cap budget, D4-L058 vertical fit, canvas negative extents,
  per-relationship rows, constant-column drops, and table wrappers.
- Pilot snapshot re-verification: 0 geometry and 0 density errors across
  current and reader variants.

## [2.9.1] — 2026-12-19

**Status:** released. Tag `v2.9.1`.

The v2.9.1 patch closes the invisible overlap class from pilot verification
054: an edge label covering its own endpoint node was not visible to the
gate and the last-resort placement could land there. The sidecar schema
remains `1.0`.

### Fixed

- **D4-L061 extended:** an edge label overlapping its own endpoint's text
  band (the node's estimated label area, centred and inset 4 px) is now an
  error. Whole-endpoint overlap near the port stays permitted.
- **Last-resort avoidance:** the degraded placement prefers slots clear of
  the edge's own endpoint node boxes (then placed labels only, then the
  shared-anchor warning).
- The v2.9.0 ladder already keeps the reported L2-access label clear of
  its target node; re-verified on the pilot's model: 0 errors across all 21
  views in the reader-340, reader-240, and current themes under the new
  check.

### Coverage

- `tests/test_labels.py`: endpoint text-band flag, clear-label control,
  last-resort avoid test.

## [2.9.0] — 2026-12-19

**Status:** released. Tag `v2.9.0`.

The v2.9 release ships the budget-aware label placement ladder (DEC-D4-087),
closing the last readers-profile blocker from pilot review 052. The sidecar
schema remains `1.0`.

### Added

- **Budget-aware placement ladder** (Draw.io): each edge tries the full
  label at the standard offset range, the compact ID-only label (IDs visible,
  `🔒` kept for cross-boundary, full label in the tooltip) at the standard
  range, then both variants at ±16 and ±24 label heights. Every rung
  guarantees clearance of all nodes and placed labels; only when all fail
  does the placement degrade with a compile warning.
- `find_label_slot` (node/label-clear search) and `place_edge_label`
  (ladder) in `d4_compile`; `edge_compact_label_lines` in `d4_model`.

### Verification

- Pilot model (21 views, 106 targets) at 14 px reader tokens: **0 D4-L061
  errors at both node_width 340 and 240**; only 3–4 of 344 labels compact;
  max offset 646 → 544 px vs the full-first ordering.
- `test_labels.py` ladder tests (wider offsets, compact, degraded warning).

## [2.8.0] — 2026-12-19

**Status:** released. Tag `v2.8.0`.

The v2.8 release implements the generated page template from data-platform
review 050 (D4 items 1–7, PLAN-D4-016 Phase 2, DEC-D4-086). The sidecar
schema remains `1.0`.

### Changed

- **Name-first titles:** `Name — L<level> <View>` with the traceability ID
  as a metadata chip; named views append the view name so no two pages
  share an H1 (fixes four duplicate H1s in the pilot).
- **Metadata:** `Focus` omitted when absent; the Mermaid link is labelled
  `Mermaid source` (was `Raw Mermaid`).
- **HTML tables with class hooks:** Nodes and Relationships render as
  `table.d4-table` with `td.d4-id` code chips, `td.d4-status`, `td.d4-std`,
  and `span.d4-muted` endpoint IDs; the Kind column shows human labels (no
  raw enum); columns empty in every row are omitted.
- **Flat relationship rows:** one row per relationship (aggregated groups
  expand) — no more stacked-ID rows up to 509 px.
- **Node notes** render name-first with the ID chip and `owner:` meta before
  the description.
- **`## Legend` section:** one theme-styled chip per visual class in the
  view (closes 049 P3.16), plus cross-boundary and async notes.
- **`templates/publishing/d4-docs.css`** ships the styling recipe,
  documented in `docs/publishing.md` §7; pages render unstyled without it.
- Compiler contract §10 updated; DEC-D4-086 recorded.

## [2.7.0] — 2026-12-19

**Status:** released. Tag `v2.7.0`.

The v2.7 release implements the budget-aware sizing fixes from data-platform
review 052 (items 1–5), making the reader profile viable on dense models.
The sidecar schema remains `1.0`.

### Added

- `layout.outer_max_width` theme token (v2.7, default unlimited): outer
  columns wrap by width as well as height, so the reader profile narrows
  views with many externals/persons (`reader.yaml` ships 800).
- The D4-L057 hard viewport budget scales with the theme body size
  (2400×1600 × body/12), so a reader profile's taller rows are not penalized
  for the type scale.
- `canvas_size` includes edge-label boxes, so D4-L062/L057 bounds track
  published bounds more closely; the D4-L062 message states it is a
  geometry-based estimate.
- The reader profile ships `node_width: 280` (fits its 14 px scale).

### Changed

- Placement label metrics (6.5 px/char, 16 px/line) scale with the theme
  body size, matching the geometry-check scaling (052 item 1, partial —
  full label-aware placement remains open).
- Compiler contract §7.1, theming tokens, DEC-D4-085; linter contract
  viewport/L062 notes.

### Open

- Full label-aware placement (clear-slot guarantee at any type scale) and
  the generated page template (050 items 1–7) remain staged in
  PLAN-D4-016 Phase 2.

## [2.6.1] — 2026-12-19

**Status:** released. Tag `v2.6.1`.

The v2.6.1 patch fixes the label-placement regression from data-platform
verification 051 and adds the interim safeguards from review 052. The
sidecar schema remains `1.0`.

### Fixed

- **No co-located edge labels (051):** the Draw.io label-placement fallback
  could drop two labels on the same anchor (reported as two overlapping
  `D4-L061` errors in L2-access after the v2.4 slot change). The last-resort
  pass now prefers a slot that still clears the labels placed so far — even
  if it must cross a node or an edge segment — before falling back to the
  shared midpoint.
- **Shared-anchor warning (052 item 6):** when no candidate clears the
  placed labels, the compiler emits a warning stating the view is too dense
  for the theme's label budget (split the view or tighten the budget), so
  the degradation is visible at compile time.

### Documented

- The reader profile is documented as **opt-in and pending budget-aware
  placement** (052): dense models can fail `D4-L061`/`D4-L058` under the
  larger type scale; verify with the linter before publishing. The full fix
  set (placement obstacle scaling, node-width/text fit, outer column width
  cap, viewport vs type scale, published-bounds D4-L062) is staged as
  PLAN-D4-016 (v2.7).
- DEC-D4-082 trigger 2 sharpened per pilot feedback 053: "label placement
  cannot find a clear slot at the theme's declared display width"
  (measurable as the D4-L061 count under a reader profile).

## [2.6.0] — 2026-12-19

**Status:** released. Tag `v2.6.0`.

The v2.6 release adds reader-first sizing governance from data-platform
review 049 (P1): a shipped reader profile theme, a declared display width in
the provenance header, and a linter budget for effective font size at that
width. The sidecar schema remains `1.0`.

### Added

- `themes/reader.yaml` (DEC-D4-084): the recommended publishing profile —
  body 14 / title 18, layout wrap at 1100, and
  `layout.display_width: 688` declaring the docs content column the diagram
  is displayed at.
- Provenance header gains ` display-width=<n>` when the theme declares
  `layout.display_width` (contract §5; verified by the linter against the
  theme on every run).
- Linter diagnostic **D4-L062** (warning): when a display width is declared,
  warn when the effective body font size
  (`body_size × display_width / natural canvas width`) drops below 9 px —
  the review's reader-first bar. Geometry label metrics (D4-L058/L061) now
  scale with the theme body size instead of assuming 12 px.

### Notes

- The modern default remains the full-size profile; the reader profile is
  opt-in per theme and intended as the default for published documentation.
  Dense views can still warn below 9 px at a 688 px column — splitting the
  view (D4-L057) remains the fix, not shrinking text further.
- Non-Draw.io artifacts have no compiler-known natural size; the declared
  display width still travels in their provenance header, and per-renderer
  natural-size measurement stays with publisher capture scripts (deferred
  SVG-parsing extension recorded in the plan).

## [2.5.0] — 2026-12-19

**Status:** released. Tag `v2.5.0`.

The v2.5 release fixes the adapter visual-parity defects from data-platform
reviews 049/050: one model now renders with the same anatomy, palette, and
label truncation budget in all four renderers. The sidecar schema remains
`1.0`.

### Fixed (PlantUML, review 049 §C)

- The L1 system element and the L2/L3 boundaries are tagged `d4_system`
  (boundary palette) instead of rendering the C4 default dark blue;
  deprecated boundaries tag `d4_deprecated`.
- `hide stereotype` stops tag ids (`d4_ext`, `d4_person_internal`) from
  rendering as element stereotype text.
- Element labels carry the same four-part anatomy as Draw.io via creole
  (`[ID]` / `**title**` / `//stereotype//` / standards line); the raw type
  enum no longer replaces the D4 stereotype in the technology line.
- Relationship labels use the theme font explicitly (`ArrowFontName`) and
  the shared truncation budget (multi-line, ellipsized).

### Fixed (Structurizr)

- Sidecar `description` prose no longer renders inside every element; the
  declaration carries an empty description positional and the prose stays in
  the markdown page's node notes. Relationship labels use the shared
  truncation budget.

### Fixed (Mermaid)

- L2/L3 boundary clusters emit an explicit `style <boundary>` line with the
  `sysBoundary` palette (classDef is not honoured on clusters), so the
  boundary renders dashed `#F8FAFC` instead of Mermaid's default grey.
- Edge labels use the shared truncation budget with `<br/>` line breaks.

### Changed

- `d4_model.edge_label_lines` is the shared truncation builder; Draw.io
  output is byte-identical (it already truncated). Compiler contract
  §6/§8/§9 updated; DEC-D4-083 recorded.

### Deferred (next round, with the pilot's re-review loop)

- Reader profile and effective-font-size lint (P1), node anatomy redesign
  (P2), per-adapter legends (P3.16), font strategy (P4), and the generated
  page template (050 items 1–7).

## [2.4.0] — 2026-12-19

**Status:** released. Tag `v2.4.0`.

The v2.4 release fixes the actor label/port collision reported in
data-platform v2.1.1 adoption feedback: actor slots now reserve label height
so the label never overflows the slot and edge ports/labels clear the text.
The sidecar schema remains `1.0`.

### Changed

- Layout is height-aware (DEC-D4-081): person nodes rendered with the
  `actor` shape get slot height `max(node_height, 80 + lines × 16)` (128 at
  the default `node_height: 100` for the usual three label lines); rows and
  columns size to the tallest node; outer row channels use actual row
  geometry (byte-identical for views without actors).
- Draw.io actor glyph/label geometry derives from the slot: glyph 40×80
  top-aligned, label cell filling the rest of the slot — no overflow, ports
  below the text.
- Compiler contract §7.1 documents the actor slot rule and height-aware rows.

## [2.3.1] — 2026-12-18

**Status:** released. Tag `v2.3.1`.

The v2.3.1 patch fixes PlantUML rendering of generated `.puml` artifacts with
the PlantUML CLI/server. The sidecar schema remains `1.0`.

### Fixed

- Generated PlantUML files now end with `@enduml`. The closing tag was
  missing since v1.3; the PlantUML CLI/server (verified with
  `plantuml/plantuml:1.2024.8`) rejects unterminated files with
  "No diagram found", so server-side rendering of the committed artifacts
  silently produced nothing. Contract §8.1 documents the rule.

## [2.3.0] — 2026-12-18

**Status:** released. Tag `v2.3.0`.

The v2.3 release applies the visual/print polish requested in data-platform
v2.1 adoption feedback: a stronger default external fill, a cross-boundary
width option that works in every diagram adapter, and a vendored classic
theme preserving the pre-v2.1 look. The sidecar schema remains `1.0`.

### Added

- `themes/classic.yaml`: the pre-v2.1 default look as a named theme — v1.x
  palette, 2px element strokes, rectangle component/external shapes, white
  canvas, cross-boundary width `2`, no custom font stack (DEC-D4-080).
- PlantUML applies `palette.cross_boundary.width` via
  `AddRelTag(..., $lineThickness=...)` (C4-PlantUML 2.10.0+), completing
  theme-driven cross-boundary weight across Mermaid, Draw.io, PlantUML, and
  Structurizr (DEC-D4-079).
- Print recipe documented in `docs/theming.md` (raise
  `palette.cross_boundary.width` in a project theme instead of lightening
  colors).

### Changed

- Default `palette.external.fill` `#F1F5F9` → `#E2E8F0` (8.40:1 with external
  text; distinct from component and boundary fills). Deprecated and
  cross-boundary colors unchanged.
- Spec §4.1/§9, `theming.md`, compiler contract §7.3/§8 updated; payment and
  minimal reference artifacts and theme-fixture goldens regenerated at
  `2.3.0`.

## [2.2.0] — 2026-12-18

**Status:** released. Tag `v2.2.0`.

The v2.2 release adds scoped warning budgets from data-platform v2.0 adoption
feedback: tiers can cap warnings by diagnostic code and by assurance section so
known debt in one category cannot hide a new warning in another. The sidecar
schema remains `1.0` and existing policies validate unchanged.

### Added

- Optional tier fields `max_warnings_by_code` (`D4-Gxxx` → budget) and
  `max_section_warnings` (assurance section → budget) in `d4.policy.yaml`
  (DEC-D4-078); `d4 policy validate`/`list` support them.
- `d4 conformance` counts warning findings per code (across the report) and
  per section, emits `D4-G126`/`D4-G127` when a scoped budget is exceeded,
  and reports observed `warnings_by_code`/`warnings_by_section` counts.
- `d4 portfolio --policy` flows the scoped-budget findings through the
  existing per-system conformance payload.

### Changed

- Scoped budgets never relax the total `max_warnings` budget; all budgets
  must hold. Payment example policy demonstrates the fields; policy template
  documents them.
- Spec §9.8, `policy.md`, `conformance.md`, `portfolio.md`, and
  `governance.md` describe the fields and diagnostics; reference artifacts
  regenerated at `2.2.0`.

## [2.1.1] — 2026-12-18

**Status:** released. Tag `v2.1.1`.

The v2.1.1 patch fixes stretched person actors in Draw.io output, reported by
the data-platform v2.1 adoption feedback. The sidecar schema remains `1.0`.

### Fixed

- Draw.io `umlActor` glyphs no longer stretch to the layout box: person nodes
  with the default `actor` shape render a fixed 40×80 glyph (clamped to the
  box) with the full label in a companion `l-<id>` text cell that keeps the
  layout-box width (compiler contract §7.1/§7.2).
- Draw.io actor edge ports use compensating glyph-relative fractions (not
  clamped) so every port still resolves to the original layout-box port point;
  waypoints and edge orthogonality are unchanged.

### Changed

- Compiler contract §7.2 style table was refreshed to the v2.1 default
  palette (missed in the v2.1.0 release).
- Payment reference and theme-fixture goldens regenerated at `2.1.1`.

## [2.1.0] — 2026-12-18

**Status:** released. Tag `v2.1.0`.

The v2.1 release modernizes the built-in default diagram style. It keeps the
semantic visual contract, sidecar schema, model, and linter behavior unchanged;
projects can still override every token in `d4.theme.yaml`.

### Added

- Modern default palette, typography stack, rounded component/external shapes,
  and light canvas (`#F8FAFC`).
- Consistent application of `typography.font_family`, `typography.body_size`,
  and `canvas.background` for the default theme across Mermaid, Draw.io, and
  PlantUML.

### Changed

- Spec §4.1 and theming docs describe the new default visual contract.
- Payment and minimal reference artifacts were regenerated at `2.1.0`.
- Existing custom themes remain supported; unsupported tokens still warn.

### Deferred

- Icons/logos, theme inheritance beyond `default`, per-sidecar themes, richer
  theme tokens, and layout token changes.

## [2.0.0] — 2026-12-18

**Status:** released. Tag `v2.0.0`.

The v2.0 release consolidates the v1.4–v1.7 governance chain and adds
risk-based governance: a versioned governance policy declares four risk tiers
and system assignments, deterministic operational conformance evaluates
existing assurance reports against the resolved tier, and portfolio rollups
surface risk tier and conformance. The sidecar schema remains `1.0`.

### Added

- `schema/d4-policy.schema.json` and `tools/d4_policy.py`: `d4.policy.yaml`
  (`policy_version: "1.0"`) with `default_tier`, required tier definitions
  (`low`, `medium`, `high`, `critical`), tier required sections, error/warning
  budgets, snapshot freshness, and system assignments; `d4 policy validate` /
  `d4 policy list`.
- `tools/d4_conformance.py` and `d4 conformance`: deterministic evaluation of
  an assurance JSON report against a system's risk tier with required-section,
  error budget, warning budget, and snapshot-freshness findings
  (`D4-G120`–`D4-G125`); `conformance_version: "1.0"` report.
- `d4 portfolio --policy`: additive top-level policy metadata, per-system
  `risk` and `conformance`, non-conformant systems become `critical`, unassured
  systems remain `unassured`, and summary `conformant`/`non_conformant` counts.
- Consolidated [governance overview](docs/governance.md) linking the full
  intent-to-conformance chain, plus [policy](docs/policy.md) and
  [conformance](docs/conformance.md) guides.
- Payment governance policy example, policy document template, and project
  starter `d4.policy.yaml`.
- Tests for policy validation/listing, conformance rules/mapping/stability,
  and portfolio risk-policy integration; data-platform conformance pilot.

### Changed

- The specification defines risk-based governance in §9.8 and reserves
  `D4-G120`–`D4-G139` for policy and conformance findings.
- The umbrella CLI (`d4 policy`, `d4 conformance`, `d4 portfolio --policy`),
  manifest, project starter, and full gate include the new tools, schema, and
  checks.
- Version strings and reference goldens use `2.0.0`; existing v1.4–v1.7
  artifacts, reports, and behavior without `--policy` remain compatible.
- Removed a duplicate v1.6.0 specification changelog row during consolidation.

### Deferred

- Component-level risk classification; risk tiers are system-level in v2.0.
- Policy approval workflow/UI, hosted policy authoring, and workflow engine.
- Automatic exception approval, remediation, dashboards, and live collection.
- Agent runtime/sandbox, security/SBOM scanning, and sidecar schema changes.

## [1.7.1] — 2026-12-15

**Status:** released. Tag `v1.7.1`.

The v1.7.1 patch resolves two adoption bugs reported by data-platform after
their v1.6/v1.7 pilot, and clarifies runtime provenance notes. No schema or
model change.

### Fixed

- `d4 execute check` path matching now strips only leading `./` segments, so
  dot-prefixed paths such as `.github/workflows/d4.yml` are preserved and match
  patterns such as `.github/**`.
- `d4_linter.py` deduplicates auto-discovered registry sidecars by absolute
  normalized path. A relative `--arch` path matching a registry entry no longer
  loads the same sidecar twice and reports `D4-L001` duplicate-ID errors.

### Added

- Regression tests for dotfile/dot-prefix path matching (unit and end-to-end)
  and auto-discovered registry runs with relative `--arch` paths.
- Adoption feedback evidence appended to
  `docs/internal/pilot-data-platform-v1.7.md` (88 components, 135 dependencies,
  4 contracts; clean drift; portfolio warning from 38 existing warnings).

### Changed

- Clarified that snapshot `source.notes` can record collector/mapping provenance
  or why an optional field such as `technology` was omitted.
- Reference artifacts and version strings use `1.7.1`; the sidecar schema remains
  `1.0`.

## [1.7.0] — 2026-12-15

**Status:** released. Tag `v1.7.0`.

The v1.7 release adds Continuous Assurance: D4 ingests point-in-time runtime
snapshots from external tools, compares them with the declared architecture and
contract index to detect drift, includes a drift section in `d4 assure`, and
rolls systems up into a portfolio attention view. D4 remains an
ingestion/validation framework, not an observability collector or remediation
engine. The sidecar schema remains `1.0`.

### Added

- `schema/d4-runtime.schema.json` and `tools/d4_runtime.py`: runtime snapshot
  validation (`d4 runtime validate` / `d4 runtime list`) with environment,
  source, components, dependencies, contracts, timestamps, and optional
  architecture/contract references.
- `tools/d4_drift.py` (`d4 drift`): missing/undeclared components and
  dependencies, status/technology/contract-version drift, staleness
  (`--max-age-hours`, default 24), and deterministic JSON/text output.
- `d4 assure --snapshot`: additive `drift` section with `--snapshot-now` and
  `--max-age-hours`; `assurance_version` remains `"1.0"`.
- `tools/d4_portfolio.py` (`d4 portfolio`): registry, assurance-report, and
  runtime-snapshot rollup with `ok`/`warning`/`critical`/`unassured` attention.
- Payment runtime snapshot example, runtime snapshot document template, project
  starter example, and data-platform drift/portfolio pilot evidence.
- Guides: `docs/runtime.md`, `docs/drift.md`, and `docs/portfolio.md`.
- Tests for runtime validation, every drift class, assurance drift integration,
  and portfolio attention/mapping behavior.

### Changed

- The specification defines continuous assurance in §9.7 and reserves
  `D4-G100`–`D4-G119` for runtime, drift, and portfolio findings.
- The manifest, project starter, umbrella CLI, and full gate include the new
  tools, schema, and checks.
- The specification, contracts, and reference artifacts use the `1.7.0`
  generator/version string; existing sidecar schema and v1.4–v1.6 artifacts
  remain compatible.

### Deferred

- Live collection, cloud/Kubernetes API queries, metrics/log storage, and
  long-running collectors or daemons.
- Hosted dashboards/UI and automated remediation or deployment control.
- Runtime security scanning, SBOM, vulnerability, and cost analysis.
- Sidecar schema changes.

## [1.6.0] — 2026-12-15

**Status:** released. Tag `v1.6.0`.

The v1.6 release adds a declarative Governed Agent Execution model: agent
profiles, execution requests, pre-flight boundary checks, scoped/expiring
approvals, EWP lifecycle transitions with an audit trail, and an execution
section in `d4 assure`. D4 still does not run agents or commands.

### Added

- `d4.agents.yaml` and `schema/d4-agents.schema.json`: capabilities,
  repositories, paths, actions, approval requirements, and an informational
  model label.
- `*.execution.yaml` and `schema/d4-execution.schema.json`: EWP/agent binding,
  actions, paths, approvals, evidence, status, and provenance.
- `d4 agents validate` / `d4 agents list`.
- `d4 execute validate` / `d4 execute check`: pre-flight permission
  intersection, path boundaries, approvals, and completion evidence.
- EWP `transitions` audit records and `d4 ewp transition`.
- `d4 assure --agents --execution` execution section.
- Agent profile and execution templates, payment examples, and project-starter
  examples.
- Tests for agent profiles, execution requests, pre-flight checks, transitions,
  and assurance integration.

### Changed

- The specification defines agent/execution governance in §9.6.
- The default manifest and full gate include the new tools and schemas.

### Deferred

- Actual command/agent execution, sandboxing, secret injection, and network
  policy.
- Model/prompt management and agent framework integrations.
- Hosted approvals and an identity provider.
- Runtime evidence and continuous assurance: v1.7+.

## [1.5.1] — 2026-12-14

**Status:** released. Tag `v1.5.1`.

The v1.5.1 patch makes Draw.io edge-label placement edge-aware. Labels now
avoid other edges' segments as well as nodes and previously placed labels,
which lets dense views drop navigation edges without introducing a label
collision.

### Fixed

- Edge-label placement treats other edges' segments as obstacles (6 px margin).
- A two-pass search prefers edge-free positions, then falls back to
  node/label-clear positions, so edge-line avoidance never regresses label
  overlap clearance.
- The data-platform L2-control view without the ten portal navigation edges is
  now clean (no `D4-L061`, no crossing warning).
- Draw.io and theme goldens were regenerated.

### Added

- Regression test for label placement around another edge's segment.

## [1.5.0] — 2026-12-14

**Status:** released. Tag `v1.5.0`.

The v1.5 release closes the loop between declared architecture and the
implementation trail. It adds an annotation-aware evidence scan, basic IaC
linkage, contract content and compatibility checks, a unified `d4 assure`
report with provenance, an evidence index, and time-bounded exceptions.

### Added

- `d4 evidence scan` / `d4 scan`: declared-vs-annotated coverage, missing/ghost
  IDs, `code_refs` checks, and Terraform/Kubernetes/Compose linkage.
- `d4 assure`: one report across scan, contracts, EWP, evidence, diff, and
  registry sections, with `assurance_version: "1.0"` and provenance.
- Contract content adapters for JSON Schema, OpenAPI, AsyncAPI, and ODCS.
- `d4 contracts validate --check-content` and `d4 contracts compat`.
- `d4 evidence index`.
- `schema/d4-exceptions.schema.json`, `d4 exceptions validate`, and
  `d4 assure --exceptions` with expiry enforcement.
- Guides: `docs/scan.md`, `docs/assure.md`, and
  `docs/contract-compatibility.md`.
- Scan, assurance, contract-content, IaC-linkage, and exception tests.

### Changed

- The specification defines scan, assurance, exceptions, and contract
  compatibility in §9.5.
- The default manifest and full gate include the new tools and schemas.
- The project starter includes an exceptions example.

### Deferred

- Full AST/source architecture recovery.
- Runtime evidence, drift detection, and continuous assurance.
- SBOM, vulnerability, licence, and graph analysis.
- Agent capability profiles, execution boundaries, and permission enforcement.
- Edge-aware label placement: v1.5.1.

## [1.4.4] — 2026-12-13

**Status:** released. Tag `v1.4.4`.

The v1.4.4 patch fixes the remaining boundary-label collision in the Draw.io
renderer. The system/container boundary label was vertically centred, so it was
drawn across the first row of child nodes and their edges in every L2/L3 view.

### Fixed

- Draw.io boundary cells now set `verticalAlign=top`, keeping the boundary
  title in the container's top padding instead of over its children.
- Added a structural regression test for the boundary label style.

### Verification

- Recompiled and exported the data-platform L2/L3 views; the boundary title is
  clear of child nodes and edges in the raster and SVG exports.
- `276 passed`; full gate green.

## [1.4.3] — 2026-12-13

**Status:** released. Tag `v1.4.3`.

The v1.4.3 patch fixes the mismatch between D4's formal label geometry and the
Draw.io renderer. mxGraph edge labels use `x` in `[-1, 1]` (0 is the midpoint),
but the compiler wrote a `[0, 1]` path ratio. The linter decoded the same wrong
assumption, so `D4-L061` passed views whose rendered labels overlapped.

### Fixed

- The compiler writes edge-label `mxGeometry x` as `2 * ratio - 1`.
- `d4_geometry` decodes `ratio = (x + 1) / 2` and applies the label offset, so
  `D4-L061` matches the renderer.
- `D4-L061` now reports the real collisions on pre-1.4.3 artifacts.
- Draw.io and theme goldens were regenerated.

### Verification

- Exported-SVG ground truth: v1.4.1 L3 telemetry had 13 label/label and 3
  label/node overlaps; the fixed v1.4.3 views have 0 and 0.
- `275 passed`; full gate green.

## [1.4.2] — 2026-12-13

**Status:** released. Tag `v1.4.2`.

The v1.4.2 patch addresses the data-platform adoption feedback: evidence
artifact paths and script-verifier versions are now documented explicitly, the
EWP permissions block can declare that it is declarative, data-product
contracts have a documented `other` example, and `d4 evidence record` fills the
timestamp, sidecar hash, relative artifact paths, and artifact hashes.

### Added

- `permissions.enforcement: declarative` in the EWP schema, template, and
  example. It is optional and does not change existing packages.
- `d4 evidence record` / `d4_evidence.py record`: builds a record with
  `generated_at`, `sidecar_sha256`, artifact paths relative to the evidence
  file, and SHA-256 hashes; `--append` writes it to the evidence file.
- Evidence documentation for relative artifact paths, script-verifier
  `tool`/`tool_version` examples, and structured result counts.
- A data-product `kind: other` example in the contract guide.

### Changed

- The evidence template explains path resolution and script verifiers.
- The EWP guide and template mark permissions as declarative only.

### Deferred

- Structured result counts, evidence supersession, and retention policy.
- Annotation-aware evidence scanning and `d4 assure`: v1.5.

## [1.4.1] — 2026-12-13

**Status:** released. Tag `v1.4.1`.

The v1.4.1 patch carries the v1.3.1 label-placement fixes into the Governed
Intent line. Edge labels no longer overlap nodes or other labels when free space
exists, long action text is truncated with the full text in the Draw.io
tooltip, and wide-theme port/waypoint rounding no longer produces false
non-orthogonal `D4-L059` errors.

### Added

- `D4-L061` label/node and label/label overlap errors.
- `layout.label_max_action_chars` theme token; the full edge label is stored in
  the Draw.io `tooltip`.
- Label, tooltip, wide-theme, and rounding regression tests.

### Changed

- Edge-label placement treats nodes and previously placed labels as obstacles,
  tries path positions and perpendicular offsets, and only falls back to the
  midpoint when no clear position exists.
- Edge labels default to three lines instead of five.
- Parsed Draw.io geometry and ports are rounded to a 0.1 px grid; `D4-L059`
  tolerates sub-pixel fractional port rounding.
- Draw.io and theme goldens were regenerated.

### Deferred

- Edge bundling and label lanes for very dense views; `D4-L061` fails such
  views deterministically instead of emitting overlapping labels.
- Hand-authored layout hints and Graphviz/ELK adapters remain deferred.

## [1.4.0] — 2026-12-13

**Status:** released. Tag `v1.4.0`.

The v1.4 release adds the Governed Intent layer: bounded Engineering Work
Packages, a standard-neutral contract reference index, provenance-carrying
evidence records, deterministic semantic diff, registry verification, and a
single `d4` CLI. It validates intent and evidence; it does not scan source or
enforce agent permissions.

### Added

- `schema/d4-ewp.schema.json` and `tools/d4_ewp.py`: EWP lifecycle, architecture
  references, contract references, tasks, acceptance criteria, evidence
  requirements, and declarative permissions.
- `schema/d4-contracts.schema.json` and `tools/d4_contracts.py`: generic
  references for OpenAPI, AsyncAPI, JSON Schema, ODCS, Protobuf, and other
  contracts.
- `schema/d4-evidence.schema.json` and `tools/d4_evidence.py`: records with
  subject, command, result, provenance, and local or external artifacts.
- `tools/d4_diff.py`: deterministic semantic sidecar diff with text/JSON output
  and exit codes `0`/`1`/`2`.
- `tools/d4_registry_verify.py`: system identity, global node identity, and
  cross-system reference checks.
- `tools/d4.py`: umbrella CLI delegating to the compiler, linter, and new
  validators.
- `D4-G*` diagnostics for governed-intent validation.
- Payment example EWP, contract index, contract files, evidence record, and
  proof artifact.
- EWP, contracts, evidence, diff, and registry-verification guides.
- Document templates and project-starter examples for EWPs, contracts, and
  evidence.
- Tests for EWP, contracts, evidence, diff, registry verify, and the umbrella
  CLI.

### Changed

- The specification now defines the governed-intent artifact family in §9.4.
- The default tooling manifest vendors the new tools and schemas.
- The full gate validates the payment EWP, contract index, evidence record,
  semantic diff, and registry fixture.

### Deferred

- Annotation-aware evidence scanning and declared-vs-observed reporting: v1.5.
- Contract adapters, content parsing, and compatibility checks: v1.5.
- `d4 assure` orchestration and basic IaC linkage: v1.5.
- Agent capability profiles, execution boundaries, lifecycle enforcement,
  action provenance, and approvals: v1.6.
- Runtime evidence and continuous assurance: v1.7/v2.0.

## [1.3.0] — 2026-12-13

**Status:** released. Tag `v1.3.0`.

The v1.3 release makes D4 diagrams usable at realistic density. Draw.io now
uses a deterministic layered layout with orthogonal waypoints, exact ports,
wrapped edge labels, and multi-column outer placement. Dense models can be
split into named views without duplicating the sidecar, and the linter reports
readability defects instead of silently accepting them.

### Added

- Deterministic layered layout for Draw.io: SCC condensation, longest-path
  ranking, barycenter ordering, layer wrapping, and outer-column wrapping.
- Orthogonal edge routing with exact source/target ports and
  `<Array as="points">` waypoints.
- Edge labels as positioned `edgeLabel` child cells with wrapping and
  truncation; full relationship IDs remain visible.
- `d4.views.yaml` named views with include/exclude filters by relationship,
  protocol, classification, and status; compiler, `compile-all.py`, and linter
  support.
- `D4-L057` density budgets (nodes, relationships, viewport), `D4-L058` label
  width/overlap, and `D4-L059` edge-through-node, non-orthogonal segment, and
  excessive crossings.
- Theme layout tokens: `max_layer_width`, `outer_max_height`,
  `label_max_chars`, and `label_max_lines`.
- High-density L2/L3 fixtures and layout tests.
- Data-platform v1.3 pilot evidence.

### Changed

- v1.3 scope is now diagram readability; Governed Intent moves to v1.4.
- Draw.io default `gap_y` is 60 and `outside_gap` is 60; the default node size
  and palette are unchanged.
- Draw.io child-node geometry is relative to the boundary cell.
- Draw.io goldens and custom-theme goldens were regenerated for the new layout.

### Deferred

- Hand-authored layout hints: v1.4 unless the pilot requires them.
- Graphviz/ELK adapters: optional later; the built-in layout is the default.
- New layout engines for Mermaid, PlantUML, and Structurizr: they keep their
  native engines and receive density diagnostics only.
- EWPs, semantic diff, contracts, evidence schema: v1.4.
- Annotation-aware evidence scan, contract adapters, `d4 assure`: v1.5.

## [1.2.0] — 2026-12-12

**Status:** released. Tag `v1.2.0`.

The v1.2 release completes the multi-repository model: system-scoped EXT/PER
identity, qualified annotations, per-sidecar roots, a registry-level system map,
and cross-system boundary audit. Interop remains export-only; import and
contract fields are deferred to v1.3.

### Added

- Qualified annotations (`SYS-ID/EXT-ID`, `SYS-ID/REL-ID`) and `D4-L054` for
  ambiguous short annotations.
- Per-sidecar root-to-system mapping for annotations and test names.
- Registry-level Mermaid `system-map` with `registry-sha256` provenance,
  `--system-map` linter validation, and cross-system boundary audit
  (`D4-L055`/`L056`).

### Changed

- `EXT-*`/`PER-*` identity is `(system.id, ID)`; the same external or person
  name may appear in different systems.

### Deferred to v1.3

- Model import/export beyond the existing Structurizr DSL export.
- Relationship contract fields (D5/D6) per DEC-D4-036.

## [1.1.0] — 2026-12-12

**Status:** released. Tag `v1.1.0`.

The v1.1 release focuses on adoption friction and presentation: configuration,
themes, documentation publishing, a preflight doctor, and registry validation.
Multi-repository visualization and interop are deferred to v1.2.

### Added

- v1.1 diagram theme model: `d4.theme.yaml`, the built-in `default` theme,
  a JSON Schema, `theme` selection from `d4.config.yaml` or `--theme`, and
  theme application across Mermaid, Draw.io, PlantUML, Structurizr, and
  Markdown. Custom-theme artifacts carry `theme-name`/`theme-sha256`
  provenance; mismatches are `D4-L053`. Theme contrast is validated and
  custom-theme goldens cover Mermaid, Draw.io, PlantUML, and L3 components.
- `d4.config.yaml` root configuration, auto-discovery, and CLI override.
- `docs_dir` documentation root and the `{docs}` render-output token; the
  initializer supports `--docs-dir .d4-docs`.
- Zensical publishing support: guide, pinned `zensical.toml`/build template,
  nav validator, and CI build snippet.
- `d4.registry.yaml` cross-sidecar resolution and `(system.id, REL-ID)`
  relationship identity.
- `tools/d4_doctor.py` preflight for config, roots, annotations, themes, and
  artifacts, plus the discovery spike report.
- Draw.io structural checks (`D4-L050`–`L052`) and the L3 boundary fix from
  v1.0.1.
- Architecture governance and traceability positioning in the README and
  release messaging.

### Deferred to v1.2

- EXT/PER system scoping, qualified annotations, and config root-to-sidecar
  mapping.
- Registry-level system map, cross-system boundary audit, and additional
  system-map formats.
- Interop/contracts (D5/D6) per DEC-D4-032.

## [1.0.1] — 2026-12-12

**Status:** released. Tag `v1.0.1`.

### Fixed

- Draw.io L3 edges that touch the focus container now reference the focus
  boundary cell (`b-…`) instead of a nonexistent node cell (`n-…`). This removes
  dangling edge endpoints in the compiled L3 `.drawio` artifact.
- The linter now validates Draw.io cell structure in addition to labels:
  duplicate cell IDs (`D4-L052`), missing parent references (`D4-L051`), and
  edge `source`/`target` references that do not resolve (`D4-L050`).

### Tests

- Added `tests/test_drawio_structure.py` covering valid output, dangling
  endpoints, missing parents, and duplicate cell IDs.
- Regenerated `examples/payment/diagrams/architecture-L3-api.drawio`.

## [1.0.0] — 2026-12-12

**Status:** released. Tag `v1.0.0`.

The release gate is defined in
[`docs/internal/plan-v1.0-hardening.md`](docs/internal/plan-v1.0-hardening.md).

The first stable release of Decomposable Diagram-Driven Documentation (D4). A
YAML `.arch.yaml` sidecar is the source of truth; diagrams, architecture
indexes, Markdown pages, and planning tickets are deterministic compiled views.

### Included

- **D4 v1.0 specification** — the normative model, ID taxonomy, lifecycle,
  zoom levels, visual contract, traceability rules, and enforcement matrix.
- **JSON Schema** — `schema/d4-arch.schema.json`, draft 2020-12, with schema
  version policy in [`schema/CHANGELOG.md`](schema/CHANGELOG.md).
- **Reference compiler** — `tools/d4_compile.py` with Mermaid, Draw.io,
  PlantUML C4, Structurizr DSL, Markdown page, and architecture-index targets;
  deterministic provenance headers and ticket mode.
- **Linter** — `d4_linter.py` with schema validation, global ID registry,
  status/annotation enforcement, zoom-aware diagram checks, content-hash drift,
  and boundary audit.
- **Project initializer** — `tools/d4_init.py` with `--update`,
  `--all-harnesses`, and `--no-skill`.
- **Templates** — spec, plan, tasks, evidence, decision, progress, PR, and
  review templates, plus the project starter.
- **Agent support** — portable skill at
  [`skills/d4/SKILL.md`](skills/d4/SKILL.md), root entry points for AGENTS.md,
  Claude Code, Gemini, Copilot, Cursor, and Aider, and optional harness rules
  under [`integrations/agent-harnesses/`](integrations/agent-harnesses/README.md).
- **Reference example** — `examples/payment/` with annotated source, tests, IaC,
  goldens, tickets, and negative fixtures.
- **CI gate** — `.github/workflows/d4.yml` and deterministic scripts.

### Supported render targets

| Format | Status | Artifact |
| :--- | :--- | :--- |
| Mermaid | Supported | `.mmd` |
| Draw.io / mxGraph | Supported | uncompressed `.drawio` |
| PlantUML C4 | Supported | `.puml` |
| Structurizr DSL | Supported | `.dsl` |
| Markdown page | Supported | `.md` + embedded Mermaid |
| Architecture index | Supported | `.md` landing page |

### Getting started

```bash
python3 tools/d4_init.py --target /path/to/your-project
```

Then follow the [Getting Started guide](docs/getting-started.md). For an existing
project, use the [upgrade guide](docs/upgrading.md) and
`python3 tools/d4_init.py --update /path/to/project`.

### Notable design decisions

- Hierarchical IDs: `SYS-*` → `CNT-*` → `CMP-*`; relationships use
  container-level abbreviations.
- Explicit lifecycle: `planned`, `active`, `deprecated`.
- Cross-sidecar relationships are out of scope in v1.0.
- Traceability spans the sidecar, source annotations, test names, IaC tags, and
  generated tickets.
- Generated artifacts carry `model-sha256` and `sidecar-sha256`; `model-sha256`
  is the drift authority.

### Upgrade and migration

This is the first stable release. Projects using pre-v1.0 drafts should start
from the current starter or align their sidecars with the v1.0 schema, then
recompile and update annotations. See [Upgrading](docs/upgrading.md) and the
[migration notes](docs/internal/migration.md).

### Known limitations

- Cross-sidecar and cross-repository relationships are not supported; per-sidecar
  root configuration (`d4.config.yaml`) is deferred to v1.1.
- Draw.io and PlantUML artifacts are text-golden tested; visual validation is
  manual. Structurizr DSL is validated with the pinned CLI in the gate.
- The large-model check uses a synthetic 1,000-component/1,000-relationship
  fixture; it is not a production benchmark.
- The pilot evidence covers one real repository
  ([data-platform](docs/internal/pilot-data-platform.md)); broader adoption
  evidence is still pending.
- The conformance audit is a desk and execution audit, not an independent
  external audit. See [the audit](docs/internal/audit-v1.md).

### Breaking changes

None (first stable release).
