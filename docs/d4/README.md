# D4 v1.0 — Specification, Templates, and Implementation Contracts

**Status:** Definitive — v1.0.0
**Date:** 2026-12-05
**Owner:** Architecture

This directory contains the final D4 specification, the reusable workflow
templates, and the implementation/planning records that were previously missing
from the trimmed set. The former root-level project documents and historical
review plans remain removed; this directory is the canonical source.

**Agent entry points:** [AGENTS.md](../../AGENTS.md) (OpenCode, Codex,
Antigravity, Gemini, and other AGENTS.md-compatible harnesses) ·
[D4 area instructions](AGENTS.md) ·
[CLAUDE.md](../../CLAUDE.md) · [GEMINI.md](../../GEMINI.md) ·
[GitHub Copilot](../../.github/copilot-instructions.md) ·
[Cursor](../../.cursor/rules/d4.mdc) ·
[Windsurf](../../.windsurf/rules/d4.md) ·
[Cline](../../.clinerules/d4.md) ·
[Roo Code](../../.roo/rules/d4.md) ·
[Continue](../../.continue/rules/d4.md) ·
[Junie](../../.junie/guidelines.md) ·
[Aider](../../CONVENTIONS.md).

## 1. Canonical document

| Document | Purpose |
| :--- | :--- |
| [**D4 v1.0 specification**](d4-specification.md) | The complete v1.0 specification: model, IDs, status, zoom semantics, visual contract, traceability, compiler/linter tool contracts, and tooling catalog |

The specification is normative. The detailed implementation contracts below are
normative for their tools; templates are advisory starting points. If a template
conflicts with the spec, the spec wins.

## 2. Implementation and planning documents

| Document | Purpose | Status |
| :--- | :--- | :--- |
| [**Compiler contract**](d4-compiler.md) | Detailed compiler CLI, adapter, provenance, and ticket contract | Normative for the compiler — implemented in `tools/d4_compile.py` |
| [**Linter contract**](d4-linter.md) | Detailed linter CLI, checks, diagnostics, drift, and boundary audit | Normative for the linter — implemented at the repository root |
| [**Tooling reference**](d4-tooling-reference.md) | Canonical skill catalog with pins, licenses, and audit dates | Advisory |
| [**Implementation plan**](plan-d4-v1.md) | Implementation plan for schema, compiler, linter, fixtures, and CI | Execution — Phases 0–4 done; Phase 5 open |
| [**Tasks**](tasks-d4-v1.md) | Verifiable task breakdown for the plan | Execution |
| [**Decision log**](decision-log.md) | Append-only decisions DEC-D4-001…015 | Normative history |
| [**Migration notes**](migration-notes.md) | Root-document mapping and behavior changes | Informational |
| [**Progress log**](progress-d4-v1.md) | Session-by-session execution status | Append-only |

## 3. Workflow templates

All templates live in [`_templates/`](_templates/README.md); see the
[**template index**](_templates/README.md) for the full list. Copy a template,
replace `{{placeholders}}`, and keep the structure.

| Template | File | Use When |
| :--- | :--- | :--- |
| Sidecar Starter | [`sidecar-starter-template.yaml`](_templates/sidecar-starter-template.yaml) | Standing up a new system's `system.arch.yaml` |
| Spec | [`spec-template.md`](_templates/spec-template.md) | Specifying any change or capability |
| Diagram-Driven Spec | [`diagram-driven-spec-template.md`](_templates/diagram-driven-spec-template.md) | The change alters the `.arch.yaml` sidecar |
| Plan | [`plan-template.md`](_templates/plan-template.md) | Turning an approved spec into an execution plan |
| Tasks | [`tasks-template.md`](_templates/tasks-template.md) | Breaking a plan into verifiable units of work |
| Evidence | [`evidence-template.md`](_templates/evidence-template.md) | Recording objective proof that criteria are met |
| Decision Log | [`decision-log-template.md`](_templates/decision-log-template.md) | Capturing a decision with options and consequences |
| Progress Log | [`progress-log-template.md`](_templates/progress-log-template.md) | Session-by-session status while executing a plan |
| Pull Request | [`pull-request-template.md`](_templates/pull-request-template.md) | PR descriptions that satisfy the D4 CI gates |
| Code Annotations | [`code-annotation-boilerplate.md`](_templates/code-annotation-boilerplate.md) | Adding `@arch-id` / `@arch-rel` headers and test names |
| Diagram Review | [`diagram-review-checklist-template.md`](_templates/diagram-review-checklist-template.md) | Reviewing compiled diagrams against the Visual Style Contract |
| Sidecar Review | [`sidecar-review-checklist-template.md`](_templates/sidecar-review-checklist-template.md) | Reviewing sidecar changes (IDs, lifecycle, render targets, hygiene) |

## 4. Workflow

```text
spec ──> plan ──> tasks ──> work sessions (progress log)
  │                                   │
  └── decision log (as needed)        └── evidence log ──> pull request
```

## 5. Conventions

- **Placeholders:** `{{like_this}}` — replace or delete.
- **Traceability IDs:** `SYS-*`, `SYS-*.CNT-*`, `SYS-*.CNT-*.CMP-*`, `EXT-*`,
  `PER-*`, `REL-<SRC>-<TGT>-<NN>`; IDs are unique across the lint run.
- **Status:** `planned` / `active` / `deprecated` on containers, components, and
  relationships only; `active` is the default.
- **Logs are append-only:** decision logs and progress logs are never rewritten;
  corrections are new entries.
- **Naming:** `spec-{{id}}.md`, `plan-{{id}}.md`, `tasks-{{id}}.md`,
  `evidence-{{id}}.md`, `decision-log.md` (one per system),
  `progress-{{id}}.md`.
- **Generated artifacts:** commit text sources only; no binary exports; never
  hand-edit a generated file.
- **Structurizr:** Planned — not implemented in v1.0.

## 6. Implementation status and quick start

The v1.0 toolchain landed on 2026-12-05 (plan Phases 1–4): the JSON Schema
(`schema/d4-arch.schema.json`), the deterministic compiler
(`tools/d4_compile.py` with shared model logic in `tools/d4_model.py`), the
v1.0 linter at the repository root, the reference example with fixtures and
nine goldens under `examples/payment/`, a 64-test suite in `tests/`, and the CI
gate in `.github/workflows/d4.yml`.

```bash
# Validate a sidecar against the schema (via the compiler's checks)
python3 tools/d4_compile.py render \
  --arch examples/payment/system.arch.yaml --target mermaid --level 2 \
  --out diagrams/architecture-L2.mmd

# Generate the work breakdown from a sidecar
python3 tools/d4_compile.py tickets \
  --arch examples/payment/system.arch.yaml --out examples/payment/tickets.md

# Run the CI gate (orphan/ghost, diagram checks, content-hash drift, boundary audit)
python3 d4_linter.py \
  --arch examples/payment/system.arch.yaml \
  --src examples/payment/src \
  --tests examples/payment/tests \
  --iac examples/payment/iac \
  --base-ref origin/main \
  --fail-on-boundary --security-label security-reviewed

# Run the full test suite
python3 -m pytest tests/ -q
```

Troubleshooting: `D4-L021` = stale artifact, re-run the compiler; `D4-L011`/
`L012` = missing `@arch-id`/`@arch-rel` annotations; `D4-L001` = duplicate ID
across sidecars; `D4-E005`/`L006` = level/focus mismatch; `D4-L030` =
cross-boundary change needing the security label.
