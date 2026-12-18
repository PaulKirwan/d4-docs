# D4 Quick Reference

## IDs

| Kind | Form | Example |
| :--- | :--- | :--- |
| System | `SYS-<NAME>` | `SYS-PAY` |
| Container | `SYS-<NAME>.CNT-<NAME>` | `SYS-PAY.CNT-API` |
| Component | `SYS-<NAME>.CNT-<NAME>.CMP-<NAME>` | `SYS-PAY.CNT-API.CMP-ROUTER` |
| External | `EXT-<NAME>` | `EXT-STRIPE` |
| Person | `PER-<NAME>` | `PER-OPERATOR` |
| Relationship | `REL-<SRC>-<TGT>-<NN>` | `REL-API-STRIPE-01` |

- Component relationship abbreviations use the containing container name.
- `REL` sequence is zero-padded and scoped to the ordered abbreviation pair.
- IDs are globally unique across the lint run and never reused.
- `SYS-*` is not a relationship endpoint; self-edges are not allowed.

## Status

`planned` / `active` (default) / `deprecated` on `CNT`, `CMP`, and `REL` only.

| Status | Diagram | Annotation | Orphan | Tickets |
| :--- | :--- | :--- | :--- | :--- |
| `planned` | rendered, `(planned)` | not required | exempt | if `plan_refs` empty |
| `active` | rendered | required | required | if `plan_refs` empty |
| `deprecated` | muted/dashed | not required | exempt | no |

## Targets

| Target | Format | Artifact |
| :--- | :--- | :--- |
| Mermaid | `mermaid` | `.mmd` |
| Draw.io | `drawio` | uncompressed `.drawio` |
| PlantUML C4 | `plantuml` | `.puml` |
| Structurizr | `structurizr` | `.dsl` |
| Markdown page | `markdown` | `.md` with embedded Mermaid |
| Architecture index | `architecture-index` | `.md` landing page (level 1 only) |

Structurizr is supported in v1.0.

## Zoom levels

- L1: system + connected externals/persons; no `CNT`/`CMP` nodes.
- L2: system boundary + all containers + connected externals/persons; no `CMP`
  nodes.
- L3: focus container + its components + direct sibling containers/externals/
  persons; `focus` is required.

## Annotations

```text
@arch-id: SYS-NAME.CNT-NAME.CMP-NAME
@arch-rel: REL-API-STRIPE-01
```

IaC: `ArchID = "SYS-NAME.CNT-NAME"` or `arch_id = "..."`.
Tests: `Test_REL_<SRC>_<TGT>_<NN>_<Behaviour>`.

## Commands

```bash
python3 scripts/compile-all.py --arch system.arch.yaml
python3 scripts/compile-all.py --arch system.arch.yaml --views d4.views.yaml
python3 tools/d4.py render --arch system.arch.yaml --target mermaid --level 2 --out docs/architecture/L2.mmd
python3 tools/d4.py render --arch system.arch.yaml --target drawio --level 2 --view VIEW-L2-DATAFLOW --views d4.views.yaml --out docs/architecture/L2-dataflow.drawio
python3 tools/d4.py tickets --arch system.arch.yaml --out docs/planning/tickets.md
python3 tools/d4.py system-map --registry d4.registry.yaml --target mermaid --out docs/architecture/system-map.mmd
python3 tools/d4.py diff --before /tmp/base/system.arch.yaml --after system.arch.yaml
python3 tools/d4.py registry verify --registry d4.registry.yaml
python3 tools/d4.py contracts validate --contracts d4.contracts.yaml --arch system.arch.yaml
python3 tools/d4.py ewp validate --ewp docs/planning/payment.ewp.yaml --arch system.arch.yaml --contracts d4.contracts.yaml
python3 tools/d4.py evidence validate --evidence docs/planning/payment.evidence.yaml --arch system.arch.yaml --ewp docs/planning/payment.ewp.yaml --contracts d4.contracts.yaml
python3 tools/d4.py evidence record --evidence docs/planning/payment.evidence.yaml --id EVD-PAY-API-01 --type test --status pass --result "12 passed" --tool pytest --tool-version 8.3.0 --arch system.arch.yaml --subject-arch SYS-PAY.CNT-API --artifact artifacts/pytest-summary.txt --append
python3 tools/d4.py evidence index --evidence docs/planning/payment.evidence.yaml
python3 tools/d4.py evidence scan --arch system.arch.yaml --src src --tests tests --iac iac
python3 tools/d4.py contracts compat --before old/openapi.yaml --after new/openapi.yaml --kind openapi
python3 tools/d4.py exceptions validate --exceptions docs/planning/exceptions.yaml
python3 tools/d4.py assure --arch system.arch.yaml --src src --tests tests --iac iac --contracts d4.contracts.yaml --ewp docs/planning/payment.ewp.yaml --evidence docs/planning/payment.evidence.yaml --agents d4.agents.yaml --execution docs/planning/payment.execution.yaml --snapshot runtime.yaml
python3 tools/d4.py runtime validate --runtime runtime.yaml --arch system.arch.yaml --contracts d4.contracts.yaml
python3 tools/d4.py runtime list --runtime runtime.yaml --json
python3 tools/d4.py drift --runtime runtime.yaml --arch system.arch.yaml --contracts d4.contracts.yaml --json
python3 tools/d4.py portfolio --registry d4.registry.yaml --assurance reports/payment.assurance.json --runtime runtime.yaml --policy d4.policy.yaml --json
python3 tools/d4.py policy validate --policy d4.policy.yaml
python3 tools/d4.py policy list --policy d4.policy.yaml --json
python3 tools/d4.py conformance --policy d4.policy.yaml --assurance reports/payment.assurance.json --system SYS-PAY --now 2026-12-15T23:00:00Z --json
python3 tools/d4.py agents validate --agents d4.agents.yaml
python3 tools/d4.py execute validate --execution docs/planning/payment.execution.yaml --agents d4.agents.yaml --ewp docs/planning/payment.ewp.yaml
python3 tools/d4.py execute check --execution docs/planning/payment.execution.yaml --agents d4.agents.yaml --ewp docs/planning/payment.ewp.yaml
python3 tools/d4.py ewp transition --ewp docs/planning/payment.ewp.yaml --id EWP-PAY-API-01 --to in-progress --actor AGENT-PAY-BUILDER
python3 tools/d4_doctor.py --arch system.arch.yaml --config d4.config.yaml
python3 d4_linter.py --arch system.arch.yaml --config d4.config.yaml
python3 d4_linter.py --arch system.arch.yaml --views d4.views.yaml
# d4.config.yaml supplies the default roots; --src/--tests/--iac override it.
```

These commands run from a scaffolded project; `d4_init.py` vendors the tools and schema.

## Governed intent

- **EWP** (`*.ewp.yaml`): bounded work with architecture/contract references,
  acceptance criteria, evidence requirements, and declarative permissions.
- **Contracts** (`d4.contracts.yaml`): standard-neutral references to OpenAPI,
  AsyncAPI, JSON Schema, ODCS, Protobuf, or other contracts.
- **Evidence** (`*.evidence.yaml`): provenance-carrying validation records.
- **Diff**: semantic sidecar comparison; exit `0` no change, `1` change, `2`
  error.
- **Registry verify**: system identity and cross-system reference integrity.

v1.4 validates these artifacts. v1.5 adds annotation-aware scan, basic contract
content/compatibility, evidence index, exceptions, and `d4 assure`. Permission
enforcement is v1.6; continuous assurance is v1.7; risk-based conformance is
v2.0.

## Governed execution

- **Agent profile** (`d4.agents.yaml`): capabilities, repositories, paths,
  actions, and approval requirements. Declarative only.
- **Execution request** (`*.execution.yaml`): EWP + agent + actions + paths +
  approvals + evidence. `d4 execute check` is a pre-flight boundary check; it
  never runs commands.
- Effective permission is the intersection of the agent and EWP boundaries; a
  deny in either wins.
- `deploy`, `delete`, and `network` require approved, unexpired approvals.
- EWP lifecycle transitions are audited; completed requires passing evidence.

## Continuous assurance

- **Runtime snapshot** (`*.runtime.yaml`): point-in-time observations ingested
  from an external collector. D4 validates and compares; it never collects live
  runtime data.
- **Drift** (`d4 drift`): compares active declared `CNT`/`CMP`, relationships,
  technologies, and contract versions with the snapshot; reports missing,
  undeclared, status/technology/contract drift, and stale snapshots.
- **Assurance:** `d4 assure --snapshot <file>` adds a `drift` section with
  optional `--snapshot-now` and `--max-age-hours` (default 24).
- **Portfolio** (`d4 portfolio`): rolls registry, assurance reports, and runtime
  snapshots into per-system attention (`ok`, `warning`, `critical`,
  `unassured`).
- **Codes:** `D4-G100`–`D4-G104` runtime validation/staleness; `D4-G105`–`D4-G112`
  drift; `D4-G113` drift usage; `D4-G114` portfolio mapping/load.

## Risk-based governance

- **Policy** (`d4.policy.yaml`, `policy_version: "1.0"`): `default_tier`,
  closed tiers `low`/`medium`/`high`/`critical`, optional `systems` assignments.
- **Tier requirements:** `required_sections`, `max_errors` (default `0`),
  `max_warnings` (integer or `null`), `max_snapshot_age_hours` (number or
  `null`).
- **Conformance:** `d4 conformance --policy ... --assurance <report> [--system
  <SYS-ID>] [--now ...]`; exit `0` conformant, `1` non-conformant, `2` error.
- **Portfolio:** `d4 portfolio --policy d4.policy.yaml` adds `risk` and
  `conformance` per system; non-conformant systems become `critical`;
  unassured systems remain `unassured`.
- **Codes:** `D4-G120` policy; `D4-G121` required section missing/error;
  `D4-G122` error budget/report error; `D4-G123` warning budget; `D4-G124`
  snapshot freshness; `D4-G125` conformance usage/input/mapping.

## Verification

- `d4 evidence scan` compares declared architecture with `@arch-id`/`@arch-rel`,
  Terraform/Kubernetes/Compose tags, and test names.
- `d4 assure` produces one report across scan, contracts, EWP, evidence, diff,
  registry, execution, and optional runtime drift checks.
- `D4-G050`–`D4-G055` scan findings; `D4-G070`–`D4-G077` contract content;
  `D4-G080`/`D4-G081` exceptions; `D4-G090`–`D4-G099` agents/execution.
- Scan, assurance, drift, and portfolio are read-only; they never modify the
  sidecar, snapshot, or source.

## Readability

- Draw.io uses a deterministic layered layout with orthogonal waypoints.
- Split a dense view with [`d4.views.yaml`](views.md); do not duplicate the sidecar.
- `D4-L057` density budgets, `D4-L058` label width/overlap, and `D4-L059`
  edge-through-node/crossings are reported by the linter.
- A 14-node L3 view should have no overlapping labels; a 25-container/100+-edge
  L2 view should be split or accepted only if it remains legible.

## Never

- Hand-edit generated diagrams or tickets.
- Invent IDs, fields, statuses, or targets.
- Put secrets in a sidecar.
