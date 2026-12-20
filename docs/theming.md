# Diagram Themes (v2.3)

**Status:** v2.3 implemented. The default theme, loader, config key, CLI
selection, adapter application, theme provenance, layered layout,
readability tokens, cross-boundary thickness in every adapter, and the
vendored classic theme are implemented.

D4 ships a built-in `default` theme with a modern presentation:
a light slate canvas, soft blue/indigo/rose/teal accents, rounded component and
external nodes, and the sans-serif stack
`Inter, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif`.
Projects can override presentation tokens to match an in-house style without
changing the sidecar, IDs, traceability, or semantic diagram rules. A vendored
[`themes/classic.yaml`](../themes/classic.yaml) reproduces the pre-v2.1 look
for projects that prefer it.

## Configure a theme

Reference a theme file from [`d4.config.yaml`](getting-started.md#7-run-the-gate):

```yaml
theme: ./themes/acme.yaml
```

If `theme` is omitted, the built-in default is used. The scaffold includes
[`themes/default.yaml`](../templates/project/themes/default.yaml) as a starting
point; copy it and override only the tokens you need.

## Theme file

```yaml
theme_version: "1.0"
name: acme
extends: default

palette:
  container:
    fill: "#E8F1FF"
    stroke: "#2457A6"
    text: "#102A4C"
  component:
    fill: "#F4FAFF"
    stroke: "#2E75B6"

typography:
  font_family: ["Inter", "sans-serif"]
  body_size: 12

layout:
  node_width: 260
  node_height: 104
  gap_y: 60
  max_layer_width: 1600
  outer_max_height: 1200
  label_max_chars: 36
  label_max_lines: 3
  label_max_action_chars: 72

canvas:
  background: "#FFFFFF"
```

Only `extends: default` is supported in v1.3. Arbitrary theme-to-theme
inheritance and per-sidecar themes are deferred.

## Themeable tokens

- `palette` — fill, stroke, text, and border width per visual class
  (`system_boundary`, `container`, `datastore`, `queue`, `cache`, `component`,
  `external`, `person_internal`, `person_external`, `deprecated`, and
  `cross_boundary`). Optional `palette.id_text` (v2.11) is the muted colour
  of the ID badge and stereotype text; it is validated for contrast against
  `canvas.background`.
- `typography` — font family, title/body/code sizes, title weight, and
  optional `id_size` (v2.11; the ID badge font size). The default font stack
  is applied consistently in Mermaid, Draw.io, and PlantUML.
- `layout` — node dimensions, gaps, boundary padding, outside column, layered
  layout width and height caps, and edge-label wrapping:
  - `label_align` / `node_padding` (v2.11) — node label alignment
    (`center` default, or `left` for the reader-first anatomy) and the
    horizontal padding applied with left alignment.
  - `node_width` / `node_height` — node box size.
  - `auto_node_height` / `max_node_height` (v2.12, shared estimator v2.13) —
    when `auto_node_height: true`, each node grows to fit its wrapped label
    lines and is capped at `max_node_height`, so a long tech stack does not
    force a project-wide node_height increase that breaches the hard
    viewport. The layout and the linter's `D4-L058` vertical check use the
    same estimator over the same rendered text (bracketed stereotype,
    emoji-prefixed standards, per-part font sizes on anatomy themes).
    Default off.
  - `gap_x` / `gap_y` — horizontal and vertical spacing. `gap_y` is also the
    channel height used by edge routing and labels.
  - `boundary_padding` — inner padding of the system/focus boundary.
  - `outside_x` / `outside_gap` — legacy outside-column placement; the layered
    layout uses `outside_gap` as the gap between the boundary and outer columns.
  - `max_layer_width` — wrap a layer into extra rows above this width.
  - `outer_max_height` — wrap outer nodes into extra columns above this height.
  - `outer_max_width` (v2.7, height-aware v2.10) — cap the width outer columns
    contribute per side. Columns stack more nodes while they fit the scaled
    hard-viewport height budget; if the cap would make the stack taller
    than that, columns are added back so the height budget always wins.
  - `display_width` (v2.6) — the width the diagram is displayed at (for
    example the documentation content column); minimum 1 (`0` is rejected
    since it would silently disable D4-L062). Recorded in the provenance
    header; the linter evaluates the reader budget against it (D4-L062).
  - `label_max_chars` / `label_max_lines` — edge-label line width and maximum
    lines.
  - `label_max_action_chars` — maximum action/protocol text before ellipsis; the
    full text remains in the Draw.io tooltip.
- `edges` — routing, rounding, sync arrow, async dash, plus the v2.11
  presentation tokens: `stroke` and `width` (muted connector colour/weight,
  colour stays reserved for cross-boundary), and `label_background` /
  `label_border` (chip-like edge labels).
- `shapes` — per-class shape variants plus the v2.15 shape tokens:
  - `person` — `actor` (default `umlActor` stick figure, 40×80 glyph with a
    companion label cell), `avatar` (v2.15 filled 40×48 inline-SVG
    head-and-shoulders glyph in the class fill/stroke/text colours, same
    companion label cell) or `rectangle` (single labeled cell).
  - `system_boundary` — `boundary` (default dashed rounded box),
    `rounded_rectangle`, or `header_band` (v2.15 native Draw.io swimlane: a
    tinted header band from `palette.system_boundary.band_fill` falling back
    to the class fill, with a padded title chip in the class fill/stroke/text
    that wraps with the label; the band occupies the 36 px title strip the
    layout already reserves, so boundary and child geometry are unchanged).
    Optional `palette.<class>.band_fill` is validated for text contrast
    (≥ 3:1) like the other fills.
  - `container`, `component`, `external` — `rounded_rectangle` or `rectangle`;
    `datastore` / `cache` — `cylinder`, `rectangle` or (v2.15)
    `rounded_rectangle`; `queue` — `hexagon`, `rectangle` or (v2.15)
    `rounded_rectangle`.
  - `corner_radius` (v2.15, px) — one absolute radius
    (`rounded=1;absoluteArcSize=1;arcSize=<r>;`) shared by every
    `rounded_rectangle` shape and the boundary/swimlane; `rectangle` stays
    sharp; `0` disables rounding. Absent keeps the pre-v2.15 Draw.io
    defaults.
- `canvas` — background. The default canvas is `#F8FAFC`. Structurizr rounds
  relationship thickness to the nearest positive integer when a theme requests
  a fractional width.

The schema is [`schema/d4-theme.schema.json`](../schema/d4-theme.schema.json).

## Cross-boundary width and printing

`palette.cross_boundary.width` drives the red cross-boundary edge weight in
**every** diagram adapter: Mermaid `linkStyle` stroke-width, Draw.io
`strokeWidth`, PlantUML `AddRelTag(..., $lineThickness=...)`, and Structurizr
relationship `thickness` (rounded to the nearest positive integer). The
default is `1.5`; for monochrome printing or faint projectors, raise it in a
project theme:

```yaml
palette:
  cross_boundary:
    stroke: "#DC2626"
    text: "#DC2626"
    width: 2
```

Keep the cross-boundary and deprecated colors as-is: both sit near the WCAG AA
threshold and should not be lightened. If a print pipeline needs more, prefer
raising the cross-boundary width over changing colors.

## The reader profile

[`themes/reader.yaml`](../themes/reader.yaml) is the recommended publishing
profile (DEC-D4-084, from pilot review 049): body 14 / title 18, layout wrap
at 1100, and `layout.display_width: 688` declaring the docs content column.
With a display width declared, the compiler records `display-width=<n>` in
the provenance header and the linter warns (`D4-L062`) when the effective
body font size at that width drops below 9 px — the bar for text a reader can
actually read in the page column. Views that still warn are too dense for
the column: split the view (see the D4-L057 density budget) rather than
shrinking text further. Select it with
`--theme themes/reader.yaml`, or copy the tokens into a project theme (keep
the project's `node_width` override if long IDs need it).

**Status (pilot review 055):** the reader profile remains opt-in. v2.7–v2.10
shipped the profile's node width (280), a height-aware outer column cap
(`outer_max_width: 800`), a type-scale viewport budget, and the budget-aware
placement ladder (fine offsets in label-height ranges, compact fallback,
in-bounds preference) — the pilot's 21-view snapshot lints with 0 errors and
0 D4-L061 overlaps in all reader variants, though dense views keep `D4-L058`
vertical-fit warnings and `D4-L062` notes. Verify with the linter before
publishing; split views that still exceed the density budget.

## The classic theme

[`themes/classic.yaml`](../themes/classic.yaml) reproduces the pre-v2.1
default look: the v1.x palette with 2px element strokes, rectangle component
and external shapes, a white canvas, cross-boundary width `2`, and no custom
font stack (`font_family: []` keeps renderer default fonts). Layout tokens
are identical to the modern default, so geometry and routing match exactly.
Select it with `--theme themes/classic.yaml` or copy it into the project
`themes/` directory. Mermaid/PlantUML warn about tokens they cannot express
(rectangle shapes, element border widths) — the warnings are expected and the
tokens are applied where supported.

## The anatomy candidate theme

[`themes/anatomy-candidate.yaml`](../themes/anatomy-candidate.yaml) is the
anatomy candidate from the P2 review (data-platform reviews 049/056): light
per-class tinted cards (each ≥ 1.05:1 against the `#F1F5F9` canvas) with one
accent hue per class, a left-aligned reader-first anatomy (small muted
monospace ID, larger near-black title, muted stereotype), chip-style edge
labels (white background, hairline `#CBD5E1` border), and muted slate
connectors with colour reserved for cross-boundary edges. It uses the v2.11
tokens (`typography.id_size`, `palette.id_text`, `layout.label_align`,
`layout.node_padding`, `edges.stroke`, `edges.width`,
`edges.label_background`, `edges.label_border`) plus the v2.12 tokens
`layout.display_width: 688` and `layout.auto_node_height: true` with
`layout.max_node_height: 136`.

The v2.15 shape-level P2 items (057 priority order) are in the candidate's
`shapes` block: `person: avatar` (filled avatar actors), `system_boundary:
header_band` with `palette.system_boundary.band_fill: "#E2E8F0"` (tinted
header band and padded title chip), `datastore: rounded_rectangle` /
`cache: rounded_rectangle` (flattened cylinders), and `corner_radius: 10`
(one shared radius scale for cards and the boundary). Emoji edge markers
were declined by the consumer and stay unchanged.

It is opt-in only — the default remains the modern style. Draw.io applies
all tokens; Mermaid/PlantUML/Structurizr emit their usual unsupported-token
warnings.

**Long-ID models (reads 056/057/058):** the candidate ships the default
`node_width: 240`. A card must fit its longest unbroken token (the ID has no
wrap opportunity). Count the rendered ID line including its `[...]` brackets:

    sans-serif (default/reader): node_width ≥ 6.5 × longest ID line + 16 px
                                 (at body_size 12, scaled by body_size/12)
    anatomy themes:              node_width ≥ 0.6 × id_size × longest ID line
                                             + 2 × node_padding

On anatomy themes the ID/boundary lines are rendered monospace at `id_size`
(0.6 em per character), and the allowance is `2 × layout.node_padding` when
`label_align: left` is set (default 8 px per side otherwise, so 16 px for
the default and reader themes). At `id_size: 10` and `node_padding: 12`, a
73-character rendered ID line needs `0.6 × 10 × 73 + 24 = 462 px`; the
common monospace faces DejaVu Sans Mono and Liberation Mono are about
0.602 em, so add a few px (a 465 px card fits the pilot's 73-character ID).
`D4-L058` prints the width a label needs (`need ≥ N px vs W px`), measured
with each line's rendered font size and face — monospace 0.6 em for anatomy
ID lines, sans-serif 0.542 em otherwise (the standards line is rendered
sans-serif at `id_size`). At `id_size: 10` and `node_padding: 12` the 340 px
pilot card fits rendered ID lines up to 52 characters; for the pilot's
`SYS-DATA-PLATFORM…` IDs 340 remains the working value, while 50–73-character
fixtures should use the formula. At 240 the long IDs wrap mid-token and the
last stereotype line clips.

**Measured render inset (059):** a real Draw.io export of the anatomy
candidate places text 14 px inside the card on the left and leaves an inner
label box of width − 26 px, while the estimate allows `2 × node_padding`
= 24 px. With the 0.602 em faces the estimate can therefore be 1.5–4 px
optimistic for the longest lines; the 0.6 em formula is exact for the inner
box and a 465 px card keeps a 73-character ID safely inside the border
(flush with the inner box). Add ~4 px when you want a strict margin.

**Over-long tokens and the vertical estimate (057):** a token wider than
the box counts as one line in the vertical estimate, matching the renderer
(which does not wrap an unbroken token). Clear the width warning first —
`D4-L058` reports both, and the vertical check assumes the width fits.

**Vertical estimate constant (058):** the estimate uses 16 px per 12 px
(1.333 em) line height; the Draw.io render uses `line-height: 1.2`, so the
estimate is deliberately conservative (a node that fits the estimate fits
the render; the 120 px card in 058 held about 84 px of text). Tightening the
constant to 1.2 em would shorten cards and views and is an option for a
future release if the hard viewport needs it.

## Layout and readability (v1.3)

Draw.io output uses a deterministic layered layout:

- Strongly connected components are collapsed for layer assignment; layers use
  longest-path ranking and barycenter ordering with ID tie-breaks.
- Over-wide layers wrap into extra rows; over-tall outer columns wrap into extra
  columns.
- Edges use orthogonal routes with explicit ports and waypoints. Long edges use
  side channels; outer edges use row gaps and inter-column channels.
- Edge labels wrap to `label_max_chars`, are limited to `label_max_lines`, and
  ellipsize the action text after `label_max_action_chars`. The full relationship
  IDs and the full label remain in the artifact and the Draw.io tooltip.
- Label placement treats nodes, previously placed labels, and other edges'
  segments as obstacles and tries perpendicular offsets before falling back to
  the midpoint.
- Mermaid, PlantUML, and Structurizr keep their native layout engines. Layout
  tokens that those renderers cannot express produce warnings.

The linter checks Draw.io geometry with `D4-L058` (label width), `D4-L061`
(label/node or label/label overlap), and `D4-L059` (edge through a non-incident
node, non-orthogonal segment, or excessive crossings). Density budgets are
`D4-L057`; see [linter.md](linter.md).

## Validation

The loader rejects themes whose text/fill contrast is below `3:1` and the JSON
Schema rejects attempts to change locked tokens, such as making async arrows
solid. The compiler still warns when a valid token cannot be expressed by a
particular renderer.

## Semantic invariants

These are **not** themeable:

- Visual classes and their required distinctions.
- The four-part node anatomy and ID badge.
- `planned` / `deprecated` suffixes; `active` has no suffix.
- Async edges remain dashed with an open arrow.
- Cross-boundary edges remain visually distinct and carry the lock.
- Deprecated nodes and edges remain muted and dashed.
- Deterministic ordering and provenance.

A theme that removes an invariant or makes classes indistinguishable is invalid.

## CLI selection

Both tools accept a one-off theme override:

```bash
python3 tools/d4_compile.py render --arch system.arch.yaml \
  --target mermaid --level 2 --out docs/architecture/L2.mmd \
  --theme ./themes/acme.yaml

python3 d4_linter.py --arch system.arch.yaml \
  --config d4.config.yaml --theme ./themes/acme.yaml
```

Use the same theme for compile and lint. A mismatch will be reported as theme
drift once T-5.4 lands.

## Current limitations

- Some tokens are best-effort per renderer. The compiler warns when a token
  cannot be applied instead of silently ignoring it.
- Custom-theme artifacts carry `theme-name`/`theme-sha256`; lint without the same
  theme/config is a `D4-L053` error.
- Theme inheritance beyond `default`, per-sidecar themes, icons, and tech-stack
  logos are deferred.
