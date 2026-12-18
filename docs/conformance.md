# Operational Conformance (v2.0)

`d4 conformance` evaluates an existing assurance JSON report against a
[governance policy](policy.md) and the system's risk tier. It answers one
question deterministically: does this assurance evidence meet the tier's
required sections, error/warning budgets, and snapshot freshness rule?

D4 does not re-run the scan, contracts, EWP, evidence, execution, or drift
validators in this step. Run [`d4 assure`](assure.md) first; conformance
evaluates the resulting report.

**Related:** [Governance policy](policy.md) · [Governance overview](governance.md) ·
[Unified assurance](assure.md) · [Portfolio rollup](portfolio.md) ·
[Specification](specification.md)

## Command

```bash
python3 tools/d4.py conformance \
  --policy d4.policy.yaml \
  --assurance build/d4/assurance.json \
  --system SYS-PAY \
  --now 2026-12-15T23:00:00Z \
  --json
```

Options:

- `--policy <file>` — `d4.policy.yaml` (required);
- `--assurance <file>` — assurance JSON report (required);
- `--system <SYS-ID>` — system to evaluate; optional when a single provenance
  sidecar resolves the system;
- `--now <iso8601>` — fixed clock for snapshot freshness evaluation;
- `--json`, `--out <path>` — machine-readable output.

Exit codes: `0` conformant, `1` non-conformant, `2` usage/load/mapping error.

## Evaluation rules

For the resolved system, the policy selects either its explicit assignment or
`default_tier`:

1. **Required sections:** every `required_sections` entry must exist in the
   assurance report's `sections` and its `status` must not be `error`
   (`D4-G121`).
2. **Errors:** the assurance report's `summary.errors` must not exceed
   `max_errors`; a report status of `error` is also non-conformant
   (`D4-G122`).
3. **Warnings:** when `max_warnings` is not null, `summary.warnings` must not
   exceed it (`D4-G123`). When `max_warnings_by_code` has entries, the count
   of warning findings with each listed code across all sections must not
   exceed that entry (`D4-G126`). When `max_section_warnings` has entries,
   the count of warning findings in each listed section must not exceed that
   entry (`D4-G127`). Scoped budgets never relax the total budget. Warnings
   remain in the assurance report; policy does not hide them.
4. **Freshness:** when `max_snapshot_age_hours` is not null, the report's
   `drift` section must exist with a timezone-aware `collected_at`; its age
   relative to `--now` (or current UTC when omitted) must not exceed the
   threshold (`D4-G124`).

Policy violations are findings against the assurance report path with the
system ID as subject. They do not re-run or rewrite the assurance report.

## System resolution

If `--system` is omitted, conformance reads `provenance.sidecars` from the
assurance report (resolving relative sidecar paths against the report
directory) and uses the single `system.id` found there. If multiple systems are
present, the sidecar cannot be read, or no system is found, pass `--system`
explicitly; otherwise `D4-G125` fails with exit `2`.

## Report

```json
{
  "conformance_version": "1.0",
  "status": "conformant",
  "policy": "d4.policy.yaml",
  "system": {
    "id": "SYS-PAY",
    "tier": "high",
    "tier_source": "explicit"
  },
  "assurance": {
    "report": "assurance.json",
    "status": "pass",
    "summary": {
      "errors": 0,
      "warnings": 2,
      "checks": 6,
      "warnings_by_code": {"D4-G054": 2},
      "warnings_by_section": {"scan": 2}
    }
  },
  "requirements": {
    "required_sections": [
      "contracts", "drift", "evidence", "ewp", "execution", "scan"
    ],
    "max_errors": 0,
    "max_warnings": 5,
    "max_warnings_by_code": {"D4-G054": 2},
    "max_section_warnings": {"contracts": 2},
    "max_snapshot_age_hours": 24.0
  },
  "findings": [],
  "summary": {"errors": 0, "warnings": 0}
}
```

- `status` is `conformant` or `non-conformant`.
- Findings are deterministic for the supplied report, policy, and `--now`.
- `--out` writes the report; `--json` prints it.
- The report is an evaluation record; it does not replace the assurance report
  or policy.

## CI pattern

```bash
python3 tools/d4.py assure \
  --arch system.arch.yaml \
  --src src --tests tests --iac iac \
  --contracts d4.contracts.yaml \
  --ewp docs/planning/payment.ewp.yaml \
  --evidence docs/planning/payment.evidence.yaml \
  --agents d4.agents.yaml \
  --execution docs/planning/payment.execution.yaml \
  --snapshot runtime.yaml --max-age-hours 24 \
  --json --out build/d4/assurance.json

python3 tools/d4.py conformance \
  --policy d4.policy.yaml \
  --assurance build/d4/assurance.json \
  --system SYS-PAY --now 2026-12-15T23:00:00Z \
  --json --out build/d4/conformance.json

python3 tools/d4.py portfolio \
  --registry d4.registry.yaml \
  --assurance build/d4/assurance.json \
  --runtime runtime.yaml \
  --policy d4.policy.yaml \
  --now 2026-12-15T23:00:00Z \
  --json --out build/d4/portfolio.json
```

Publish the reports as CI artifacts. `d4 portfolio --policy` annotates each
system with risk tier and conformance and marks non-conformant systems
`critical`; see [portfolio.md](portfolio.md).

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G120` | Policy schema, version, duplicate assignment, or tier error |
| `D4-G121` | Required assurance section missing or status `error` |
| `D4-G122` | Assurance error budget exceeded or report status `error` |
| `D4-G123` | Assurance warning budget exceeded |
| `D4-G124` | Snapshot freshness requirement unmet or drift data missing/invalid |
| `D4-G125` | Conformance usage, report input, system mapping, or `--now` error |
| `D4-G126` | Scoped per-code warning budget exceeded |
| `D4-G127` | Scoped per-section warning budget exceeded |

## Boundaries

- `d4 conformance` reads a policy and an assurance report; it never re-runs
  validators or modifies either file.
- Policy tiers are system-level in v2.0.
- D4 does not collect live data, host dashboards, remediate drift, approve
  exceptions, or run agents/remediation in response to non-conformance.
- Code and owner follow-up remain human or CI responsibilities.
