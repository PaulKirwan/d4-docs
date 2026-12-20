# D4 — Decomposable Diagram-Driven Documentation

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Current release:** [v2.13.0](https://github.com/PaulKirwan/d4-docs/releases/tag/v2.13.0)

D4 is a tool-agnostic, documentation-as-code method for keeping architecture
models, diagrams, planning tickets, and source annotations synchronized. A YAML
`.arch.yaml` sidecar is the source of truth; Mermaid, Draw.io, PlantUML,
Structurizr, Markdown pages, architecture indexes, and tickets are deterministic
compiled views.

D4 is also an **architecture governance and traceability layer**: the sidecar is
the model, the compiler renders it, the linter enforces it, and the doctor
diagnoses adoption friction before the gate runs.

This repository is the canonical home of the D4 specification, the reference
compiler and linter, the JSON Schema, the workflow templates, the project
starter, the agent skill, and the reference example.

## Use D4 in a new project

```bash
python3 tools/d4_init.py --target /path/to/your-project
```

The command copies:

- `system.arch.yaml` starter, `d4.config.yaml`, and `docs/architecture/` scaffold;
- the D4 compiler, linter, and JSON Schema;
- the CI workflow;
- the D4 agent skill and default harness wrappers (use `--all-harnesses` for
  Windsurf, Cline, Roo, Continue, Junie, Amazon Q, and Kilo Code);
- the document templates.

Then:

1. Replace the `{{placeholders}}` in `system.arch.yaml`.
2. Compile diagrams with `tools/d4_compile.py`.
3. Add `@arch-id` / `@arch-rel` annotations to code and tests.
4. Run `d4_linter.py --config d4.config.yaml` before merging.
5. Create tickets from `d4_compile.py tickets` and write the IDs into
   `plan_refs`.

Read [Getting Started](docs/getting-started.md) for the full walkthrough.
For an existing project, use the [upgrade guide](docs/upgrading.md) and
`tools/d4_init.py --update <target>` to refresh vendored tooling and the default
harness wrappers.

## Documentation

- [Documentation index](docs/README.md)
- [Getting started](docs/getting-started.md)
- [Upgrading an existing project](docs/upgrading.md)
- [Quick reference](docs/quick-reference.md)
- [Diagram themes](docs/theming.md)
- [Named views](docs/views.md)
- [Runtime snapshots](docs/runtime.md)
- [Drift detection](docs/drift.md)
- [Portfolio rollup](docs/portfolio.md)
- [Governance policy](docs/policy.md)
- [Operational conformance](docs/conformance.md)
- [Governance overview](docs/governance.md)
- [Publishing docs with Zensical](docs/publishing.md)
- [Troubleshooting](docs/troubleshooting.md)
- [D4 v1.0 specification](docs/specification.md)
- [Compiler contract](docs/compiler.md)
- [Linter contract](docs/linter.md)
- [Tooling reference](docs/tooling.md)
- [Changelog](CHANGELOG.md)
- [Document templates](templates/documents/README.md)
- [Project starter](templates/project/README.md)
- [Minimal example](examples/minimal/README.md)
- [Payment reference example](examples/payment/system.arch.yaml)
- [Architecture landing page example](examples/payment/diagrams/README.md)

## Agent skill

The portable skill is [skills/d4/SKILL.md](skills/d4/SKILL.md). It tells an
agent when and how to use D4 in a project.

Harness entry points:

- [AGENTS.md](AGENTS.md) — OpenCode, Codex, Antigravity, Gemini, and other
  AGENTS.md-compatible harnesses
- [CLAUDE.md](CLAUDE.md) — Claude Code
- [GEMINI.md](GEMINI.md) — Gemini CLI / Antigravity
- [.github/copilot-instructions.md](.github/copilot-instructions.md) — GitHub Copilot
  ([path-specific instructions](.github/instructions/d4.instructions.md))
- [.cursor/rules/d4.mdc](.cursor/rules/d4.mdc) — Cursor
- [CONVENTIONS.md](CONVENTIONS.md) — Aider (plus [.aider.conf.yml](.aider.conf.yml))

Long-tail harness rules are reference copies under
[`integrations/agent-harnesses/`](integrations/agent-harnesses/README.md) and are
installed into target projects by `d4_init.py`:

- [Windsurf](integrations/agent-harnesses/windsurf/rules/d4.md)
- [Cline](integrations/agent-harnesses/clinerules/d4.md)
- [Roo Code](integrations/agent-harnesses/roo/rules/d4.md)
- [Continue](integrations/agent-harnesses/continue/rules/d4.md)
- [JetBrains Junie](integrations/agent-harnesses/junie/guidelines.md)
- [Antigravity modular rule](integrations/agent-harnesses/agents/rules/d4.md)
- [Amazon Q Developer](integrations/agent-harnesses/amazonq/rules/d4.md)
- [Kilo Code](integrations/agent-harnesses/kilocode/rules/d4.md)

Project-level skill installs:

- OpenCode: `.opencode/skills/d4/SKILL.md`
- Claude Code: `.claude/skills/d4/SKILL.md`
- Antigravity / AGENTS-compatible: `.agents/skills/d4/SKILL.md`

## Repository layout

| Path | Purpose |
| :--- | :--- |
| `docs/` | Specification, contracts, onboarding, quick reference |
| `docs/internal/` | Implementation history: plan, tasks, decisions, progress |
| `templates/documents/` | Spec, plan, tasks, evidence, decision, PR templates |
| `templates/project/` | New-project starter copied by `d4_init.py` |
| `skills/d4/` | Portable D4 agent skill and references |
| `integrations/agent-harnesses/` | Reference copies of long-tail harness rules |
| `schema/` | JSON Schema and schema changelog |
| `tools/` | Compiler, shared model logic, and project initializer |
| `d4_linter.py` | CI gate / traceability and drift linter |
| `examples/payment/` | Reference sidecar, fixtures, goldens, tickets |
| `tests/` | Schema, compiler, linter, and fixture tests |
| `scripts/` | Deterministic link, compile-all, determinism, and gate scripts |
| `.github/workflows/d4.yml` | CI gate |

## Repository development

```bash
python3 -m pip install "pyyaml>=6.0.1,<7" "jsonschema>=4.19,<5" "pytest>=8,<10"
./scripts/check.sh
```

The deterministic scripts are documented in
[`scripts/README.md`](scripts/README.md): link checking, compile-all,
determinism, the full gate, and Structurizr CLI validation.

## Project history

- [Implementation plan](docs/internal/plan-v1.md)
- [v1.0.0 release-hardening plan](docs/internal/plan-v1.0-hardening.md)
- [v1.1 plan](docs/internal/plan-v1.1.md)
- [v1.1 tasks](docs/internal/tasks-v1.1.md)
- [v1.2 plan](docs/internal/plan-v1.2.md)
- [v1.2 tasks](docs/internal/tasks-v1.2.md)
- [v1.3 plan](docs/internal/plan-v1.3.md)
- [v1.3 tasks](docs/internal/tasks-v1.3.md)
- [v1.3 pilot evidence](docs/internal/pilot-data-platform-v1.3.md)
- [v1.4 plan](docs/internal/plan-v1.4.md)
- [v1.4 tasks](docs/internal/tasks-v1.4.md)
- [v1.4.4 SVG/boundary evidence](docs/internal/pilot-data-platform-v1.4.4.md)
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
- [v2.0 pilot evidence](docs/internal/pilot-data-platform-v2.0.md)
- [v1.4 pilot evidence](docs/internal/pilot-data-platform-v1.4.md)
- [Review inputs (2026-12-13)](docs/internal/2026-12-13/README.md)
- [Tasks](docs/internal/tasks-v1.md)
- [Progress log](docs/internal/progress-v1.md)
- [Decision log](docs/internal/decisions.md)
- [Conformance audit](docs/internal/audit-v1.md)
- [Data-platform pilot evidence](docs/internal/pilot-data-platform.md)
- [Cross-sidecar design proposal](docs/internal/design-cross-sidecar.md)
- [Review inputs (2026-12-12)](docs/internal/2026-12-12/README.md)
- [Migration notes](docs/internal/migration.md)

## License

MIT — see [LICENSE](LICENSE). Contributions are welcome; see
[CONTRIBUTING.md](CONTRIBUTING.md).
