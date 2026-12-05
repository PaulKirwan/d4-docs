# Claude Code Instructions

@AGENTS.md

Canonical agent guide: [AGENTS.md](AGENTS.md). Before editing, read the
[D4 index](docs/d4/README.md), the
[specification](docs/d4/d4-specification.md),
and the relevant [compiler](docs/d4/d4-compiler.md)
or [linter](docs/d4/d4-linter.md) contract.

## Key invariants

- The `.arch.yaml` sidecar is the source of truth; never hand-edit generated
  `.mmd`, `.drawio`, or `.puml` artifacts.
- v1.0 supports Mermaid, Draw.io, and PlantUML. Structurizr is Planned — not
  implemented.
- The spec is normative; templates are advisory. The pre-v1.0 linter at the repo
  root is not normative.
- Keep the documentation index and cross-document links current.
- Do not commit secrets or unrelated `.obsidian/` state.

If a task changes the model or a tool contract, update the spec, the affected
contract, the templates, and the [plan](docs/d4/plan-d4-v1.md)
or [tasks](docs/d4/tasks-d4-v1.md) as
appropriate.
