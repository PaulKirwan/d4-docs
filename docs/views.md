# Named Views and Filtering (v1.3)

A single L2 view with every container and relationship is often not readable.
`d4.views.yaml` defines named, filtered views without duplicating the sidecar.

## Example

```yaml
view_version: "1.0"

views:
  - id: VIEW-L2-DATAFLOW
    name: L2 primary data flow
    sidecar: system.arch.yaml
    level: 2
    format: drawio
    output: "{docs}/architecture/L2-dataflow.drawio"
    include:
      protocols: [Kafka, JDBC]
      classifications: [public, internal]
      statuses: [active]
    exclude:
      ids: [REL-API-TELEMETRY-01]
    budget:
      warn_nodes: 20
      hard_nodes: 30
      warn_edges: 60
      hard_edges: 100
```

## Rules

- `id` is `VIEW-<SLUG>` and must be unique.
- `sidecar` resolves relative to the views file.
- `level` is 1, 2, or 3; `focus` is required for L3 and forbidden for L1/L2.
- `format` is one of the supported render targets.
- `output` follows the same `{docs}`/sidecar-relative rules as render targets.
- `include` starts from all relationships; a relationship must match every
  non-empty filter category.
- `exclude` removes matching relationships after `include`.
- `classifications` matches exact values or the category before a colon
  (`internal` matches `internal: derived data`).
- `budget` overrides the readability defaults for this view.

## Rendering

```bash
# One view
python3 tools/d4_compile.py render \
  --arch system.arch.yaml \
  --target drawio --level 2 \
  --view VIEW-L2-DATAFLOW \
  --views d4.views.yaml \
  --out docs/architecture/L2-dataflow.drawio

# Every sidecar target and every view
python3 scripts/compile-all.py \
  --arch system.arch.yaml \
  --views d4.views.yaml
```

The compiler filters the model before rendering. Nodes with no included
relationships are omitted; L3 keeps the focus container and all of its
components.

## Validation

The linter validates each view as a render target over the filtered model:

```bash
python3 d4_linter.py \
  --arch system.arch.yaml \
  --views d4.views.yaml
```

A view that references an unloaded sidecar is `D4-L060`. Density budgets are
enforced by `D4-L057`.

## When to split

A view should be split when `D4-L057` reports a hard density budget, or when the
rendered diagram is unreadable even within budget. Typical splits:

- primary data flow vs telemetry/control flow;
- internal vs external integrations;
- per protocol or per domain;
- one L3 view per focus container.

The sidecar remains the single model; views are presentation filters.
