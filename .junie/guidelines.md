# D4 Guidelines for JetBrains Junie

Read the canonical guide [AGENTS.md](../AGENTS.md) first.

## Sources of truth

- [D4 index](../docs/d4/README.md)
- [Specification](../docs/d4/d4-specification.md)
- [Compiler contract](../docs/d4/d4-compiler.md)
- [Linter contract](../docs/d4/d4-linter.md)
- [Tooling reference](../docs/d4/d4-tooling-reference.md)
- [Plan](../docs/d4/plan-d4-v1.md)
- [Tasks](../docs/d4/tasks-d4-v1.md)
- [Templates](../docs/d4/_templates/README.md)

## Invariants

- The `.arch.yaml` sidecar is the source of truth; never hand-edit generated
  diagrams or tickets.
- v1.0 supports Mermaid, Draw.io, and PlantUML; Structurizr is Planned — not
  implemented.
- The spec is normative; templates are advisory. The pre-v1.0 linter is not
  normative.
- Keep links current and do not commit secrets or unrelated `.obsidian/` state.
