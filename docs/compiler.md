---
name: d4-architect-compiler
description: Deterministic compiler that transforms D4 .arch.yaml sidecars into Mermaid, Draw.io, and PlantUML diagrams and traceable planning tickets.
---

# D4 Multi-Target Compiler Contract

**Status:** Definitive — v2.15.0
**Date:** 2026-12-05
**Owner:** Architecture
**Normative spec:** [specification.md](specification.md)
**Implementation target:** `tools/d4_compile.py`
**Related:** [Documentation index](README.md) · [Linter contract](linter.md) · [Tooling reference](tooling.md) · [Implementation plan](internal/plan-v1.md) · [Tasks](internal/tasks-v1.md) · [Decision log](internal/decisions.md)

---

## 1. Role

The compiler is a deterministic transpiler. It owns model filtering, endpoint
promotion, edge aggregation, sorting, escaping, styling, provenance, and ticket
generation. The agent skill is an orchestration wrapper: it selects a target,
invokes the CLI, inspects diagnostics, and presents the result. The agent skill
MUST NOT hand-write diagram syntax that the CLI does not generate.

Structurizr is supported through Adapter D.

## 2. CLI contract

```bash
# Render a diagram
python3 tools/d4_compile.py render \
  --arch path/to/system.arch.yaml \
  --target mermaid|drawio|plantuml|structurizr|markdown|architecture-index \
  --level 1|2|3 \
  [--focus SYS-...CNT-...] \
  --out path/to/artifact \
  [--config path/to/d4.config.yaml] \
  [--no-config] \
  [--theme path/to/d4.theme.yaml] \
  [--view VIEW-ID] \
  [--views path/to/d4.views.yaml] \
  [--json]

# Generate tickets
python3 tools/d4_compile.py tickets \
  --arch path/to/system.arch.yaml \
  --out path/to/tickets.md \
  [--json]

# Inspect
python3 tools/d4_compile.py --version
python3 tools/d4_compile.py --help
```

Rules:

- `--focus` is required for `--level 3` and MUST be rejected for levels 1 and 2.
- `--out` is required for both modes. `--out -` MAY write to stdout for render
  mode; diagnostics always go to stderr.
- `--target` is case-sensitive lowercase.
- `--config` loads theme defaults from `d4.config.yaml`; if it is omitted, the
  compiler discovers a config next to the sidecar. `--no-config` disables
  discovery. `--theme` overrides the config theme for one run.
- Theme tokens are applied by every adapter in v1.1. Tokens a renderer cannot
  express produce a warning instead of failing silently. Theme provenance
  (`theme-name`/`theme-sha256`) is tracked as T-5.4.
- The compiler MUST NOT read `render_targets` to decide what to compile; that is
  the linter’s job. It compiles exactly the requested target/level/focus.
- `--view` renders a named view from `d4.views.yaml` (see
  [views.md](views.md)). The compiler filters the model before rendering; the
  view’s level, format, and focus must match the render arguments.
  `--views` defaults to `d4.views.yaml` next to the sidecar.
- Exit codes: `0` success, `2` validation/usage error, `3` unsupported
  target/level/focus, `4` I/O error.
- `--json` emits a machine-readable diagnostic object on failure and a summary on
  success.

## 3. Input validation

Before rendering, the compiler:

1. Loads YAML with `yaml.safe_load` and duplicate-key detection.
2. Validates against `schema/d4-arch.schema.json` (draft 2020-12).
3. Applies defaults: `status: active`, `sync: true`.
4. Validates ID patterns, unique IDs, resolvable endpoints, same-sidecar
   endpoints, and no self-edges.
5. Validates the requested level/focus against the model.
6. Resolves the effective render target (`format`, `zoom_level`, `focus`).

A model error is fatal. The compiler MUST NOT emit a partial artifact.

## 4. Filtering and determinism

The compiler implements §3 of the spec:

- L1 maps `CNT`/`CMP` endpoints to `SYS`, keeps `EXT`/`PER`, drops `SYS → SYS`.
- L2 promotes `CMP` endpoints to their containing `CNT`, drops same-container
  edges.
- L3 renders the focus container and its components; promotes non-focus `CMP`
  endpoints to their sibling `CNT`; keeps direct `EXT`/`PER`.
- Edges are aggregated by `(rendered_source, rendered_target, sync)`. Every
  constituent `REL-*` ID appears in the edge label.
- Nodes are sorted by ID. Edges are sorted by source ID, target ID, `sync`
  (`true` first), then sorted constituent `REL-*` IDs.
- Render-target paths resolve relative to the sidecar directory. A v1.1 path
  beginning with `{docs}/` substitutes the `docs_dir` from `d4.config.yaml`
  (default `docs`) and resolves against the project root. Paths without the
  token keep the v1.0 behavior.
- Cross-system targets — a `SYS-*.CNT-*`/`CMP-*` endpoint in another system —
  are accepted syntactically but omitted from per-sidecar L1/L2/L3 views. They
  belong to the registry-level system map (v1.1 Phase 2c).
- The output is UTF-8, LF, one trailing newline. No timestamps, hostnames,
  absolute paths, random IDs, or environment-dependent values.

Byte-identical output for the same sidecar, target, level, and focus is a hard
requirement and is checked by the CI determinism test.

## 5. Provenance header

The compiler emits the exact header format from spec §4.6:

```text
d4-generated: model-sha256=<64-hex> sidecar-sha256=<64-hex> [theme-name=<name> theme-sha256=<64-hex>] schema_version=1.0 level=<1|2|3> focus=<CNT-ID|-> target=<mermaid|drawio|plantuml|structurizr|markdown> generator=d4-compiler/<semver>[ display-width=<int>]
```

- `model-sha256`: canonicalized filtered model, as defined in spec §4.6.
- `sidecar-sha256`: canonicalized full sidecar.
- `display-width` (v2.6): present when the theme declares
  `layout.display_width` — the width the diagram is displayed at (for
  example the documentation content column). The linter verifies it against
  the theme on every run and evaluates the reader budget (see
  [linter.md](linter.md) D4-L062).
- `theme-name` / `theme-sha256`: present only when a custom theme is active; the
  default theme omits them so v1.0 artifacts remain valid.
- `focus=-` when no focus.
- The header is excluded from both hashes.
- The compiler MUST recompute both hashes from the same parsed model; it MUST NOT
  copy a hash from an existing artifact.

## 6. Adapter A — Mermaid

**Minimum version:** Mermaid 10.9+ with flowchart HTML labels.

### 6.1 Structure

- Use `flowchart TD`.
- Emit `classDef` declarations in fixed order:
  `sysBoundary`, `container`, `datastore`, `queue`, `cache`, `component`,
  `external`, `personInternal`, `personExternal`, `deprecated`.
- L1: `SYS` is a single node with `:::sysBoundary`; no subgraph.
- L2: `SYS` is a `subgraph` containing container nodes; `EXT`/`PER` are outside.
- L3: the focus `CNT` is a `subgraph` containing component nodes; sibling
  containers, `EXT`, and `PER` are outside.
- Assign classes with `class <alias> <classDef>` in sorted alias order.

### 6.2 Aliases and labels

- Alias sanitization: replace `.` and `-` with `_`; if the result starts with a
  digit, prefix `N_`; if two IDs collide after sanitization, append `_2`, `_3`,
  ... in sorted ID order.
- Node labels use HTML:
  `<code>[ID]</code><br/><b>Name</b><br/><i>[Kind: type; tech]</i><br/>🏷️ Standards: ...`
- Omit `; tech` when empty and omit the standards line when absent.
- Boundaries use `<code>[SYS-ID]</code><br/><b>Name</b>`.
- Escape `&`, `<`, `>`, and `"` in all user text.

### 6.3 Edges

- Sync: `-->`.
- Async: `-.->` (dashed; Mermaid’s documented equivalent for an open async edge).
- Cross-boundary: still `-->`/`-.->` plus a computed `linkStyle` line; the label
  includes `🔒`.
- `linkStyle` index is the zero-based position of the edge in the emitted edge
  list. Emit one `linkStyle <index> stroke:#DC2626,stroke-width:2px,color:#DC2626`
  per cross-boundary edge, in ascending index order.
- Edge labels (v2.5): truncated via the shared `edge_label_lines` budget
  (`label_max_chars`, `label_max_lines`, `label_max_action_chars`), with the
  relationship-ID prefix groups keeping every relationship ID visible and
  `<br/>` joining the lines; the full label stays in the generated page's
  relationships table. The truncated lines escape each line's text and join
  with a literal `<br/>`.
- Boundary clusters (v2.5): `classDef` is not honoured on subgraph clusters,
  so L2/L3 also emit `style <boundary-alias>
  fill:<system_boundary fill>,stroke:<system_boundary stroke>,stroke-dasharray:4 4`
  (the deprecated palette when the boundary is deprecated).
- Edge labels include all constituent `REL-*` IDs and the merged action/protocol.

Example skeleton:

```mermaid
%% d4-generated: model-sha256=<hex> sidecar-sha256=<hex> schema_version=1.0 level=2 focus=- target=mermaid generator=d4-compiler/1.1.0
flowchart TD
  classDef sysBoundary fill:#F8FAFC,stroke:#64748B,stroke-width:2px,stroke-dasharray: 4 4,color:#334155
  classDef container fill:#DBEAFE,stroke:#1D4ED8,stroke-width:2px,color:#1E3A8A
  classDef datastore fill:#E0E7FF,stroke:#4338CA,stroke-width:2px,color:#312E81
  classDef queue fill:#FCE7F3,stroke:#BE185D,stroke-width:2px,color:#831843
  classDef cache fill:#CCFBF1,stroke:#0F766E,stroke-width:2px,color:#134E4A
  classDef component fill:#F0F9FF,stroke:#0284C7,stroke-width:1.5px,color:#0C4A6E
  classDef external fill:#E2E8F0,stroke:#475569,stroke-width:2px,color:#1E293B
  classDef personInternal fill:#DBEAFE,stroke:#1D4ED8,stroke-width:2px,color:#1E3A8A
  classDef personExternal fill:#FEF3C7,stroke:#B45309,stroke-width:2px,color:#78350F
  classDef deprecated fill:#F1F5F9,stroke:#94A3B8,stroke-width:2px,stroke-dasharray: 4 2,color:#64748B
  subgraph SYS_PAY["[SYS-PAY] Payment Processing Platform"]
    SYS_PAY_CNT_API["<code>[SYS-PAY.CNT-API]</code><br/><b>Payment Gateway API</b><br/><i>[Container: service; Go, gRPC, REST]</i><br/>🏷️ Standards: PCI-DSS v4.0"]:::container
  end
  class SYS_PAY sysBoundary
  EXT_STRIPE["<code>[EXT-STRIPE]</code><br/><b>Stripe Payment Gateway</b><br/><i>[External SaaS]</i>"]:::external
  SYS_PAY_CNT_API -->|"[REL-API-STRIPE-01] 🔒 Execute charge (HTTPS / JSON)"| EXT_STRIPE
  linkStyle 0 stroke:#DC2626,stroke-width:2px,color:#DC2626
```

## 7. Adapter B — Draw.io

**Minimum version:** Draw.io Desktop/CLI 24.0+.
**Format:** uncompressed `<mxfile>` XML, no base64/compressed diagram payload.

### 7.1 Structure and IDs

```xml
<mxfile host="d4" agent="d4-compiler/2.15.0" version="24.0.0">
  <!-- d4-generated: ... -->
  <diagram id="d4" name="[SYS-PAY] L2">
    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1"
                  tooltips="1" connect="1" arrows="1" fold="1" page="1"
                  pageScale="1" pageWidth="1169" pageHeight="827" math="0" shadow="0">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <!-- boundary / node / edge cells -->
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

- Do not emit a `modified` timestamp or any environment-dependent attribute.
- Boundary cell ID: `b-<sanitized-node-id>`.
- Node cell ID: `n-<sanitized-node-id>`.
- Actor label cell ID: `l-<sanitized-node-id>` (companion of the `n-` actor
  glyph; see the actor glyph rule below).
- Edge cell ID: `e-<sorted-constituent-rel-ids-joined>`.
- Every edge `source`/`target` MUST reference an existing cell. At L3, an edge
  endpoint that is the focus container references `b-<focus>`; other endpoints
  reference `n-<id>`. At L2, a system endpoint (not normally rendered) would
  reference `b-<sys>`; L1 uses `n-<sys>` because there is no boundary cell.
- Aliases are sanitized as in §6.2; collisions get deterministic suffixes.
- Parent/child:
  - L1: `SYS` node parent `1`.
  - L2: `SYS` boundary cell parent `1`; containers parent the boundary.
  - L3: focus `CNT` boundary parent `1`; focus components parent the boundary;
    sibling containers, `EXT`, and `PER` parent `1`.
- Geometry (v1.3): deterministic layered layout. The compiler assigns layers by
  longest path over the SCC condensation, orders with barycenter sweeps, and
  wraps over-wide layers. Boundary and node boxes use theme `layout` tokens.
  Contained nodes are children of the boundary with coordinates relative to it;
  outer nodes are absolute and may wrap into multiple columns.
- Actor glyph rule (v2.1.1, slots v2.4.0, avatar v2.15): the `umlActor` shape
  paints across its whole cell, so a full-size node cell stretches the
  figure. When a person node uses the `actor` shape (default
  `shapes.person`) or the v2.15 `avatar` shape, the compiler instead emits:
  - a glyph cell `n-<id>` with `value=""` at a fixed draw.io-native size —
    40×80 for `actor`, 40×48 for `avatar` — clamped to `min(width, box.width)`
    × `min(height, box.height)`, horizontally centered and top-aligned inside
    the layout box. The `avatar` glyph style is
    `shape=image;imageAspect=0;aspect=fixed;image=data:image/svg+xml,<url-encoded
    inline SVG>;strokeColor=none;fillColor=none;`: a 40×48 badge circle in the
    class fill/stroke with a solid head-and-shoulders silhouette in the class
    text colour (no external asset; deterministic), and
  - a label cell `l-<id>` (`text;html=1;whiteSpace=wrap;align=center;
    verticalAlign=top;`) carrying the full four-part label, spanning the
    layout box width directly below the glyph.
  With the optional v2.12 `layout.auto_node_height` token, each node's slot
  height grows to `ceil(estimated label height) + 8` (capped at
  `layout.max_node_height`). Since v2.13 the estimate uses the shared
  `d4_model.estimate_label_height` over the same rendered label text and
  per-part font sizes as the linter's vertical `D4-L058` check; since v2.14
  each line's face (0.6 em monospace for anatomy ID lines, sans-serif
  0.542 em otherwise) and the theme's label padding (`2 × node_padding` for
  left-aligned labels) are shared too. The default off keeps `node_height`.
  Actor label bands scale with the theme body size (`ceil(lines × 16 ×
  body/12)`), so actor labels fit at 14 px too.
  The layout reserves label height for actor slots: a `PER` node with the
  `actor` shape gets slot height `max(node_height, 80 + lines × 16)` (one
  16 px line per label part; 128 at the default `node_height: 100`); the
  v2.15 `avatar` shape uses the 48 px glyph height (`max(node_height,
  48 + lines × 16)`, so 100 at the default `node_height` and 96 when
  `node_height` is 64), so the label cell fits inside the slot without
  overflowing and bottom ports at the slot bottom sit below the label text. Rows and columns size to the
  tallest node in them; outer row channels use the actual row geometry.
  Outer columns wrap by width as well as height (v2.7; height-aware v2.10):
  when the theme sets `layout.outer_max_width`, at most `outer_max_width /
  (node_width + gap_x)` columns are preferred per side; but if the width cap
  would stack the columns past the scaled hard-viewport height budget (the
  D4-L057 viewport for the theme body size), columns are added back so the
  height budget always wins. Outer rows also align across a side's columns and
  the channels between rows use the actual row heights.
  Non-actor `shapes.person` themes keep the single labeled node cell.
- Actor edge ports (v2.1.1): `exitX`/`exitY`/`entryX`/`entryY` for glyph
  endpoints are fractions of the **glyph** cell, not clamped to `[0, 1]`, so
  each port still resolves to the original layout-box port point (e.g. a
  bottom port on a 100-high box against an 80-high glyph is `exitY=1.25`).
  Draw.io resolves unclamped fractions to exact points because the style pins
  `exitPerimeter=0`/`entryPerimeter=0`; all waypoints stay unchanged.
- Edges carry explicit ports and waypoints. Every segment is axis-aligned.
  Edge-label cells are children of the edge with a relative `x` chosen to clear
  all node boxes. The compiler does not emit a `modified` timestamp or any
  environment-dependent attribute.

### 7.2 Styles

Use these exact prefixes, then append `html=1;whiteSpace=wrap;`:

| Class | Style |
| :--- | :--- |
| System boundary | `rounded=1;dashed=1;dashPattern=4 4;fillColor=#F8FAFC;strokeColor=#94A3B8;fontColor=#1E293B;` |
| Container | `rounded=1;fillColor=#EFF6FF;strokeColor=#60A5FA;strokeWidth=1.5;fontColor=#1D4ED8;` |
| Datastore | `shape=cylinder3;boundedLbl=1;backgroundOutline=1;size=15;fillColor=#EEF2FF;strokeColor=#818CF8;strokeWidth=1.5;fontColor=#3730A3;` |
| Queue | `shape=hexagon;perimeter=hexagonPerimeter2;fixedSize=1;fillColor=#FFF1F2;strokeColor=#FB7185;strokeWidth=1.5;fontColor=#BE123C;` |
| Cache | `shape=cylinder3;boundedLbl=1;backgroundOutline=1;size=15;fillColor=#F0FDFA;strokeColor=#2DD4BF;strokeWidth=1.5;fontColor=#0F766E;` |
| Component | `rounded=0;fillColor=#F8FAFC;strokeColor=#38BDF8;strokeWidth=1.25;fontColor=#0369A1;` |
| External | `rounded=0;fillColor=#E2E8F0;strokeColor=#94A3B8;strokeWidth=1.5;fontColor=#334155;` |
| Person internal | `shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;outlineConnect=0;fillColor=#EFF6FF;strokeColor=#60A5FA;strokeWidth=1.5;fontColor=#1D4ED8;` |
| Person external | `shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;outlineConnect=0;fillColor=#FFFBEB;strokeColor=#FBBF24;strokeWidth=1.5;fontColor=#B45309;` |
| Actor label (internal) | `text;html=1;whiteSpace=wrap;align=center;verticalAlign=top;fontColor=#1D4ED8;` on cell `l-<id>` |
| Actor label (external) | `text;html=1;whiteSpace=wrap;align=center;verticalAlign=top;fontColor=#B45309;` on cell `l-<id>` |
| Deprecated modifier | append `dashed=1;dashPattern=4 2;fillColor=#F8FAFC;strokeColor=#CBD5E1;fontColor=#64748B;` |

Boundary cells append `html=1;whiteSpace=wrap;verticalAlign=top;`. The top
alignment keeps the boundary title in the container's top padding instead of
drawing it across the first row of children and their edges.

**Shape tokens (v2.15).** These apply only when a theme sets the relevant
`shapes` (or `palette.<class>.band_fill`) token; default and classic themes
render exactly as before.

- `shapes.system_boundary: header_band` emits a native Draw.io swimlane for
  the boundary cell:
  `shape=swimlane;horizontal=1;startSize=36;collapsible=0;` + radius prefix
  + `dashed=1;dashPattern=4 4;` (deprecated boundaries use `4 2`)
  + `fillColor=<band_fill or class fill>;swimlaneFillColor=<class fill>;`
  + stroke/font colour. The 36 px header band occupies the title strip the
  layout already reserves (`title_height = 36`), so boundary and child
  geometry are identical to the default theme. The boundary label is a
  padded chip: `<span style="display:inline-block;background-color:<fill>;
  border:1px solid <stroke>;color:<text>;padding:2px 8px;border-radius:<r>px;
  font-weight:600">[ID] Name</span>` with `r = shapes.corner_radius` (4 when
  unset; no radius at 0). The boundary cell appends
  `html=1;whiteSpace=wrap;verticalAlign=middle;align=left;spacingLeft=10;spacingRight=10;`
  so long titles wrap instead of truncating; deprecated boundaries use the
  deprecated palette.
- `shapes.corner_radius` (px): `rounded_rectangle` shapes (including
  `datastore`/`cache`/`queue` when set to `rounded_rectangle`) and the
  boundary/swimlane use `rounded=1;absoluteArcSize=1;arcSize=<r>;`; a value
  of `0` yields `rounded=0;`; `rectangle` shapes stay `rounded=0;`; when the
  token is absent the pre-v2.15 prefixes are unchanged.
- `shapes.person: avatar`: see the actor glyph rule above (40×48 inline-SVG
  avatar glyph in place of the 40×80 `umlActor` stick figure).

**Anatomy tokens (v2.11).** A theme may set `typography.id_size`,
`palette.id_text`, `layout.label_align` (`center`/`left`, default `center`)
and `layout.node_padding`. When any of these is set, node labels are emitted
as styled spans with the same four-part anatomy: the ID badge and stereotype
in `id_text` at `id_size`/body-1 px (monospace ID), the title at
`title_size`/`title_weight`, and the standards line at `id_size` in
`id_text`. Left alignment appends `align=left;spacingLeft=<pad>;
spacingRight=<pad>;` to node styles (and actor label cells). Edge tokens
`edges.stroke`, `edges.width`, `edges.label_background` and
`edges.label_border` add `strokeColor`/`strokeWidth` to edges (cross-boundary
still overrides) and `labelBackgroundColor`/`labelBorderColor`/
`labelBorderWidth=1` to edge labels. Themes without anatomy tokens render
exactly as before.

### 7.3 Labels and edges

- Use `html=1`; labels are the same four-part HTML as Mermaid, with `<br>`.
- Escape `&`, `<`, `>`, `"`.
- Sync edge: `endArrow=block;endFill=1;`.
- Async edge: `dashed=1;endArrow=open;endFill=0;`.
- Cross-boundary: `strokeColor=#DC2626;strokeWidth=<palette.cross_boundary.width>;`
  (default `1.5`) plus `🔒` in the label.
- Edge label style: `edgeLabel;html=1;align=center;verticalAlign=middle;resizable=0;points=[];`.
- Edge labels are child cells of the edge with `x` in the mxGraph range
  `[-1, 1]`: `-1` is the source, `0` is the midpoint, and `1` is the target. The
  compiler converts its internal `[0, 1]` path ratio with `x = 2 * ratio - 1`.
  An optional `mxPoint as="offset"` carries a pixel offset from that point.
- The compiler treats nodes, previously placed labels, and other edges' segments
  as obstacles, tries path positions and offsets, and prefers an edge-free
  position before falling back to a node/label-clear one.
- Budget-aware placement ladder (v2.9, retuned v2.10): label dimensions
  scale with the theme body size, and the obstacle model includes every
  node and placed label. Labels are placed in a pre-pass ordered largest
  label first, and offset ranges are expressed in **label heights** rather
  than pixel steps:
  - **standard** ±2 label heights, **wide** ±4 label heights — each tried
    full label then compact ID-only label (every relationship ID visible,
    `🔒` kept for cross-boundary, full text in the tooltip);
  - **escape** rungs ±8, ±16, ±24 label heights only when no rung within
    the wide cap finds a clear slot.
  Within each rung the compiler prefers a slot inside the content bounds
  (the union of node boxes) so labels do not expand the published canvas
  when an in-bounds slot exists. Every rung must clear all nodes and placed
  labels (edge-segment clearance is preferred but best-effort). Only when
  every rung fails does it fall back to the midpoint/placed-only position
  and emit a compile warning that the view is too dense for the theme's
  label budget.
  In that last-resort fallback the edge's own endpoint node boxes are
  preferred obstacles (v2.9.1): a degraded slot avoids the endpoints while
  one that is still clear of placed labels exists, so degradation does not
  hide the node the edge points at; the linter flags a label covering an
  endpoint's text band as `D4-L061`.
- Edges emit `exitX`/`exitY` and `entryX`/`entryY` ports and orthogonal
  `<Array as="points">` waypoints. Long edges route through side channels;
  boundary crossings route through row gaps and inter-column channels.
- Node labels wrap inside their fixed-width boxes. Edge labels wrap to
  `layout.label_max_chars`, are limited to `layout.label_max_lines`, and ellipsize
  the action text after `layout.label_max_action_chars`; every relationship ID
  remains visible and the full label is stored in the Draw.io `tooltip`.
- Draw.io manual layout is not supported in v1.3; a generated `.drawio` is a
  build product and MUST NOT be hand-edited. Manual presentation copies belong
  outside the tracked artifact path.

## 8. Adapter C — PlantUML C4

**Minimum version:** C4-PlantUML 2.10.0+ and PlantUML 1.2024+.

### 8.1 Includes and tags

- L1/L2: `!include <C4/C4_Container>`.
- L3: `!include <C4/C4_Component>`.
- Every file starts with `@startuml` and ends with `@enduml`; the PlantUML
  CLI and server renderers reject unterminated files with
  "No diagram found".
- Define `AddElementTag` and `AddRelTag` for the palette, async, cross-boundary,
  and deprecated modifiers. Do not rely on default C4 colors.
- Tag the system and boundaries with the D4 palette (v2.5): `d4_system`
  (system_boundary palette) on the L1 `System` and the L2/L3 boundary macros,
  `d4_deprecated` when the boundary is deprecated.
- Emit `hide stereotype` after the skinparams: tag ids are internal styling
  hooks and must not render as element stereotype text.
- The cross-boundary rel tag carries `$lineThickness` from
  `palette.cross_boundary.width` so the theme's print-friendly edge weight
  applies to PlantUML as well (C4-PlantUML 2.10.0+ signature).
- Element labels use the same four-part anatomy as the other adapters (v2.5)
  via PlantUML creole: plain `[ID]` line, `**Name (status)**`, `//<Kind:
  type; tech>//`, and the standards line; the C4 technology/description
  parameters stay empty so no raw enum or duplicated prose renders.
- Relationship labels (v2.5): truncated via the shared `edge_label_lines`
  budget with literal `\n` line breaks; set `skinparam ArrowFontName` from
  the theme font stack (relationship labels do not inherit
  `defaultFontName`); the full label stays in the generated page's
  relationships table.

```plantuml
' d4-generated: model-sha256=<hex> sidecar-sha256=<hex> schema_version=1.0 level=2 focus=- target=plantuml generator=d4-compiler/1.1.0
@startuml
!include <C4/C4_Container>

AddElementTag("d4_system", $bgColor="#F8FAFC", $borderColor="#94A3B8", $fontColor="#1E293B")
AddElementTag("d4_container", $bgColor="#EFF6FF", $borderColor="#60A5FA", $fontColor="#1D4ED8")
AddElementTag("d4_db", $bgColor="#EEF2FF", $borderColor="#818CF8", $fontColor="#3730A3", $shape=Cylinder())
AddElementTag("d4_queue", $bgColor="#FFF1F2", $borderColor="#FB7185", $fontColor="#BE123C", $shape=Queue())
AddElementTag("d4_cache", $bgColor="#F0FDFA", $borderColor="#2DD4BF", $fontColor="#0F766E", $shape=Cylinder())
AddElementTag("d4_component", $bgColor="#F8FAFC", $borderColor="#38BDF8", $fontColor="#0369A1")
AddElementTag("d4_ext", $bgColor="#E2E8F0", $borderColor="#94A3B8", $fontColor="#334155")
AddElementTag("d4_person_internal", $bgColor="#EFF6FF", $borderColor="#60A5FA", $fontColor="#1D4ED8")
AddElementTag("d4_person_external", $bgColor="#FFFBEB", $borderColor="#FBBF24", $fontColor="#B45309")
AddElementTag("d4_deprecated", $bgColor="#F8FAFC", $borderColor="#CBD5E1", $fontColor="#64748B", $borderStyle=DashedLine())
AddRelTag("async", $lineStyle=DashedLine())
AddRelTag("cross_boundary", $lineColor="#DC2626", $textColor="#DC2626", $lineThickness=1.5)
AddRelTag("deprecated", $lineColor="#CBD5E1", $textColor="#64748B", $lineStyle=DashedLine())
skinparam defaultFontName Inter
skinparam defaultFontSize 12
hide stereotype

System_Boundary(SYS_PAY, "[SYS-PAY] Payment Processing Platform") {
  Container(SYS_PAY_CNT_API, "[SYS-PAY.CNT-API] Payment Gateway API", "service; Go, gRPC, REST", "Standards: PCI-DSS v4.0", $tags="d4_container")
}
System_Ext(EXT_STRIPE, "[EXT-STRIPE] Stripe Payment Gateway", "external_saas", $tags="d4_ext")
Rel(SYS_PAY_CNT_API, EXT_STRIPE, "[REL-API-STRIPE-01] 🔒 Execute charge", "HTTPS / JSON", $tags="cross_boundary")
@enduml
```

### 8.2 Macros by level

| Level | Container macros |
| :--- | :--- |
| L1 | `System`, `System_Ext`, `Person`, `Person_Ext`, `Rel` |
| L2 | `System_Boundary` + `Container`/`ContainerDb`/`Queue`/`ContainerQueue`/`Container_Boundary` as applicable |
| L3 | `Container_Boundary` + `Component`, collapsed sibling `Container`, `System_Ext`, `Person_Ext` |

Map the four-part anatomy as follows:

- `label`: `[ID] Name` plus ` (planned)`/` (deprecated)`.
- `technology`: `type; tech_stack` (omit `; tech` when empty).
- `description`: `Standards: ...` (omit when absent).
- Persons: `Person` for `internal_person`, `Person_Ext` for `external_person`.
- Boundaries: the `System_Boundary`/`Container_Boundary` label is `[ID] Name`.

### 8.3 Edges

- Sync: `Rel(...)` with no async tag.
- Async: `Rel(..., $tags="async")`.
- Cross-boundary: add `cross_boundary` to tags and include `🔒` in the label.
- Deprecated: add `deprecated` to tags; the line is muted/dashed.
- Sort `Rel` declarations by rendered source, target, sync, then constituent IDs.

## 9. Adapter D — Structurizr DSL

**Target:** `structurizr`
**Artifact:** `.dsl`
**Minimum version:** Structurizr CLI `v2026.09.19` or later.

### 9.1 Structure

- Emit a Structurizr DSL workspace with a `model` and `views` block.
- The provenance header is the first line using a `//` comment.
- Use the same rendered nodes and aggregated edges as the other adapters.
- Place the system, containers, and components in the C4 hierarchy:
  - `SYS-*` → `softwareSystem`
  - `CNT-*` → `container` inside the system
  - `CMP-*` → `component` inside the focus container
  - `EXT-*` → external `softwareSystem`
  - `PER-*` → `person` (with `External` tag for external people)
- Use one view per artifact:
  - L1 → `systemContext`
  - L2 → `container`
  - L3 → `component` for the focus container
- Use `include *` and `autoLayout tb`.

### 9.2 Labels and tags

- Element names include `[ID] Name` (and ` (planned)`/` (deprecated)` when
  applicable), so diagram checks can find the traceability ID.
- Element descriptions (v2.5): the description positional is an empty string.
  Sidecar `description` prose renders inside every Structurizr element, which
  the other adapters omit; the prose stays in the generated page's node
  notes.
- Use D4 style tags: `d4-system`, `d4-container`, `d4-database`, `d4-queue`,
  `d4-cache`, `d4-component`, `d4-external`, `d4-person-internal`,
  `d4-person-external`, `d4-deprecated`.
- Relationship tags: `async` for `sync: false`, `cross_boundary` for an `EXT-*`
  crossing, and `deprecated` for deprecated relationships.
- Relationship descriptions (v2.5): truncated via the shared
  `edge_label_lines` budget (single line; Structurizr wraps visually); the
  full label stays in the generated page's relationships table.

### 9.3 Styles

Emit `styles` with the D4 palette:

```text
element "d4-system" { background "#F8FAFC" color "#334155" stroke "#64748B" border dashed shape RoundedBox }
element "d4-container" { background "#DBEAFE" color "#1E3A8A" stroke "#1D4ED8" shape RoundedBox }
element "d4-database" { background "#E0E7FF" color "#312E81" stroke "#4338CA" shape Cylinder }
element "d4-queue" { background "#FCE7F3" color "#831843" stroke "#BE185D" shape Hexagon }
element "d4-cache" { background "#CCFBF1" color "#134E4A" stroke "#0F766E" shape Cylinder }
element "d4-component" { background "#F0F9FF" color "#0C4A6E" stroke "#0284C7" shape Component }
element "d4-external" { background "#E2E8F0" color "#1E293B" stroke "#475569" shape Box }
element "d4-person-external" { background "#FEF3C7" color "#78350F" stroke "#B45309" shape Person }
element "d4-person-internal" { background "#DBEAFE" color "#1E3A8A" stroke "#1D4ED8" shape Person }
element "d4-deprecated" { background "#F1F5F9" color "#64748B" stroke "#94A3B8" border dashed }
relationship "async" { style dashed }
relationship "cross_boundary" { color "#DC2626" thickness 2 }
relationship "deprecated" { color "#94A3B8" style dashed }
```

### 9.4 Determinism

- Sort aliases, elements, and relationships deterministically.
- Do not emit timestamps, absolute paths, or random view keys.
- Use fixed view keys `L1`, `L2`, `L3`.
- Validate with `structurizr validate -w <file>` when the CLI is available. The
  Docker image is a convenient zero-Java-install option:

  ```bash
  docker run --rm -v "$PWD:/workspace" -w /workspace \
    structurizr/structurizr:2026.09.19 \
    validate -w examples/payment/diagrams/architecture-L2.dsl
  ```

  The golden tests do not require the CLI.

## 10. Adapter E — Markdown page

**Target:** `markdown`
**Artifact:** `.md`

- Emit a provenance header as an HTML comment on the first line.
- Title (v2.8): `Name — L<level> <View>` — the human name first, with the
  traceability ID as a code chip on the metadata line
  (`**Traceability:** `[ID]``). When compiled from a named view
  (`d4.views.yaml`), the view name is appended to the title and the
  metadata line (`**Named view:** <name>`) so two pages never share an H1.
- Metadata line: `**View:**` plus the named view and `**Focus:**` only when
  a focus exists (never `Focus: —`); the Mermaid link is labelled
  `Mermaid source`.
- Add a human-readable `## Overview` with the view scope and node/relationship
  counts.
- Embed the Mermaid adapter body in a fenced `mermaid` block.
- Add a `## Legend` section (v2.8): one theme-styled chip
  (`span.d4-chip` with the palette fill/stroke/text) per visual class
  present in the view (system boundary included at L2/L3), a
  cross-boundary chip when any crossing exists, and an async note when any
  async edge exists.
- Add `## Nodes` and `## Relationships` as HTML tables (wrapped in
  `<div class="d4-table-wrap">` for column-width scrolling, v2.10) with the
  `d4-table` class hooks: `td.d4-id` code chips, `td.d4-status`, `td.d4-std`,
  and `span.d4-muted` endpoint IDs under the human name. The Kind column
  shows the human kind and type label — never the raw enum. Columns that are
  empty in every row (Technology, Status all-active, no Standards) are
  omitted, and the Relationships table also omits the Sync and Status
  columns when those values are constant across the view (v2.10).
  Relationships render one row per relationship (aggregated groups expand),
  and each row carries the relationship's **own** label, protocol, sync mode
  and status — never the aggregated edge's combined values (v2.10).
- Add a `### Node notes` section: name first, ID chip, `owner:` meta, then
  the description.
- Add a `## Boundary crossings` section when any edge crosses an `EXT-*`
  boundary, one bullet per relationship ID.
- Ship the styling hooks as a recipe: `templates/publishing/d4-docs.css`
  (see [publishing.md](publishing.md)); the pages render unstyled without it.
- Link to the sidecar and, when a Mermaid target exists for the same
  level/focus, the `.mmd` file. Links are computed from the declared
  Markdown output path so output is byte-identical when compiled elsewhere.
- Mark the page as generated; it is never hand-edited.

## 11. Adapter F — Architecture index

**Target:** `architecture-index`
**Artifact:** `.md` landing page
**Level:** 1 only.

- Emit an HTML-comment provenance header on the first line.
- Title includes `[SYS-ID]` and the system name.
- Embed the L1 System Context Mermaid view.
- Add a `## Detailed views` section with links to every other declared render
  target, grouped by L1/L2/L3. Do not include traceability IDs in the link
  labels beyond the L1 view.
- Link the sidecar.
- Compute links from the declared index output path so output remains
  byte-identical when compiled elsewhere.
- The linter checks local links and that every declared target is linked.

## 12. Ticket mode

`tickets` emits deterministic Markdown:

```markdown
## D4-T-XXXXXXXX — [CNT-ID] Implement <name>
**Ticket ID:** `D4-T-XXXXXXXX`
**Type:** Epic
**Status:** planned
**Traceability:** `CNT-ID`
**Description:** ...
**Standards:** ...
**Acceptance criteria:**
- [ ] Implement the behaviour described above.
- [ ] Add `@arch-id: CNT-ID` to the implementation.
- [ ] Add a contract/integration test referencing the ID.
- [ ] Replace `D4-T-XXXXXXXX` with the tracker ticket ID in `plan_refs` when filed.
```

Rules:

- Include `planned` and `active` entities whose `plan_refs` is empty.
- Skip `deprecated`; skip any entity with non-empty `plan_refs`.
- Sort by type (`CNT`, `CMP`, `REL`) then ID.
- Each ticket gets a stable `D4-T-<8 hex>` ID derived from its entity ID, so
  regeneration is diff-stable.
- Relationships use `label`, not `name`.
- A relationship ticket without an explicit `description` synthesizes one from
  `label`, `source`, `target`, `protocol`, `sync`, `data_classification`, and
  `resilience`.
- The ticket body must include the required annotation and test-name convention.
- Ticket mode does not emit a provenance header; it is not a compiled diagram.

## 12a. Registry-level system map

The system map is a separate compiled view of cross-system relationships. It
does not alter per-sidecar L1/L2/L3 output.

```bash
python3 tools/d4_compile.py system-map \
  --registry d4.registry.yaml \
  --target mermaid \
  --out architecture/system-map.mmd \
  [--theme path/to/d4.theme.yaml] \
  [--json]
```

Rules:

- Nodes: every registered system, rendered as a system boundary/black box.
- Edges: relationships whose target is a fully qualified `SYS-*` node in
  another registered system, aggregated by `(source_system, target_system,
  sync)`.
- Edge labels contain every constituent `SYS-ID/REL-ID` and the merged
  relationship labels.
- Nodes sort by system ID; edges sort by source, target, sync.
- The header is:
  `d4-generated: registry-sha256=<64-hex> [theme fields] systems=<n> edges=<n> target=system-map generator=d4-compiler/<semver>`.
- `registry-sha256` hashes the registry content with sidecar paths relative to
  the registry, so a checkout location does not change the hash.
- Mermaid is supported in v1.2. Other system-map targets are deferred.

## 13. Diagnostics

Use stable codes and actionable messages:

| Code | Meaning |
| :--- | :--- |
| `D4-E001` | YAML parse or duplicate-key error |
| `D4-E002` | JSON Schema validation failure |
| `D4-E003` | Unknown/duplicate/reserved ID |
| `D4-E004` | Unresolved `source`/`target` or self-edge |
| `D4-E005` | Invalid focus/level combination |
| `D4-E006` | Unsupported target |
| `D4-E007` | I/O failure |
| `D4-E008` | Unfilled `{{placeholders}}` in the scaffold |

Diagnostics go to stderr. `--json` adds a structured object with `code`,
`severity`, `message`, `path`, and `id` when available.

## 14. Testing requirements

- Unit tests for ID parsing, endpoint promotion, aggregation, escaping, sorting,
  and status modifiers.
- Golden tests for **all five targets × all three levels** (fifteen artifacts) plus the architecture index,
  using the reference example and focus `SYS-PAY.CNT-API`.
- Hostile-label tests: quotes, brackets, HTML, newlines, emoji, backslashes.
- Determinism: compile each golden twice and byte-compare.
- Provenance: recompute hashes and verify headers.
- Ticket-mode golden tests for planned/active/deprecated/`plan_refs` cases.
- Repository scripts: `scripts/compile-all.py --check` for committed-artifact
  freshness and `scripts/check-determinism.py` for byte-identical repeat runs.
- Theme loading, default/override merge, invalid-theme diagnostics, and CLI/config
  selection (v1.1).
- Registry system map: cross-system aggregation, registry hash, deterministic
  output, and a committed golden (v1.2).

## 15. Agent workflow

1. Read the sidecar and confirm `schema_version` and requested level/focus.
2. Run `render` with the exact target/level/focus.
3. Check the exit code and diagnostics; never patch the generated file by hand.
4. Verify the provenance header and compare `model-sha256` if the linter reports
   drift.
5. Run `tickets` when the user asks for a work breakdown; write issued ticket IDs
   back to `plan_refs` in the sidecar.
6. Commit the sidecar and the regenerated text artifacts together.
