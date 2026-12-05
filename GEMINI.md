# Gemini CLI / Antigravity Instructions

Canonical agent guide: [AGENTS.md](AGENTS.md). Read it first, then the
[D4 index](docs/README.md) and the
[specification](docs/specification.md).
Use the [compiler](docs/compiler.md)
or [linter](docs/linter.md)
contract when the task touches those tools.

## Key invariants

- The `.arch.yaml` sidecar is the source of truth. Diagrams and tickets are
  generated views; never hand-edit them.
- v1.0 supports Mermaid, Draw.io, PlantUML, Structurizr, Markdown pages, and architecture indexes.
- The spec is normative; templates are advisory. The pre-v1.0 linter at the repo
  root is a starting point, not the v1.0 contract.
- Keep the documentation index and all cross-document links current.
- Do not put secrets in sidecars or docs, and do not commit unrelated editor
  state.

For document creation, start from the
[template index](templates/documents/README.md).
For implementation work, follow the
[plan](docs/internal/plan-v1.md) and
[tasks](docs/internal/tasks-v1.md).
