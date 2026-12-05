# D4 Documentation Area Instructions

This directory is the canonical D4 documentation set. Read the root
[AGENTS.md](../AGENTS.md) first.

## Local reading order

1. [Documentation index](README.md)
2. [Getting started](getting-started.md) and [quick reference](quick-reference.md)
3. [D4 v1.0 specification](specification.md)
4. [Compiler contract](compiler.md) or [linter contract](linter.md)
5. [Tooling reference](tooling.md)
6. [Implementation plan](internal/plan-v1.md) and [tasks](internal/tasks-v1.md)
7. [Decision log](internal/decisions.md) and [migration notes](internal/migration.md)
8. [Template index](../templates/documents/README.md) when authoring a new document

## Rules

- The spec is normative; templates are advisory. The detailed contracts are
  normative for their tools.
- The `.arch.yaml` sidecar is the source of truth; never hand-edit generated
  diagrams or tickets.
- v1.0 supports Mermaid, Draw.io, PlantUML, Structurizr, Markdown pages, and architecture indexes.
- The linter at the repository root implements the v1.0 contract
  ([linter.md](linter.md)); `tools/d4_compile.py` implements the
  compiler contract. When implementation and contracts disagree, fix one or the
  other — never let them drift.
- Keep the index and cross-document links current when adding, moving, or
  renaming a document.
