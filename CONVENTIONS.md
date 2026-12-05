# Aider Conventions

Read [AGENTS.md](AGENTS.md) first. It is the canonical agent guide; this file is
the Aider convenience entry point.

## D4 sources of truth

- [Documentation index](docs/d4/README.md)
- [D4 v1.0 specification](docs/d4/d4-specification.md)
- [Compiler contract](docs/d4/d4-compiler.md)
- [Linter contract](docs/d4/d4-linter.md)
- [Tooling reference](docs/d4/d4-tooling-reference.md)
- [Implementation plan](docs/d4/plan-d4-v1.md)
- [Tasks](docs/d4/tasks-d4-v1.md)

## Rules

- The `.arch.yaml` sidecar is the source of truth; never hand-edit generated
  `.mmd`, `.drawio`, or `.puml` artifacts.
- v1.0 supports Mermaid, Draw.io, and PlantUML; Structurizr is Planned — not
  implemented.
- The spec is normative; templates are advisory. The root pre-v1.0 linter is not
  v1.0-conformant.
- Keep links and navigation current.
- No secrets or unrelated `.obsidian/` changes.
