# D4 Agent Instructions

This repository is the canonical home of **Decomposable Diagram-Driven
Documentation (D4)**. The specification, contracts, v1.0 schema, compiler,
and linter are implemented and covered by `tests/` and
`.github/workflows/d4.yml`. Read this file before editing anything.

## 1. Start here

0. [Repository README](README.md)
1. [D4 documentation index](docs/README.md)
2. [D4 v1.0 specification](docs/specification.md)
3. The contract relevant to the task:
   - [Compiler contract](docs/compiler.md)
   - [Linter contract](docs/linter.md)
   - [Tooling reference](docs/tooling.md)
   - [EWP guide](docs/ewp.md)
   - [Contract references](docs/contracts.md)
   - [Evidence records](docs/evidence.md)
   - [Annotation scan](docs/scan.md)
   - [Unified assurance](docs/assure.md)
   - [Contract compatibility](docs/contract-compatibility.md)
   - [Agent profiles](docs/agents.md)
   - [Execution requests](docs/execution.md)
   - [Runtime snapshots](docs/runtime.md)
   - [Drift detection](docs/drift.md)
   - [Portfolio rollup](docs/portfolio.md)
   - [Governance policy](docs/policy.md)
   - [Operational conformance](docs/conformance.md)
   - [Governance overview](docs/governance.md)
4. Delivery context:
   - [Implementation plan](docs/internal/plan-v1.md)
   - [v1.0.0 release-hardening plan](docs/internal/plan-v1.0-hardening.md)
   - [v1.1 plan](docs/internal/plan-v1.1.md)
   - [v1.1 tasks](docs/internal/tasks-v1.1.md)
   - [v1.2 plan](docs/internal/plan-v1.2.md)
   - [v1.2 tasks](docs/internal/tasks-v1.2.md)
   - [v1.3 plan](docs/internal/plan-v1.3.md)
   - [v1.3 tasks](docs/internal/tasks-v1.3.md)
   - [v1.4 plan](docs/internal/plan-v1.4.md)
   - [v1.4 tasks](docs/internal/tasks-v1.4.md)
   - [v1.4 pilot evidence](docs/internal/pilot-data-platform-v1.4.md)
   - [v1.5 plan](docs/internal/plan-v1.5.md)
   - [v1.5 tasks](docs/internal/tasks-v1.5.md)
   - [v1.5 pilot evidence](docs/internal/pilot-data-platform-v1.5.md)
   - [v1.5.1 edge-aware label evidence](docs/internal/pilot-data-platform-v1.5.1.md)
   - [v1.6 plan](docs/internal/plan-v1.6.md)
   - [v1.6 tasks](docs/internal/tasks-v1.6.md)
   - [v1.6 pilot evidence](docs/internal/pilot-data-platform-v1.6.md)
   - [v1.7 plan](docs/internal/plan-v1.7.md)
   - [v1.7 tasks](docs/internal/tasks-v1.7.md)
   - [v1.7 pilot evidence](docs/internal/pilot-data-platform-v1.7.md)
   - [v2.0 plan](docs/internal/plan-v2.0.md)
   - [v2.0 tasks](docs/internal/tasks-v2.0.md)
   - [v2.1 plan](docs/internal/plan-v2.1.md)
   - [v2.1 tasks](docs/internal/tasks-v2.1.md)
   - [v2.2 plan](docs/internal/plan-v2.2.md)
   - [v2.2 tasks](docs/internal/tasks-v2.2.md)
   - [v2.3 plan](docs/internal/plan-v2.3.md)
   - [v2.3 tasks](docs/internal/tasks-v2.3.md)
   - [v2.4 plan](docs/internal/plan-v2.4.md)
   - [v2.4 tasks](docs/internal/tasks-v2.4.md)
   - [v2.5 plan](docs/internal/plan-v2.5.md)
   - [v2.5 tasks](docs/internal/tasks-v2.5.md)
   - [v2.6 plan](docs/internal/plan-v2.6.md)
   - [v2.6 tasks](docs/internal/tasks-v2.6.md)
   - [v2.7 plan](docs/internal/plan-v2.7.md)
   - [v2.7 tasks](docs/internal/tasks-v2.7.md)
   - [v2.10 plan](docs/internal/plan-v2.10.md)
   - [v2.10 tasks](docs/internal/tasks-v2.10.md)
   - [v2.11 plan](docs/internal/plan-v2.11.md)
   - [v2.11 tasks](docs/internal/tasks-v2.11.md)
   - [v2.12 plan](docs/internal/plan-v2.12.md)
   - [v2.12 tasks](docs/internal/tasks-v2.12.md)
   - [v2.13 plan](docs/internal/plan-v2.13.md)
   - [v2.13 tasks](docs/internal/tasks-v2.13.md)
   - [v2.14 plan](docs/internal/plan-v2.14.md)
   - [v2.14 tasks](docs/internal/tasks-v2.14.md)
   - [v2.15 plan](docs/internal/plan-v2.15.md)
   - [v2.15 tasks](docs/internal/tasks-v2.15.md)
   - [v2.7–v2.9 pilot evidence](docs/internal/pilot-data-platform-v2.7.md)
   - [v2.3 pilot evidence](docs/internal/pilot-data-platform-v2.3.md)
   - [v2.0 pilot evidence](docs/internal/pilot-data-platform-v2.0.md)
   - [v2.1/v2.1.1 pilot evidence](docs/internal/pilot-data-platform-v2.1.md)
   - [v2.2 pilot evidence](docs/internal/pilot-data-platform-v2.2.md)
   - [Review inputs (2026-12-13)](docs/internal/2026-12-13/README.md)
   - [Tasks](docs/internal/tasks-v1.md)
   - [Conformance audit](docs/internal/audit-v1.md)
   - [Pilot evidence](docs/internal/pilot-data-platform.md)
   - [Decision log](docs/internal/decisions.md)
   - [Migration notes](docs/internal/migration.md)
5. For existing projects, use the [upgrade guide](docs/upgrading.md) and
   `tools/d4_init.py --update <target>`; never copy repo-internal files.
6. When creating a spec, plan, tasks, evidence, decision, progress log, or PR,
   start from the [template index](templates/documents/README.md).
7. For applying D4 to a new project, load the [portable D4 skill](skills/d4/SKILL.md)
   and the [project starter](templates/project/README.md).

## 2. Non-negotiable invariants

- The `.arch.yaml` **sidecar is the source of truth**. Diagrams and tickets are
  compiled views. Never hand-edit generated `.mmd`, `.drawio`, or `.puml`
  artifacts; edit the sidecar and regenerate.
- v1.0 supports **Mermaid, Draw.io, PlantUML, Structurizr, Markdown pages, and architecture indexes**.
- Follow the spec’s ID taxonomy, lifecycle statuses, type enums, annotation
  formats, zoom-level algorithms, visual contract, and enforcement matrix. Do not
  invent IDs, fields, statuses, or targets.
- The **specification is normative**. The compiler/linter contracts are normative
  for their tools. Templates are advisory; if a template conflicts with the spec,
  the spec wins.
- The root `d4_linter.py` implements the v1.0 contract in
  [linter.md](docs/linter.md) (rewritten 2026-12-05, plan Phase 3).
  The pre-v1.0 ancestor is not part of this repository.
- The JSON Schema (`schema/d4-arch.schema.json`), the v1.0 compiler
  (`tools/d4_compile.py` + `tools/d4_model.py`), and the v1.0 linter are
  implemented and covered by `tests/` and `.github/workflows/d4.yml`.
  Keep code and contracts in sync when changing either.
- Keep navigation current. When adding, removing, renaming, or moving a document,
  update the [index](docs/README.md) and
  every relevant cross-document link.
- If a change affects the model or tool behavior, update the spec **and** the
  affected compiler/linter contract, templates, plan/tasks, and decision log.
- Never put secrets, credentials, or customer data in a sidecar or documentation.
- Do not modify `.obsidian/` or other unrelated live editor state unless the user
  explicitly asks.

## 3. Documentation work

- Use the templates rather than inventing a new document shape.
- Add relative Markdown links to the index and related documents.
- Keep the spec’s section references and the contracts’ section references in
  sync when sections move.
- Verify local links before finishing:

```bash
python3 scripts/check-doc-links.py
```

- Run the deterministic gate after tool or documentation changes:

```bash
./scripts/check.sh
```

Individual scripts are documented in [scripts/README.md](scripts/README.md).

## 4. Implementation work

- Follow [plan-v1.md](docs/internal/plan-v1.md)
  and [tasks-v1.md](docs/internal/tasks-v1.md).
- Compiler work follows [compiler.md](docs/compiler.md):
  deterministic ordering, provenance headers, exact palette/anatomy, and ticket
  rules.
- Linter work follows [linter.md](docs/linter.md):
  schema validation, global ID registry, status/annotation enforcement,
  zoom-aware diagram checks, content-hash drift, and boundary audit.
- Do not add structure that belongs to v1.1 without a decision: cross-sidecar
  relationships, system-namespaced `REL-*`, and `d4.config.yaml`.
- When implementation and docs disagree, stop and fix the contract or the code;
  do not silently choose one.

## 5. Repository map

| Path | Purpose |
| :--- | :--- |
| `docs/` | Spec, contracts, getting started, quick reference |
| `docs/internal/` | Plan, tasks, progress, decisions, migration history |
| `templates/documents/` | Spec, plan, tasks, evidence, decision, PR templates |
| `templates/project/` | New-project starter copied by `d4_init.py` |
| `skills/d4/` | Portable D4 agent skill and references |
| `d4_linter.py` | v1.0 CI-gate linter (implements `linter.md`) |
| `tools/d4_compile.py`, `tools/d4_model.py` | v1.0 deterministic compiler and shared model logic (implements `compiler.md`) |
| `tools/d4_init.py` | New-project scaffolder |
| `schema/` | JSON Schema (`d4-arch.schema.json`) and schema changelog |
| `examples/payment/` | Reference sidecar, annotated fixtures, sixteen goldens, ticket golden |
| `tests/` | pytest suite: schema, compiler, linter, goldens, negative fixtures |
| `scripts/` | Deterministic link, compile-all, determinism, Structurizr, and full-gate scripts |
| `AGENTS.md` | Canonical instructions for AGENTS.md-compatible harnesses |
| `CLAUDE.md` | Claude Code entry point |
| `GEMINI.md` | Gemini CLI / Antigravity entry point |
| `.github/copilot-instructions.md` | GitHub Copilot repo-wide instructions |
| `.cursor/rules/` | Cursor project rule |
| `integrations/agent-harnesses/` | Reference copies of long-tail harness rules installed by `d4_init.py` |
| `CONVENTIONS.md` | Aider conventions |

## 6. Definition of done

- The change matches the spec and does not contradict a contract or template.
- All affected links resolve.
- The index and related-document navigation are updated.
- No generated artifact was hand-edited; no secret or unrelated editor state was
  committed.
- If implementation code was added, its tests and the relevant plan/tasks status
  were updated.
