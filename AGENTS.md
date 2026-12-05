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
4. Delivery context:
   - [Implementation plan](docs/internal/plan-v1.md)
   - [Tasks](docs/internal/tasks-v1.md)
   - [Decision log](docs/internal/decisions.md)
   - [Migration notes](docs/internal/migration.md)
5. When creating a spec, plan, tasks, evidence, decision, progress log, or PR,
   start from the [template index](templates/documents/README.md).
6. For applying D4 to a new project, load the [portable D4 skill](skills/d4/SKILL.md)
   and the [project starter](templates/project/README.md).

## 2. Non-negotiable invariants

- The `.arch.yaml` **sidecar is the source of truth**. Diagrams and tickets are
  compiled views. Never hand-edit generated `.mmd`, `.drawio`, or `.puml`
  artifacts; edit the sidecar and regenerate.
- v1.0 supports **Mermaid, Draw.io, and PlantUML**. Structurizr is **Planned —
  not implemented**; never describe it as supported or add a Structurizr adapter
  without an explicit decision.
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
- Verify local links before finishing. A suitable check is:

```bash
python3 - <<'PY'
import pathlib, re
root = pathlib.Path(".")
files = list(root.glob("*.md")) + list((root / "docs").rglob("*.md"))
bad = []
for f in files:
    for target in re.findall(r"\[[^]]*\]\(([^)]+)\)", f.read_text(encoding="utf-8")):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        if not (f.parent / target.split("#")[0]).resolve().exists():
            bad.append((f, target))
for f, target in bad:
    print(f"BROKEN {f}: {target}")
raise SystemExit(bool(bad))
PY
```

- Keep the linter syntactically valid when touching it, and run the test suite
  after tool changes:

```bash
python3 -m py_compile d4_linter.py tools/d4_compile.py tools/d4_model.py tools/d4_init.py
python3 -m pytest tests/ -q
```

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
  relationships, system-namespaced `REL-*`, `d4.config.yaml`, Structurizr.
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
| `examples/payment/` | Reference sidecar, annotated fixtures, nine goldens, ticket golden |
| `tests/` | pytest suite: schema, compiler, linter, goldens, negative fixtures |
| `AGENTS.md` | Canonical instructions for AGENTS.md-compatible harnesses |
| `CLAUDE.md` | Claude Code entry point |
| `GEMINI.md` | Gemini CLI / Antigravity entry point |
| `.github/copilot-instructions.md` | GitHub Copilot repo-wide instructions |
| `.cursor/rules/`, `.windsurf/rules/`, `.clinerules/`, `.roo/rules/`, `.continue/rules/` | Harness-specific rules |
| `.agents/rules/` | Antigravity modular rules |
| `CONVENTIONS.md` | Aider conventions |

## 6. Definition of done

- The change matches the spec and does not contradict a contract or template.
- All affected links resolve.
- The index and related-document navigation are updated.
- No generated artifact was hand-edited; no secret or unrelated editor state was
  committed.
- If implementation code was added, its tests and the relevant plan/tasks status
  were updated.
