# Claude Code Instructions

@AGENTS.md

Canonical agent guide: [AGENTS.md](AGENTS.md). Before editing, read the
[D4 index](docs/README.md), the
[specification](docs/specification.md),
and the relevant [compiler](docs/compiler.md)
or [linter](docs/linter.md) contract.

## Key invariants

- The `.arch.yaml` sidecar is the source of truth; never hand-edit generated
  `.mmd`, `.drawio`, or `.puml` artifacts.
- v1.0 supports Mermaid, Draw.io, PlantUML, Structurizr, Markdown pages, and architecture indexes.
- The spec is normative; templates are advisory. The pre-v1.0 linter at the repo
  root is not normative.
- Keep the documentation index and cross-document links current.
- Do not commit secrets or unrelated `.obsidian/` state.

If a task changes the model or a tool contract, update the spec, the affected
contract, the templates, and the [plan](docs/internal/plan-v1.md)
or [tasks](docs/internal/tasks-v1.md) as
appropriate.
