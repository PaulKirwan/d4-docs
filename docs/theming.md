# Diagram Themes (v1.1)

**Status:** v1.1 in progress. The default theme, loader, config key, CLI
selection, adapter application, and theme provenance are implemented.

D4 ships a built-in `default` theme that reproduces the v1.0 visual contract.
Projects can override presentation tokens to match an in-house style without
changing the sidecar, IDs, traceability, or semantic diagram rules.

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

canvas:
  background: "#FFFFFF"
```

Only `extends: default` is supported in v1.1. Arbitrary theme-to-theme
inheritance and per-sidecar themes are deferred.

## Themeable tokens

- `palette` — fill, stroke, text, and border width per visual class
  (`system_boundary`, `container`, `datastore`, `queue`, `cache`, `component`,
  `external`, `person_internal`, `person_external`, `deprecated`, and
  `cross_boundary`).
- `typography` — font family, title/body/code sizes, title weight.
- `layout` — node dimensions, gaps, boundary padding, outside column.
- `edges` — routing, rounding, sync arrow, async dash.
- `shapes` — shape variants from a fixed enum per visual class.
- `canvas` — background.

The schema is [`schema/d4-theme.schema.json`](../schema/d4-theme.schema.json).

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
