# Migration Notes: DDDD → D4

**Status:** Definitive — v1.0.0
**Date:** 2026-12-05
**Plan:** [`plan-d4-v1.md`](plan-d4-v1.md)
**Related:** [Documentation index](README.md) · [Specification](d4-specification.md) · [Compiler contract](d4-compiler.md) · [Linter contract](d4-linter.md) · [Tooling reference](d4-tooling-reference.md) · [Decision log](decision-log.md)

## 1. Rename and repository move

The system formerly called **DDDD (Decomposable Diagram-Driven Documentation)**
is now **D4 (Decomposable Diagram-Driven Documentation)**. The canonical project
moved from `PaulKirwan/data-platform` to `PaulKirwan/d4-docs`.

| Former artifact | D4 replacement | State |
| :--- | :--- | :--- |
| `decomposable_diagram_driven_documentation_dddd_specification.md` | [`d4-specification.md`](d4-specification.md) | Superseded |
| `dddd_multi_target_compiler_skill.md` | [`d4-compiler.md`](d4-compiler.md) | Superseded |
| `dddd_diagramming_skills_tooling_reference.md` | [`d4-tooling-reference.md`](d4-tooling-reference.md) | Superseded |
| `dddd_tool_agnostic_traceability_drift_linter.py` | `d4_linter.py` | Renamed; v1.0 contract implementation |
| `docs/decomposable-diagram-driven-documentation/` | `docs/d4/` | Moved |
| `docs/qwen/dddd-master-remediation-plan.md` | [`plan-d4-v1.md`](plan-d4-v1.md) | Superseded |
| `PaulKirwan/data-platform` | `PaulKirwan/d4-docs` | Repository moved |

The former historical review plans (`docs/big-pickle`, `docs/deepseek`,
`docs/glm-5-3`, `docs/qwen`) were removed during the D4 cleanup. The old
`data-platform` repository history was archived in a local git bundle before the
repository was reset for reuse.

## 2. Naming rules

- **Short name:** D4.
- **Full name:** Decomposable Diagram-Driven Documentation.
- Diagnostic codes use `D4-E*` (compiler) and `D4-L*` (linter).
- Generator identity is `d4-compiler/<semver>`.
- The semantic ID prefixes are unchanged: `SYS-*`, `CNT-*`, `CMP-*`, `EXT-*`,
  `PER-*`, `REL-*`.

## 3. Behavior changes retained from v1.0

| Area | Prior plan | D4 v1.0 |
| :--- | :--- | :--- |
| ID uniqueness | Per sidecar namespace | Global across the lint run; `REL-*` collisions are errors |
| REL derivation | “last segment; container abbreviation allowed” | Component endpoints always use the containing container abbreviation |
| Provenance | `sidecar_sha256` vs filtered-model hash ambiguity | Both `sidecar-sha256` and `model-sha256`; model hash is the drift authority |
| Ticket generation | Active-only | Planned/active with empty `plan_refs`; deprecated skipped |
| Diagram relationship checks | Not fully specified for aggregated edges | Every constituent `REL-*` ID is preserved in edge labels and checked |
| Multi-sidecar linter | `--arch` glob, roots unclear | Global registry, shared roots, per-sidecar diagram checks |
| Boundary audit | Config not defined | Explicit `--base-ref`/`--changed-files`, `--fail-on-boundary`, `--security-label` |
| Reference example | YAML only | YAML plus annotated source, tests, and IaC fixtures |
| Golden coverage | Subset | All three targets × all three levels |
| Schema ordering | Field table/schema before new fields | Model decisions first; schema and field table last |

## 4. Implementation status

The executable toolchain landed on 2026-12-05 (plan Phases 1–4):

- `schema/d4-arch.schema.json` — draft 2020-12, with `schema/CHANGELOG.md`.
- `tools/d4_compile.py` (+ shared `tools/d4_model.py`) — deterministic
  Mermaid/Draw.io/PlantUML adapters and ticket mode.
- `d4_linter.py` — global ID registry, zoom-aware diagram checks, content-hash
  drift, and boundary audit.
- `examples/payment/` — reference sidecar, annotated src/tests/iac fixtures,
  nine goldens, and `tickets.md`.
- `tests/` — schema, compiler, linter, goldens, and fixture coverage.
- `.github/workflows/d4.yml` — the CI gate.

Structurizr remains Planned — not implemented (v1.1 backlog).

## 5. How to use the new set

1. Read the [documentation index](README.md).
2. Read the [specification](d4-specification.md) fully before authoring a sidecar.
3. Use the [compiler contract](d4-compiler.md) and [linter contract](d4-linter.md).
4. Use the [tooling reference](d4-tooling-reference.md) before installing a skill.
5. Record new decisions in the [decision log](decision-log.md).
6. Start new project documents from the [template index](_templates/README.md).

## 6. Link and reference hygiene

- Use `D4`, not `DDDD`, in new text.
- Use `d4-specification.md`, `d4-compiler.md`, `d4-linter.md`, and
  `d4-tooling-reference.md`.
- Use `docs/d4/` as the canonical documentation path.
- Structurizr is always written as “Planned — not implemented” in v1.0.
- Historical mentions of DDDD belong only in this migration note.
