# Aider Conventions

Read [AGENTS.md](AGENTS.md) first. It is the canonical agent guide; this file is
the Aider convenience entry point.

## D4 sources of truth

- [Documentation index](docs/README.md)
- [D4 v1.0 specification](docs/specification.md)
- [Compiler contract](docs/compiler.md)
- [Linter contract](docs/linter.md)
- [Tooling reference](docs/tooling.md)
- [Implementation plan](docs/internal/plan-v1.md)
- [Tasks](docs/internal/tasks-v1.md)

## Rules

- The `.arch.yaml` sidecar is the source of truth; never hand-edit generated
  `.mmd`, `.drawio`, or `.puml` artifacts.
- v1.0 supports Mermaid, Draw.io, PlantUML, Structurizr, Markdown pages, and architecture indexes.
- The spec is normative; templates are advisory. The root pre-v1.0 linter is not
  v1.0-conformant.
- Keep links and navigation current.
- No secrets or unrelated `.obsidian/` changes.
