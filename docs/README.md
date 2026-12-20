# D4 Documentation

D4 is a documentation-as-code method. The `.arch.yaml` sidecar is the source of
truth; diagrams and tickets are deterministic compiled views.

## Start here

- [Getting started](getting-started.md) — use D4 in a new project
- [Quick reference](quick-reference.md) — IDs, statuses, targets, annotations,
  commands
- [Diagram themes](theming.md) — default and in-house presentation tokens (v1.1)
- [Named views](views.md) — filtered, named render views (v1.3)
- [Engineering Work Packages](ewp.md) — bounded, traceable work (v1.4)
- [Contract references](contracts.md) — standard-neutral contract index (v1.4)
- [Evidence records](evidence.md) — provenance-carrying validation records (v1.4)
- [Semantic diff](diff.md) — deterministic architecture comparison (v1.4)
- [Registry verification](registry-verify.md) — cross-system integrity (v1.4)
- [Annotation scan](scan.md) — declared-vs-annotated coverage and IaC linkage (v1.5)
- [Unified assurance](assure.md) — one report across scan, contracts, EWPs, evidence, diff, and registry (v1.5)
- [Contract compatibility](contract-compatibility.md) — basic content and breaking-change checks (v1.5)
- [Agent profiles](agents.md) — declarative capabilities, paths, actions, and approvals (v1.6)
- [Execution requests](execution.md) — pre-flight boundaries, approvals, and provenance (v1.6)
- [Runtime snapshots](runtime.md) — ingested point-in-time observations from external collectors (v1.7)
- [Drift detection](drift.md) — declared-vs-observed runtime comparison and staleness (v1.7)
- [Portfolio rollup](portfolio.md) — registry-level assurance attention view (v1.7; risk policy v2.0)
- [Governance policy](policy.md) — risk tiers, budgets, freshness, and system assignments (v2.0)
- [Operational conformance](conformance.md) — evaluate assurance reports against a risk policy (v2.0)
- [Governance overview](governance.md) — consolidated intent-to-conformance chain and boundaries (v2.0)
- [Publishing docs with Zensical](publishing.md) — static site build and nav checks
- [Troubleshooting](troubleshooting.md) — common diagnostics and fixes
- [Upgrading an existing project](upgrading.md) — tooling-only refresh via `--update`
- [D4 v1.0 specification](specification.md) — the normative model and rules

## Canonical contracts

| Document | Purpose | Status |
| :--- | :--- | :--- |
| [D4 v1.0 specification](specification.md) | Model, IDs, status, zoom semantics, visual contract, enforcement | Normative |
| [Compiler contract](compiler.md) | CLI, adapters, provenance, tickets | Normative for the compiler |
| [Linter contract](linter.md) | CLI, checks, diagnostics, drift, boundary audit | Normative for the linter |
| [Tooling reference](tooling.md) | Skill catalog, pins, licenses, audit dates | Advisory |

The specification is normative. The compiler/linter contracts are normative for
their tools. Templates are advisory; if a template conflicts with the spec, the
spec wins.

## Templates and starter

- [Document templates](../templates/documents/README.md) — spec, plan, tasks,
  evidence, decision, progress, PR, annotation, and review templates
- [Project starter](../templates/project/README.md) — copied by `d4_init.py`
- [Minimal example](../examples/minimal/README.md) — one container, one external
- [Payment reference example](../examples/payment/system.arch.yaml) — full model
- [Architecture landing page example](../examples/payment/diagrams/README.md)
- [Deterministic scripts](../scripts/README.md)
- [Portable agent skill](../skills/d4/SKILL.md)

## Project history

Implementation history is kept separately and is not required to use D4:

- [Implementation plan](internal/plan-v1.md)
- [v1.0.0 release-hardening plan](internal/plan-v1.0-hardening.md)
- [v1.1 plan](internal/plan-v1.1.md)
- [v1.1 tasks](internal/tasks-v1.1.md)
- [v1.2 plan](internal/plan-v1.2.md)
- [v1.2 tasks](internal/tasks-v1.2.md)
- [v1.3 plan](internal/plan-v1.3.md)
- [v1.3 tasks](internal/tasks-v1.3.md)
- [v1.3 pilot evidence](internal/pilot-data-platform-v1.3.md)
- [v1.4 plan](internal/plan-v1.4.md)
- [v1.4 tasks](internal/tasks-v1.4.md)
- [v1.4.4 SVG/boundary evidence](internal/pilot-data-platform-v1.4.4.md)
- [v1.5 plan](internal/plan-v1.5.md)
- [v1.5 tasks](internal/tasks-v1.5.md)
- [v1.5 pilot evidence](internal/pilot-data-platform-v1.5.md)
- [v1.5.1 edge-aware label evidence](internal/pilot-data-platform-v1.5.1.md)
- [v1.6 plan](internal/plan-v1.6.md)
- [v1.6 tasks](internal/tasks-v1.6.md)
- [v1.6 pilot evidence](internal/pilot-data-platform-v1.6.md)
- [v1.7 plan](internal/plan-v1.7.md)
- [v1.7 tasks](internal/tasks-v1.7.md)
- [v1.7 pilot evidence](internal/pilot-data-platform-v1.7.md)
- [v2.0 plan](internal/plan-v2.0.md)
- [v2.0 tasks](internal/tasks-v2.0.md)
- [v2.1 plan](internal/plan-v2.1.md)
- [v2.1 tasks](internal/tasks-v2.1.md)
- [v2.2 plan](internal/plan-v2.2.md)
- [v2.2 tasks](internal/tasks-v2.2.md)
- [v2.3 plan](internal/plan-v2.3.md)
- [v2.3 tasks](internal/tasks-v2.3.md)
- [v2.4 plan](internal/plan-v2.4.md)
- [v2.4 tasks](internal/tasks-v2.4.md)
- [v2.5 plan](internal/plan-v2.5.md)
- [v2.5 tasks](internal/tasks-v2.5.md)
- [v2.6 plan](internal/plan-v2.6.md)
- [v2.6 tasks](internal/tasks-v2.6.md)
- [v2.7 plan](internal/plan-v2.7.md)
- [v2.7 tasks](internal/tasks-v2.7.md)
- [v2.10 plan](internal/plan-v2.10.md)
- [v2.10 tasks](internal/tasks-v2.10.md)
- [v2.11 plan](internal/plan-v2.11.md)
- [v2.11 tasks](internal/tasks-v2.11.md)
- [v2.12 plan](internal/plan-v2.12.md)
- [v2.12 tasks](internal/tasks-v2.12.md)
- [v2.13 plan](internal/plan-v2.13.md)
- [v2.13 tasks](internal/tasks-v2.13.md)
- [v2.14 plan](internal/plan-v2.14.md)
- [v2.14 tasks](internal/tasks-v2.14.md)
- [v2.15 plan](internal/plan-v2.15.md)
- [v2.15 tasks](internal/tasks-v2.15.md)
- [v2.7–v2.9 pilot evidence](internal/pilot-data-platform-v2.7.md)
- [v2.8 plan/tasks: see PLAN-D4-016](internal/tasks-v2.7.md)
- [v2.3 pilot evidence](internal/pilot-data-platform-v2.3.md)
- [v2.0 pilot evidence](internal/pilot-data-platform-v2.0.md)
- [v2.1/v2.1.1 pilot evidence](internal/pilot-data-platform-v2.1.md)
- [v2.2 pilot evidence](internal/pilot-data-platform-v2.2.md)
- [v1.4 pilot evidence](internal/pilot-data-platform-v1.4.md)
- [Review inputs (2026-12-13)](internal/2026-12-13/README.md)
- [Tasks](internal/tasks-v1.md)
- [Progress log](internal/progress-v1.md)
- [Decision log](internal/decisions.md)
- [Conformance audit](internal/audit-v1.md)
- [Data-platform pilot evidence](internal/pilot-data-platform.md)
- [Cross-sidecar design proposal](internal/design-cross-sidecar.md)
- [Review inputs (2026-12-12)](internal/2026-12-12/README.md)
- [Migration notes](internal/migration.md)

## Agent entry points

- [AGENTS.md](../AGENTS.md) — AGENTS.md-compatible harnesses
- [CLAUDE.md](../CLAUDE.md) — Claude Code
- [GEMINI.md](../GEMINI.md) — Gemini CLI / Antigravity
- [GitHub Copilot](../.github/copilot-instructions.md)
- [Cursor](../.cursor/rules/d4.mdc)
- [Aider](../CONVENTIONS.md)
- [Long-tail harness reference copies](../integrations/agent-harnesses/README.md)
  (Windsurf, Cline, Roo, Continue, Junie, Amazon Q, Kilo Code)

## Implementation status

The v1.4 JSON Schema, compiler, linter, reference example, tests, and CI gate
are implemented, including configurable roots, themes, Zensical publishing, the
doctor preflight, registry validation, layered Draw.io layout, named views,
readability diagnostics, EWPs, contract references, evidence records, semantic
diff, registry verification, agent/execution governance, continuous assurance
from ingested runtime snapshots, and risk-based governance policy/conformance.
**v2.15.0 released 2026-12-20**. See the [changelog](../CHANGELOG.md) and the
[governance overview](governance.md).
