# Migration Notes: DDDD → D4

**Status:** Definitive — v1.0.0
**Date:** 2026-12-05
**Plan:** [`plan-v1.md`](plan-v1.md)
**Related:** [Documentation index](../README.md) · [Specification](../specification.md) · [Compiler contract](../compiler.md) · [Linter contract](../linter.md) · [Tooling reference](../tooling.md) · [Decision log](decisions.md)

## 1. Rename and repository move

The system formerly called **DDDD (Decomposable Diagram-Driven Documentation)**
is now **D4 (Decomposable Diagram-Driven Documentation)**. The canonical project
moved from `PaulKirwan/data-platform` to `PaulKirwan/d4-docs`.

| Former artifact | D4 replacement | State |
| :--- | :--- | :--- |
| `decomposable_diagram_driven_documentation_dddd_specification.md` | [`specification.md`](../specification.md) | Superseded |
| `dddd_multi_target_compiler_skill.md` | [`compiler.md`](../compiler.md) | Superseded |
| `dddd_diagramming_skills_tooling_reference.md` | [`tooling.md`](../tooling.md) | Superseded |
| `dddd_tool_agnostic_traceability_drift_linter.py` | `d4_linter.py` | Renamed; v1.0 contract implementation |
| `docs/decomposable-diagram-driven-documentation/` | `docs/` | Moved |
| `docs/qwen/dddd-master-remediation-plan.md` | [`plan-v1.md`](plan-v1.md) | Superseded |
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
| Golden coverage | Subset | All five targets × all three levels |
| Schema ordering | Field table/schema before new fields | Model decisions first; schema and field table last |

## 4. Implementation status

The executable toolchain landed on 2026-12-05 (plan Phases 1–4):

- `schema/d4-arch.schema.json` — draft 2020-12, with `schema/CHANGELOG.md`.
- `tools/d4_compile.py` (+ shared `tools/d4_model.py`) — deterministic
  Mermaid/Draw.io/PlantUML/Structurizr/Markdown adapters and ticket mode.
- `d4_linter.py` — global ID registry, zoom-aware diagram checks, content-hash
  drift, and boundary audit.
- `examples/payment/` — reference sidecar, annotated src/tests/iac fixtures,
  sixteen goldens, and `tickets.md`.
- `tests/` — schema, compiler, linter, goldens, and fixture coverage.
- `.github/workflows/d4.yml` — the CI gate.

Structurizr is supported in v1.0.

## 5. How to use the new set

1. Read the [documentation index](../README.md).
2. Read the [specification](../specification.md) fully before authoring a sidecar.
3. Use the [compiler contract](../compiler.md) and [linter contract](../linter.md).
4. Use the [tooling reference](../tooling.md) before installing a skill.
5. Record new decisions in the [decision log](decisions.md).
6. Start new project documents from the [template index](../../templates/documents/README.md).

## 6. Link and reference hygiene

- Use `D4`, not `DDDD`, in new text.
- Use `specification.md`, `compiler.md`, `linter.md`, and
  `tooling.md`.
- Use `docs/` as the canonical documentation path.
- Structurizr is supported in v1.0; see the compiler contract.
- Historical mentions of DDDD belong only in this migration note.

## 7. v1.3 diagram readability migration

v1.3 changes Draw.io presentation, not the sidecar schema (`1.0`). Existing
sidecars remain valid.

- **Regenerate every `.drawio` artifact.** The layered layout, exact ports,
  waypoints, and `edgeLabel` child cells are intentional output changes. Do not
  hand-merge old geometry.
- **Expect new linter findings.** `D4-L057` density, `D4-L058` label
  width/overlap, and `D4-L059` edge routing may fail views that previously
  passed. Split dense views with [`d4.views.yaml`](../views.md) rather than
  suppressing the diagnostics.
- **Review custom themes.** The default `gap_y` is now 60 and `outside_gap` is
  60. Themes that set these tokens keep their values; themes that relied on the
  old defaults inherit the new ones. The new `max_layer_width`,
  `outer_max_height`, `label_max_chars`, and `label_max_lines` tokens are
  optional.
- **Long IDs may need a wider node.** If an ID badge overflows, set
  `layout.node_width` (for example `340`) in the project theme. This is a
  presentation token; the model is unchanged.
- **Other renderers are unchanged.** Mermaid, PlantUML, and Structurizr keep
  their native layout engines. Their artifacts only change if the theme hash
  changes.
- **Named views are additive.** `d4.views.yaml` is a separate versioned file;
  existing `render_targets` continue to compile. `compile-all.py --views`
  compiles both.

## 8. v1.4 Governed Intent migration

v1.4 adds separate artifacts and validators. The `.arch.yaml` sidecar schema
remains `1.0`; existing models, diagrams, and tickets do not need migration.

- **New artifacts:** `*.ewp.yaml`, `d4.contracts.yaml`, and `*.evidence.yaml`.
  They are versioned independently and validated by `d4 ewp`, `d4 contracts`,
  and `d4 evidence`.
- **New CLI:** `tools/d4.py` is a thin umbrella over the existing tools. Direct
  calls to `d4_compile.py`, `d4_linter.py`, and `d4_doctor.py` remain supported.
- **EWPs:** start with `draft`; move to `approved` only when architecture
  references, acceptance criteria, and evidence requirements are present.
  `completed` should have a passing evidence record. Permissions are declarative
  in v1.4; enforcement is v1.6.
- **Contracts:** add a `d4.contracts.yaml` with generic references. v1.4 checks
  existence, identity, ownership, and architecture references; it does not parse
  contract contents or assess compatibility.
- **Evidence:** add `*.evidence.yaml` records with subject, command, result,
  provenance, and artifacts. Local artifact hashes are verified; external URIs
  are accepted without fetching.
- **Diff:** `d4 diff --before <sidecar> --after <sidecar>` exits `0` for no
  change, `1` for a change, and `2` for an error. Comments and formatting are
  invisible.
- **Registry verify:** `d4 registry verify --registry d4.registry.yaml` checks
  system identity, global node identity, and cross-system references.
- **Upgrade:** run `tools/d4_init.py --update <target>` to vendor the new tools
  and schemas, then add the artifacts. The project starter includes example
  `d4.contracts.yaml`, EWP, and evidence files.
- **Deferred:** annotation-aware source scanning, contract adapters and
  compatibility checks, `d4 assure`, and IaC linkage are v1.5. Agent execution
  boundaries and permission enforcement are v1.6.

## 9. v1.5 Verified Implementation migration

v1.5 adds verification tools and one new optional artifact. The `.arch.yaml`
sidecar schema remains `1.0`; v1.4 EWPs, contracts, and evidence remain valid.

- **New commands:** `d4 evidence scan` (also `d4 scan`), `d4 assure`,
  `d4 evidence index`, `d4 contracts validate --check-content`,
  `d4 contracts compat`, and `d4 exceptions validate`.
- **Scan:** reads `@arch-id`/`@arch-rel`, Terraform `ArchID`/`arch_id`,
  Kubernetes `d4.io/arch-id`, Compose `d4.arch-id`, and `Test_REL_*` names. It
  is read-only and reports missing/ghost IDs, `code_refs` gaps, and IaC
  linkage. Add annotations or tags to fix findings, not model edits.
- **Assurance:** `d4 assure` runs the requested sections and emits one JSON
  report with provenance. Use `--strict` to fail on warnings and `--out` to
  publish the report as a CI artifact.
- **Contract content:** `--check-content` parses local JSON Schema, OpenAPI,
  AsyncAPI, and ODCS files. `d4 contracts compat` reports basic structural
  breaking changes; it is not a full semantic contract linter.
- **Exceptions:** add a separate `*.exceptions.yaml` with owner, reason,
  approver, and expiry. Expired exceptions do not suppress findings.
- **Evidence index:** `d4 evidence index` summarizes records by status/type and
  subject counts.
- **Upgrade:** run `tools/d4_init.py --update <target>` to vendor the new tools
  and exceptions schema, then add the scan/assure steps to CI. Keep
  `d4_linter.py` in the pipeline; the scan complements it.
- **Deferred:** full AST analysis, runtime drift, SBOM/graph analysis, and agent
  execution enforcement.

## 10. v1.6 Governed Agent Execution migration

v1.6 adds declarative agent execution governance. The `.arch.yaml` schema and
the v1.4/v1.5 artifacts remain compatible.

- **New artifacts:** `d4.agents.yaml` and `*.execution.yaml`.
- **Agent profiles:** declare capabilities, repositories, paths, actions, and
  approval requirements. They do not grant runtime access.
- **Execution requests:** bind an EWP, an agent, actions/paths, approvals, and
  evidence. `d4 execute check` is a pre-flight boundary check; it never runs the
  command.
- **Effective permission:** the intersection of the agent and EWP boundaries.
  A deny in either wins. `deploy`, `delete`, and `network` require approved,
  unexpired approvals.
- **EWP transitions:** use `d4 ewp transition` to move
  `draft` → `approved` → `in-progress` → `completed`/`rejected`. The command
  appends an audit record and updates the status; it rewrites YAML and does not
  preserve comments. Completed requires passing evidence.
- **Assurance:** `d4 assure --agents --execution --ewp` adds an execution
  section to the report.
- **Upgrade:** run `tools/d4_init.py --update <target>` to vendor the new tools
  and schemas; add an agent profile and an execution request to CI.
- **Deferred:** actual execution, sandboxing, secret injection, model/prompt
  management, and an identity provider for approvals.

## 11. v1.7 Continuous Assurance migration

v1.7 adds runtime evidence ingestion, drift detection, and portfolio rollup. The
`.arch.yaml` sidecar schema remains `1.0`; v1.4–v1.6 artifacts remain
compatible.

- **New artifact:** `*.runtime.yaml` (`runtime_version: "1.0"`) containing
  `environment`, `collected_at`, `source`, and optional components,
  dependencies, and contracts. Start from
  [`templates/documents/runtime-snapshot-template.yaml`](../../templates/documents/runtime-snapshot-template.yaml).
  External tools own collection; D4 validates and compares snapshots only.
- **New commands:** `d4 runtime validate` / `d4 runtime list`, `d4 drift`, and
  `d4 portfolio`.
- **Drift:** `d4 drift --runtime <file> --arch <sidecar> [--contracts <file>]`
  reports missing/undeclared components and dependencies, status/technology
  drift, contract-version drift, and stale snapshots (`--max-age-hours`, default
  24). `--now` fixes the staleness clock for deterministic runs.
- **Assurance:** `d4 assure --snapshot <file>` adds an additive `drift` section
  while keeping `assurance_version: "1.0"`. Use `--snapshot-now` and
  `--max-age-hours` for deterministic staleness.
- **Portfolio:** `d4 portfolio --registry d4.registry.yaml --assurance <report>
  --runtime <snapshot>` maps inputs to registered systems and emits per-system
  attention (`ok`, `warning`, `critical`, `unassured`). It does not re-run the
  scan/contracts/EWP/evidence/execution validators.
- **Safety boundary:** D4 does not collect live runtime data, run collectors or
  daemons, host dashboards, or remediate drift.
- **Upgrade:** run `tools/d4_init.py --update <target>` to vendor the new tools
  and runtime schema, then add collector output and `d4 drift`/`d4 portfolio`
  to CI as appropriate. Existing diagrams regenerate with the new provenance
  generator string if you refresh tooling and compile.

## 12. v2.0 Operational Conformance and Risk-Based Governance migration

v2.0 consolidates the governance chain and adds risk-based conformance. The
`.arch.yaml` sidecar schema remains `1.0`; v1.4–v1.7 artifacts and reports
remain compatible.

- **New artifact:** `d4.policy.yaml` (`policy_version: "1.0"`) with
  `default_tier`, four required tier definitions (`low`, `medium`, `high`,
  `critical`), optional system assignments, per-tier `required_sections`,
  `max_errors`, `max_warnings`, and `max_snapshot_age_hours`. Start from
  [`templates/documents/policy-template.yaml`](../../templates/documents/policy-template.yaml).
  Risk tiers are system-level in v2.0.
- **New commands:** `d4 policy validate`, `d4 policy list`, and
  `d4 conformance --policy <policy> --assurance <report> [--system <SYS>]`.
  `d4 portfolio` accepts optional `--policy`.
- **Conformance:** evaluates an existing assurance JSON report; it does not
  re-run validators. Missing/error required sections (`D4-G121`), error budget
  or report error (`D4-G122`), warning budget (`D4-G123`), and snapshot
  freshness (`D4-G124`) produce `non-conformant` findings. Policy errors use
  `D4-G120`; usage/input/mapping errors use `D4-G125`.
- **Portfolio:** `d4 portfolio --policy` adds `policy`, per-system `risk` and
  `conformance`, and summary `conformant`/`non_conformant` counts. Non-conformant
  systems become `critical`; unassured stays `unassured`. Without `--policy`,
  output is unchanged.
- **Consolidation docs:** [`docs/governance.md`](../governance.md) links the
  full chain; [`docs/policy.md`](../policy.md) and
  [`docs/conformance.md`](../conformance.md) cover the new tools.
- **Upgrade:** run `tools/d4_init.py --update <target>` to vendor the policy
  schema/tools and include `d4.policy.yaml` in projects; add `d4 conformance`
  (and optionally `d4 portfolio --policy`) after `d4 assure` in CI.
- **Boundaries:** D4 remains without live collection, dashboards, remediation,
  agent runtime, hosted workflow approval, or security/SBOM scanning.
