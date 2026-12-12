# Agent Harness Reference Copies

This directory holds the long-tail agent-harness rules and skill wrappers that
`tools/d4_init.py` installs into target projects. Keeping them here removes
clutter from the repository root while preserving the reference copies.

The canonical skill remains [`skills/d4/SKILL.md`](../../skills/d4/SKILL.md).
The instruction hierarchy and the D4 invariants are defined in
[`AGENTS.md`](../../AGENTS.md).

## Layout

| Source | Installed destination | Default |
| :--- | :--- | :--- |
| `agents/rules/d4.md` | `.agents/rules/d4.md` | yes |
| `agents/skills/d4/` | `.agents/skills/d4/` | yes |
| `windsurf/rules/d4.md` | `.windsurf/rules/d4.md` | only with `--all-harnesses` |
| `clinerules/d4.md` | `.clinerules/d4.md` | only with `--all-harnesses` |
| `roo/rules/d4.md` | `.roo/rules/d4.md` | only with `--all-harnesses` |
| `continue/rules/d4.md` | `.continue/rules/d4.md` | only with `--all-harnesses` |
| `junie/guidelines.md` | `.junie/guidelines.md` | only with `--all-harnesses` |
| `amazonq/rules/d4.md` | `.amazonq/rules/d4.md` | only with `--all-harnesses` |
| `kilocode/rules/d4.md` | `.kilocode/rules/d4.md` | only with `--all-harnesses` |

The mappings are authoritative in
[`templates/d4-manifest.yaml`](../../templates/d4-manifest.yaml). The
initializer installs the default rows during scaffold and refreshes them with
`--update`; `--all-harnesses` adds the optional rows. `--no-skill` skips the
skill directories.

The main entry points stay at the repository and project root:

- `AGENTS.md` for AGENTS.md-compatible harnesses
- `CLAUDE.md` for Claude Code and `.claude/skills/d4/`
- `GEMINI.md` for Gemini CLI / Antigravity
- `CONVENTIONS.md` and `.aider.conf.yml` for Aider
- `.cursor/rules/d4.mdc` for Cursor
- `.github/copilot-instructions.md` and `.github/instructions/` for Copilot
- `.opencode/skills/d4/` for OpenCode, kept at root because it is the primary
  development harness for this repository

## Editing rules

- Do not invent a new harness wrapper without adding its mapping, a test, and a
  row in this table.
- Keep the files location-independent: refer to project-root paths such as
  `AGENTS.md` and `docs/specification.md` in code spans or plain text. Do not
  use relative Markdown links that only resolve at one install depth.
- The wrappers are pointers, not a second copy of the D4 workflow.
