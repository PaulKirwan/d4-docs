# Governance Policy (v2.0)

A governance policy declares an organization's risk tiers, the operational
conformance requirements for each tier, and which systems belong to each tier.
It is a separate versioned artifact (`d4.policy.yaml`) and does not change the
`.arch.yaml` sidecar schema or assurance report format.

Policy declares expectations; [`d4 conformance`](conformance.md) evaluates
existing assurance reports against those expectations. D4 does not collect
runtime data, approve exceptions, or remediate findings.

**Related:** [Operational conformance](conformance.md) ·
[Governance overview](governance.md) · [Portfolio rollup](portfolio.md) ·
[Unified assurance](assure.md) · [Specification](specification.md)

## File shape

```yaml
policy_version: "1.0"

default_tier: low

tiers:
  low:
    required_sections: []
    max_errors: 0
    max_warnings: null
    max_snapshot_age_hours: null
  medium:
    required_sections: [scan, contracts]
    max_errors: 0
    max_warnings: 25
    max_snapshot_age_hours: null
  high:
    required_sections:
      - scan
      - contracts
      - ewp
      - evidence
      - execution
      - drift
    max_errors: 0
    max_warnings: 5
    max_warnings_by_code:
      D4-G054: 2
    max_section_warnings:
      contracts: 2
    max_snapshot_age_hours: 24
  critical:
    required_sections:
      - scan
      - contracts
      - ewp
      - evidence
      - execution
      - drift
    max_errors: 0
    max_warnings: 0
    max_snapshot_age_hours: 4

systems:
  - id: SYS-PAY
    tier: high
    owner: payments-team
    rationale: Handles merchant settlements, ledger accounting, and payment data.
    notes: Reference assignment for the payment example.
```

The reference policy is [`examples/payment/d4.policy.yaml`](../examples/payment/d4.policy.yaml);
start a new policy from
[`templates/documents/policy-template.yaml`](../templates/documents/policy-template.yaml).

## Fields

| Field | Required | Meaning |
| :--- | :--- | :--- |
| `policy_version` | yes | Schema major/minor; `1.0` is current |
| `default_tier` | yes | Tier applied to systems without an explicit assignment |
| `tiers` | yes | Closed set: `low`, `medium`, `high`, `critical` (all required) |
| `systems` | no | Explicit system risk assignments (default `[]`) |

Tier fields:

| Field | Default | Meaning |
| :--- | :--- | :--- |
| `required_sections` | `[]` | Assurance sections that must be present and not `error` |
| `max_errors` | `0` | Maximum assurance errors allowed by the tier |
| `max_warnings` | `null` | Maximum assurance warnings allowed; `null` means unlimited |
| `max_warnings_by_code` | `{}` | Optional v2.2 scoped budget: diagnostic code (`D4-Gxxx`) to maximum warnings with that code in the report |
| `max_section_warnings` | `{}` | Optional v2.2 scoped budget: assurance section name to maximum warnings in that section |
| `max_snapshot_age_hours` | `null` | Maximum drift `collected_at` age in hours; `null` means no freshness requirement |

Allowed `required_sections` values are the assurance section names: `scan`,
`contracts`, `ewp`, `evidence`, `execution`, `drift`, `diff`, and `registry`.

System assignment fields: `id` (`SYS-*`, unique), `tier`
(`low`/`medium`/`high`/`critical`), and optional `owner`, `rationale`, and
`notes`. Unknown keys fail validation.

All four tier definitions are required so a policy is explicit about the risk
model. Tier objects may omit fields; defaults apply as shown above.

### Scoped warning budgets (v2.2)

The total `max_warnings` counts all assurance warnings together, which can let
a new warning in one category hide under known debt in another (data-platform
feedback: IaC-linkage warnings masking contract warnings). Scoped budgets cap
the same warnings independently:

- `max_warnings_by_code` — keys are governed diagnostic codes (`D4-Gxxx`); the
  value caps how many **warning findings with that code** the report may
  contain across all sections.
- `max_section_warnings` — keys are assurance section names; the value caps
  how many **warning findings that section** may contain.

Both are optional, additive, and never relax the total budget: a report must
satisfy `max_warnings`, every `max_warnings_by_code` entry, and every
`max_section_warnings` entry. Both keys may be empty; omitting them keeps
v2.0 behavior. Warnings remain in the assurance report; policy never hides
them.

## Commands

```bash
python3 tools/d4.py policy validate --policy d4.policy.yaml

python3 tools/d4.py policy validate --policy d4.policy.yaml --json

python3 tools/d4.py policy list --policy d4.policy.yaml --json

python3 tools/d4.py conformance \
  --policy d4.policy.yaml \
  --assurance assurance.json --system SYS-PAY \
  --now 2026-12-15T23:00:00Z --json
```

- `policy validate` loads the schema, checks `policy_version`, defaults,
  duplicate system assignments, and tier references. Exit `0` valid, `2`
  load/schema error (`D4-G120`).
- `policy list` emits tiers and explicit assignments in sorted order.
- `conformance` evaluates an assurance report against the resolved tier; see
  [conformance.md](conformance.md).

## System-level risk

v2.0 classifies systems (`SYS-*`) into tiers. It does not add component-level
risk fields to the sidecar; component and contract criticality can be expressed
through EWP scope, architecture ownership, and `applies_to` references. A
system without an explicit assignment resolves to `default_tier` with
`tier_source: "default"`.

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G120` | Policy schema, version, duplicate system assignment, or tier reference error |
| `D4-G121` | Required assurance section is missing or has status `error` |
| `D4-G122` | Assurance error budget exceeded or report status is `error` |
| `D4-G123` | Assurance warning budget exceeded |
| `D4-G124` | Snapshot freshness requirement not met or drift data missing/invalid |
| `D4-G125` | Conformance usage/input/report/mapping error |
| `D4-G126` | Scoped per-code warning budget exceeded (v2.2) |
| `D4-G127` | Scoped per-section warning budget exceeded (v2.2) |
| `D4-G128`–`D4-G139` | Reserved for policy and conformance refinements |

## Boundaries

A policy:

- is reviewed and versioned like any other governance artifact;
- applies existing assurance and drift evidence, not live collected data;
- does not suppress findings, change reports, or approve exceptions;
- does not run commands, agents, remediation, or hosted workflows;
- does not change the sidecar schema (`1.0`).
