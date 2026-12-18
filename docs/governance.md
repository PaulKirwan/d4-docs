# D4 Governance Overview (v2.0)

D4 maintains a verifiable governance chain from declared intent to operational
conformance. Each step has an artifact, a deterministic validator or compiler,
and an evidence trail. v2.0 consolidates the chain and adds risk-based
governance without turning D4 into a runtime platform.

**Related:** [Specification](specification.md) · [Governance policy](policy.md) ·
[Operational conformance](conformance.md) ·
[Unified assurance](assure.md) · [Portfolio rollup](portfolio.md) ·
[Documentation index](README.md)

## The governance chain

| Stage | Artifact / artifact family | Commands | Guide |
| :--- | :--- | :--- | :--- |
| 1. Architecture model | `system.arch.yaml` (`schema_version: "1.0"`) | `d4 lint`, `d4 diff`, `d4 render` | [Specification](specification.md) · [Linter](linter.md) |
| 2. Governed intent | `*.ewp.yaml`, `d4.contracts.yaml`, `d4.registry.yaml` | `d4 ewp validate/transition`, `d4 contracts validate/compat`, `d4 registry verify` | [EWP](ewp.md) · [Contracts](contracts.md) · [Registry](registry-verify.md) |
| 3. Agent execution boundary | `d4.agents.yaml`, `*.execution.yaml` | `d4 agents validate`, `d4 execute validate/check` | [Agents](agents.md) · [Execution](execution.md) |
| 4. Verification evidence | `*.evidence.yaml`, annotations/IaC | `d4 evidence validate/record/index/scan` | [Evidence](evidence.md) · [Scan](scan.md) |
| 5. Unified assurance | Assurance JSON (`assurance_version: "1.0"`) | `d4 assure` (+ exceptions) | [Assurance](assure.md) · [Exceptions](assure.md#exceptions) |
| 6. Runtime observation | `*.runtime.yaml` (`runtime_version: "1.0"`) | `d4 runtime validate/list`, `d4 drift` | [Runtime](runtime.md) · [Drift](drift.md) |
| 7. Portfolio rollup | Portfolio JSON (`portfolio_version: "1.0"`) | `d4 portfolio` | [Portfolio](portfolio.md) |
| 8. Risk-based governance | `d4.policy.yaml`, Conformance JSON (`conformance_version: "1.0"`) | `d4 policy validate/list`, `d4 conformance`, `d4 portfolio --policy` | [Policy](policy.md) · [Conformance](conformance.md) |

## Risk-based governance model (v2.0)

v2.0 makes risk proportionate and explicit:

1. **Declare expectations.** A versioned `d4.policy.yaml` defines four closed
   tiers (`low`, `medium`, `high`, `critical`), a `default_tier`, and system
   assignments. Each tier sets required assurance sections, error/warning
   budgets (total plus optional v2.2 per-code and per-section scoped
   budgets), and an optional snapshot freshness limit.
2. **Produce evidence.** `d4 assure` runs the requested validators and writes
   an assurance report with provenance. `d4 drift` and `d4 assure --snapshot`
   add runtime drift evidence.
3. **Evaluate conformance.** `d4 conformance` compares the assurance report
   with the resolved tier and emits `conformant` or `non-conformant` findings
   (`D4-G120`–`D4-G127`; `D4-G126`/`D4-G127` are the v2.2 scoped per-code and
   per-section warning budgets).
4. **Roll up attention.** `d4 portfolio --policy` adds risk tier and
   conformance to each system; non-conformant systems become `critical` and
   unassured systems remain `unassured`. Without `--policy`, portfolio output
   is unchanged.
5. **Act outside D4.** Teams fix the architecture, tests, evidence, policy, or
   exceptions. D4 reports; it does not remediate or approve.

## Boundaries

D4 owns the model, governance artifacts, deterministic validation/comparison,
and evidence reports. It does **not** own:

- live data collection, metrics/log storage, or runtime agents/daemons;
- sandboxing, secret injection, model/prompt management, or identity providers;
- hosted dashboards, workflow execution, exception approval, or remediation;
- runtime security scanning, SBOM, vulnerability, cost analysis, or full AST
  analysis.

External tools may supply snapshots and consume D4 reports. The `.arch.yaml`
sidecar schema remains `1.0`; every governance artifact is separately versioned.

## Release history

| Release | Theme | Main additions |
| :--- | :--- | :--- |
| v1.4 | Governed Intent | EWP, contract references, evidence records, diff, registry verification, umbrella CLI |
| v1.5 | Verified Implementation | Annotation scan, IaC linkage, contract content/compatibility, `d4 assure`, exceptions |
| v1.6 | Governed Agent Execution | Agent profiles, execution requests/pre-flight checks, approvals, EWP transitions |
| v1.7 | Continuous Assurance | Runtime snapshots, drift detection, assurance drift section, portfolio rollup |
| v2.0 | Consolidation | Governance policy, risk tiers, conformance evaluation, portfolio `--policy`, consolidated overview |
| v2.1 | Modern Default Visual Style | Default palette/typography/shapes/canvas and consistent adapter application |

## Templates

- [Governance Policy template](../templates/documents/policy-template.yaml)
- [Runtime Snapshot template](../templates/documents/runtime-snapshot-template.yaml)
- [EWP](../templates/documents/ewp-template.yaml) ·
  [Contracts](../templates/documents/contracts-template.yaml) ·
  [Evidence](../templates/documents/evidence-record-template.yaml) ·
  [Exceptions](../templates/documents/exceptions-template.yaml)
- [Agent Profile](../templates/documents/agent-profile-template.yaml) ·
  [Execution Request](../templates/documents/execution-template.yaml)
- [Document template index](../templates/documents/README.md)
