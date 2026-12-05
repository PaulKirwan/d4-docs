# D4 Documentation Area Instructions

This directory is the canonical D4 documentation set. Read the root
[AGENTS.md](../../AGENTS.md) first.

## Local reading order

1. [Documentation index](README.md)
2. [D4 v1.0 specification](d4-specification.md)
3. [Compiler contract](d4-compiler.md) or [linter contract](d4-linter.md)
4. [Tooling reference](d4-tooling-reference.md)
5. [Implementation plan](plan-d4-v1.md) and [tasks](tasks-d4-v1.md)
6. [Decision log](decision-log.md) and [migration notes](migration-notes.md)
7. [Template index](_templates/README.md) when authoring a new document

## Rules

- The spec is normative; templates are advisory. The detailed contracts are
  normative for their tools.
- The `.arch.yaml` sidecar is the source of truth; never hand-edit generated
  diagrams or tickets.
- v1.0 supports Mermaid, Draw.io, and PlantUML; Structurizr is Planned — not
  implemented.
- The linter at the repository root implements the v1.0 contract
  ([d4-linter.md](d4-linter.md)); `tools/d4_compile.py` implements the
  compiler contract. When implementation and contracts disagree, fix one or the
  other — never let them drift.
- Keep the index and cross-document links current when adding, moving, or
  renaming a document.
