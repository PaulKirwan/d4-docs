# D4 — Decomposable Diagram-Driven Documentation

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

D4 is a tool-agnostic, documentation-as-code method for keeping architecture
models, diagrams, planning tickets, and source annotations synchronized. A YAML
`.arch.yaml` sidecar is the source of truth; Mermaid, Draw.io, PlantUML, and
tickets are deterministic compiled views.

This repository is the canonical home of the D4 specification, the reference
compiler and linter, the JSON Schema, the workflow templates, and the reference
example.

## Documentation

- [Documentation index](docs/d4/README.md)
- [D4 v1.0 specification](docs/d4/d4-specification.md)
- [Compiler contract](docs/d4/d4-compiler.md)
- [Linter contract](docs/d4/d4-linter.md)
- [Tooling reference](docs/d4/d4-tooling-reference.md)
- [Workflow templates](docs/d4/_templates/README.md)
- [Implementation plan](docs/d4/plan-d4-v1.md)
- [Tasks](docs/d4/tasks-d4-v1.md)
- [Decision log](docs/d4/decision-log.md)
- [Migration notes](docs/d4/migration-notes.md)

## Quick start

```bash
# Install test/runtime dependencies
python3 -m pip install "pyyaml>=6.0.1,<7" "jsonschema>=4.19,<5" "pytest>=8,<10"

# Validate the reference model
python3 -m json.tool schema/d4-arch.schema.json >/dev/null
python3 -m pytest tests/ -q

# Compile a view
python3 tools/d4_compile.py render \
  --arch examples/payment/system.arch.yaml \
  --target mermaid --level 2 \
  --out /tmp/l2.mmd

# Run the linter
python3 d4_linter.py \
  --arch examples/payment/system.arch.yaml \
  --src examples/payment/src \
  --tests examples/payment/tests \
  --iac examples/payment/iac
```

## Agent instructions

- [AGENTS.md](AGENTS.md) — canonical guide for AGENTS.md-compatible harnesses
  (OpenCode, Codex, Antigravity, Gemini, Amp, and others)
- [CLAUDE.md](CLAUDE.md) — Claude Code
- [GEMINI.md](GEMINI.md) — Gemini CLI / Antigravity
- [.github/copilot-instructions.md](.github/copilot-instructions.md) — GitHub Copilot
  ([path-specific instructions](.github/instructions/d4.instructions.md))
- [.cursor/rules/d4.mdc](.cursor/rules/d4.mdc) — Cursor
- [.windsurf/rules/d4.md](.windsurf/rules/d4.md) — Windsurf
- [.clinerules/d4.md](.clinerules/d4.md) — Cline
- [.roo/rules/d4.md](.roo/rules/d4.md) — Roo Code
- [.continue/rules/d4.md](.continue/rules/d4.md) — Continue
- [.junie/guidelines.md](.junie/guidelines.md) — JetBrains Junie
- [.agents/rules/d4.md](.agents/rules/d4.md) — Antigravity modular rule
- [CONVENTIONS.md](CONVENTIONS.md) — Aider (plus [.aider.conf.yml](.aider.conf.yml))
- [.amazonq/rules/d4.md](.amazonq/rules/d4.md) — Amazon Q Developer
- [.kilocode/rules/d4.md](.kilocode/rules/d4.md) — Kilo Code

## Repository layout

| Path | Purpose |
| :--- | :--- |
| `docs/d4/` | Specification, contracts, plan, decisions, templates |
| `schema/` | JSON Schema and schema changelog |
| `tools/` | Deterministic compiler and shared model logic |
| `d4_linter.py` | CI gate / traceability and drift linter |
| `examples/payment/` | Reference sidecar, fixtures, goldens, tickets |
| `tests/` | Schema, compiler, linter, and fixture tests |
| `.github/workflows/d4.yml` | CI gate |

## License

MIT — see [LICENSE](LICENSE). Contributions are welcome; see
[CONTRIBUTING.md](CONTRIBUTING.md).
