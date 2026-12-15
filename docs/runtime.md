# Runtime Snapshots (v1.7)

A runtime snapshot is a point-in-time observation produced by an external
collector and ingested by D4. D4 validates the snapshot schema, timestamps, and
optional architecture/contract references; it does not query Kubernetes, cloud
APIs, metrics stores, or running services.

**Related:** [Drift detection](drift.md) · [Portfolio rollup](portfolio.md) ·
[Assurance](assure.md) · [Specification](specification.md)

## File shape

```yaml
runtime_version: "1.0"
system: SYS-PAY
environment: production
collected_at: "2026-12-15T12:00:00Z"
source:
  tool: example-collector
  version: "0.1.0"
  notes: Point-in-time service inventory.

components:
  - id: SYS-PAY.CNT-API
    name: Payment Gateway API
    version: "1.8.0"
    instances: 3
    status: running
    technology: Go
    observed_at: "2026-12-15T11:59:00Z"
    attributes:
      region: eu-west-1
  - id: SYS-PAY.CNT-API.CMP-ROUTER
    name: Smart Payment Router
    version: "1.8.0"
    instances: 3
    status: running
    technology: Go

dependencies:
  - source: SYS-PAY.CNT-API.CMP-ROUTER
    target: SYS-PAY.CNT-LEDGER
    protocol: SQL / TLS 1.3
    observed_at: "2026-12-15T11:59:00Z"

contracts:
  - id: CONTRACT-PAYMENTS-OPENAPI
    version: "1.2.0"
    observed_at: "2026-12-15T11:59:00Z"
```

The reference snapshot for the payment example is
[`examples/payment/runtime.yaml`](../examples/payment/runtime.yaml); start a new
artifact from
[`templates/documents/runtime-snapshot-template.yaml`](../templates/documents/runtime-snapshot-template.yaml).

## Fields

| Field | Required | Meaning |
| :--- | :--- | :--- |
| `runtime_version` | yes | Schema major/minor; `1.0` is current |
| `environment` | yes | Environment scope for the observation (for example `production`) |
| `collected_at` | yes | Timezone-aware ISO 8601 collection timestamp |
| `source.tool` | yes | Collector name; optional `version` and `notes` (`notes` can record collector mode or why a field such as `technology` was omitted) |
| `system` | no | `SYS-*` identity; used to map the snapshot to a registry system |
| `components` | no | Observed containers and components |
| `dependencies` | no | Observed directed runtime edges |
| `contracts` | no | Observed contract IDs and versions |

Component fields: `id` (declared `CNT`/`CMP`), `status` (`running`, `degraded`,
`stopped`, `unknown`), optional `name`, `version`, `instances` (non-negative),
`observed_at`, `technology`, and string `attributes`.

Dependency fields: `source`, `target` (declared node IDs), optional `protocol`
and `observed_at`.

Contract fields: `id` (`CONTRACT-*`), `version`, optional `observed_at`.

Unknown keys fail validation. Duplicate component IDs, duplicate contract IDs,
unknown schema version majors, and malformed snapshots fail with `D4-G100`.

## Commands

```bash
python3 tools/d4.py runtime validate \
  --runtime runtime.yaml \
  --arch system.arch.yaml \
  --contracts d4.contracts.yaml

python3 tools/d4.py runtime list --runtime runtime.yaml --json

python3 tools/d4.py drift \
  --runtime runtime.yaml --arch system.arch.yaml \
  --contracts d4.contracts.yaml --json
```

`runtime validate` checks schema, unique IDs, timestamp format/timezone, optional
architecture references, and optional contract-index references. `--arch` makes
undeclared components or dependency endpoints `D4-G101`; `--contracts` makes
unindexed contracts `D4-G102`. `--max-age-hours` with `--now` reports staleness
(`D4-G104`). `--strict` fails on warnings.

Exit codes: `0` pass, `1` findings, `2` usage/load error. JSON output is stable.

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G100` | Runtime snapshot schema, version, duplicate ID, or load error |
| `D4-G101` | Runtime component/dependency reference or consistency finding |
| `D4-G102` | Runtime contract is not in the contract index |
| `D4-G103` | Invalid or future timestamp (timestamps require a timezone offset) |
| `D4-G104` | Stale snapshot relative to `--max-age-hours` |

Drift comparison uses additional `D4-G105`–`D4-G112` codes documented in
[drift.md](drift.md).

## Boundary

D4 ingests snapshots; it does not:

- collect live runtime data, query cloud/Kubernetes APIs, or store metrics/logs;
- run collectors, daemons, or remediation actions;
- treat the snapshot as a source-of-truth architecture model;
- edit the snapshot or sidecar.

Snapshot freshness depends on external collection cadence. Partial snapshots
should be scoped by environment and are expected to report missing components
until collection covers the declared active architecture.
