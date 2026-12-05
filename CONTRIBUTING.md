# Contributing to D4

Thanks for contributing to Decomposable Diagram-Driven Documentation (D4).

## Before you start

1. Read the [documentation index](docs/d4/README.md).
2. Read the [D4 v1.0 specification](docs/d4/d4-specification.md).
3. Read the [compiler contract](docs/d4/d4-compiler.md) and
   [linter contract](docs/d4/d4-linter.md) if your change touches tooling.
4. Use the [workflow templates](docs/d4/_templates/README.md) for new specs,
   plans, tasks, evidence, decisions, and pull requests.

## Ground rules

- The `.arch.yaml` sidecar is the source of truth. Never hand-edit generated
  diagrams or tickets; edit the sidecar and regenerate.
- v1.0 supports Mermaid, Draw.io, and PlantUML. Structurizr is Planned — not
  implemented.
- Keep code and contracts in sync. If behavior changes, update the spec and the
  affected contract, templates, plan/tasks, and decision log.
- Add or update cross-document links when moving or renaming documentation.
- Do not commit secrets, customer data, generated caches, or editor state.

## Verification

```bash
python3 -m pytest tests/ -q
python3 -m py_compile d4_linter.py tools/d4_compile.py tools/d4_model.py
```

Run the documented link checker from [AGENTS.md](AGENTS.md) if you changed
Markdown navigation.

## Pull requests

Use [.github/PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md) and
include the D4 traceability IDs affected by the change. Generated `.mmd`,
`.drawio`, and `.puml` files must be committed together with the sidecar change
that produced them.
