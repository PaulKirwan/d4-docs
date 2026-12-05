# Contributing to D4

Thanks for contributing to Decomposable Diagram-Driven Documentation (D4).

## Before you start

1. Read the [documentation index](docs/README.md).
2. Read the [D4 v1.0 specification](docs/specification.md).
3. Read the [compiler contract](docs/compiler.md) and
   [linter contract](docs/linter.md) if your change touches tooling.
4. Use the [workflow templates](templates/documents/README.md) for new specs,
   plans, tasks, evidence, decisions, and pull requests.

## Ground rules

- The `.arch.yaml` sidecar is the source of truth. Never hand-edit generated
  diagrams or tickets; edit the sidecar and regenerate.
- v1.0 supports Mermaid, Draw.io, PlantUML, Structurizr, Markdown pages, and architecture indexes.
- Keep code and contracts in sync. If behavior changes, update the spec and the
  affected contract, templates, plan/tasks, and decision log.
- Add or update cross-document links when moving or renaming documentation.
- Do not commit secrets, customer data, generated caches, or editor state.

## Verification

```bash
./scripts/check.sh
```

This runs syntax checks, local link checks, the test suite, committed-artifact
freshness, compiler determinism, the positive linter example, and optional
Structurizr CLI validation. Individual scripts are documented in
[`scripts/README.md`](scripts/README.md).

## Pull requests

Use [.github/PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md) and
include the D4 traceability IDs affected by the change. Generated `.mmd`,
`.drawio`, and `.puml` files must be committed together with the sidecar change
that produced them.
