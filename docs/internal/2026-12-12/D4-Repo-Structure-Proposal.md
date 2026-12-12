# D4 Repository Structure Proposal

**Date:** 2026-12-12  
**Goal:** Reduce root clutter caused by many agent-harness folders while preserving good auto-discovery for the most important tools.

---

## 1. Recommended Cleaned-up Layout

```
d4-docs/
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── AGENTS.md                     # Keep – widely supported
├── CLAUDE.md                     # Keep – Claude Code
├── CONVENTIONS.md                # Keep – Aider
├── GEMINI.md                     # Optional – keep if you want
├── .aider.conf.yml
│
├── .claude/
│   └── skills/
│       └── d4/                   # Keep – Claude Code project skill
│
├── .cursor/
│   └── rules/
│       └── d4.mdc                # Keep – Cursor
│
├── .github/
│   ├── workflows/
│   ├── copilot-instructions.md
│   └── instructions/
│
├── skills/                       # Canonical portable skill (source of truth)
│   └── d4/
│       ├── SKILL.md
│       └── references/
│
├── docs/
├── schema/
├── tools/
├── scripts/
├── templates/
├── examples/
├── tests/
├── d4_linter.py
│
└── integrations/                 # ← New home for the long tail
    └── agent-harnesses/
        ├── README.md             # Explains purpose + how d4_init uses them
        ├── windsurf/
        │   └── rules/d4.md
        ├── clinerules/
        │   └── d4.md
        ├── roo/
        │   └── rules/d4.md
        ├── continue/
        │   └── rules/d4.md
        ├── junie/
        │   └── guidelines.md
        ├── amazonq/
        │   └── rules/d4.md
        ├── kilocode/
        │   └── rules/d4.md
        ├── opencode/
        │   └── skills/d4/
        └── agents/               # Antigravity / AGENTS-compatible
            ├── rules/d4.md
            └── skills/d4/
```

### What stays at root (and why)

| Path                        | Reason |
|----------------------------|--------|
| `AGENTS.md`                | Emerging cross-tool standard |
| `CLAUDE.md`                | Claude Code looks for it |
| `.claude/skills/d4/`       | Claude Code project skill location |
| `.cursor/rules/`           | Cursor project rules |
| `.github/`                 | Copilot + CI workflows |
| `skills/d4/`               | Canonical portable skill (source of truth) |
| `CONVENTIONS.md` + `.aider.conf.yml` | Aider |

### What moves under `integrations/agent-harnesses/`

Everything else (Windsurf, Cline, Roo, Continue, Junie, Amazon Q, Kilo Code, OpenCode skill copy, Antigravity, etc.).

These become **reference copies**. `d4_init.py` is responsible for copying them into the correct root locations of a *target project*.

---

## 2. How `d4_init.py` Should Behave

When a user runs:

```bash
python3 tools/d4_init.py --target /path/to/their-project
```

the initializer should:

1. Copy the core D4 tooling (`tools/`, `schema/`, `d4_linter.py`, templates, etc.).
2. Install the portable skill into the locations the major tools expect:
   - `.claude/skills/d4/`
   - `.agents/skills/d4/` (or `.opencode/skills/d4/`)
   - `.cursor/rules/d4.mdc`
3. Optionally install the long-tail harness files from `integrations/agent-harnesses/` if the user passes a flag (e.g. `--all-harnesses`) or if you decide to install a curated subset by default.

This keeps the **canonical repository** relatively clean while still giving consumer projects excellent out-of-the-box agent support.

---

## 3. How Should Users Consume D4?

### Recommended ways (in order of preference)

| Method | When to use | Pros | Cons |
|--------|-------------|------|------|
| **`d4_init.py` from a tagged release** | Most users | Clean, version-pinned, only copies what is needed | Requires cloning or downloading the release first |
| **Git submodule / subtree of a specific tag** | Teams that want to track upstream closely | Easy updates via git | Slightly more advanced |
| **Clone the whole repo + checkout a tag** | Contributors or people who want the full docs + examples | Full access | Heavier; root still contains harness folders |
| **Download Release archive (zip/tar)** | Users who dislike git | Simple | No easy updates; still get the full tree |

### Practical recommendation

**Primary path you should document:**

```bash
# 1. Get a specific version
git clone --branch v1.0.0 --depth 1 https://github.com/PaulKirwan/d4-docs.git
# or download the Source code zip from the GitHub Release

# 2. Initialise your project
python3 d4-docs/tools/d4_init.py --target /path/to/your-project
```

After that, the user’s project is self-contained. They do **not** need to keep a permanent reference to the d4-docs repository unless they want to pull updates later (`d4_init.py --update`).

### Should users “reference the repo” long-term?

- **No** for normal usage. Once `d4_init.py` has run, the project owns its own copy of the compiler, linter, schema, skill, and templates.
- **Yes** only if the team wants to:
  - Stay on the absolute latest `main`, or
  - Contribute back to D4, or
  - Use the full documentation + examples set as a living reference.

For the majority of users, a **versioned release + `d4_init.py`** is the cleanest model (similar to how many schema or scaffolding tools work).

---

## 4. Summary of Recommendations

1. **Clean the root** by moving the long-tail agent harnesses under `integrations/agent-harnesses/`.
2. Keep the high-value, widely-used entry points at root (`AGENTS.md`, `CLAUDE.md`, `.claude/skills`, `.cursor/rules`, `.github`).
3. Make `d4_init.py` the primary distribution mechanism.
4. Document that users should consume **tagged releases** (or the release archive) and run the initializer, rather than living on `main` or keeping a permanent clone.

This gives you a much tidier canonical repository while still delivering excellent agent support to downstream projects.
