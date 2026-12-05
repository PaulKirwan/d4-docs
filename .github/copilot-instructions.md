# GitHub Copilot Instructions

This repository is the canonical home of Decomposable Diagram-Driven
Documentation (D4). Read the canonical agent guide first:
[AGENTS.md](../AGENTS.md).

## Required reading

- [D4 documentation index](../docs/d4/README.md)
- [D4 v1.0 specification](../docs/d4/d4-specification.md)
- [Compiler contract](../docs/d4/d4-compiler.md)
- [Linter contract](../docs/d4/d4-linter.md)
- [Tooling reference](../docs/d4/d4-tooling-reference.md)
- [Implementation plan](../docs/d4/plan-d4-v1.md)
- [Tasks](../docs/d4/tasks-d4-v1.md)
- [Templates](../docs/d4/_templates/README.md)

## Key invariants

- The `.arch.yaml` sidecar is the source of truth; never hand-edit generated
  `.mmd`, `.drawio`, or `.puml` artifacts.
- v1.0 supports Mermaid, Draw.io, and PlantUML. Structurizr is Planned — not
  implemented.
- The spec is normative; templates are advisory. The pre-v1.0 linter at the repo
  root is not v1.0-conformant.
- Keep the index and all cross-document links current.
- No secrets, customer data, or unrelated `.obsidian/` changes.

For D4 documentation edits, also follow
[.github/instructions/d4.instructions.md](instructions/d4.instructions.md).
