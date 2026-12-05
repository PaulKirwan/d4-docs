# GitHub Copilot Instructions

This repository is the canonical home of Decomposable Diagram-Driven
Documentation (D4). Read the canonical agent guide first:
[AGENTS.md](../AGENTS.md).

## Required reading

- [D4 documentation index](../docs/README.md)
- [D4 v1.0 specification](../docs/specification.md)
- [Compiler contract](../docs/compiler.md)
- [Linter contract](../docs/linter.md)
- [Tooling reference](../docs/tooling.md)
- [Implementation plan](../docs/internal/plan-v1.md)
- [Tasks](../docs/internal/tasks-v1.md)
- [Templates](../templates/documents/README.md)

## Key invariants

- The `.arch.yaml` sidecar is the source of truth; never hand-edit generated
  `.mmd`, `.drawio`, or `.puml` artifacts.
- v1.0 supports Mermaid, Draw.io, PlantUML, Structurizr, Markdown pages, and architecture indexes.
- The spec is normative; templates are advisory. The pre-v1.0 linter at the repo
  root is not v1.0-conformant.
- Keep the index and all cross-document links current.
- No secrets, customer data, or unrelated `.obsidian/` changes.

For D4 documentation edits, also follow
[.github/instructions/d4.instructions.md](instructions/d4.instructions.md).
