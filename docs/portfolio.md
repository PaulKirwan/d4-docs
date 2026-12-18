# Portfolio Rollup (v1.7; risk policy v2.0)

`d4 portfolio` rolls a registry, assurance reports, and runtime snapshots into
one attention-oriented view. It aggregates existing statuses and drift findings
so teams can see which systems are `ok`, need `warning` attention, are
`critical`, or are `unassured`. With `--policy` (v2.0), it also annotates each
system with risk tier and operational conformance.

**Related:** [Runtime snapshots](runtime.md) · [Drift detection](drift.md) ·
[Unified assurance](assure.md) · [Registry verification](registry-verify.md) ·
[Governance policy](policy.md) · [Conformance](conformance.md) ·
[Governance overview](governance.md) · [Specification](specification.md)

## Command

```bash
python3 tools/d4.py portfolio \
  --registry d4.registry.yaml \
  --assurance reports/payment.assurance.json \
  --runtime reports/payment.runtime.yaml \
  --json
```

Options:

- `--registry <file>` — `d4.registry.yaml` mapping system IDs to sidecars;
- `--assurance <file>` — assurance JSON report; repeat per reported system;
- `--runtime <file>` — runtime snapshot; repeat per system;
- `--max-age-hours <hours>` — staleness threshold for drift (default `24`);
- `--now <iso8601>` — fixed clock for deterministic staleness;
- `--policy <file>` — optional `d4.policy.yaml` adding risk tier and
  conformance annotation per system (v2.0);
- `--json`, `--out <path>` — machine-readable output.

Exit codes: `0` all systems `ok`, `1` attention required (any non-`ok` system),
`2` usage/configuration/mapping/load error.

## Inputs and mapping

- **Registry:** the system list comes from `d4.registry.yaml`; every registered
  system appears in the report, even when no assurance report or snapshot was
  supplied.
- **Assurance reports:** a report maps to systems through
  `provenance.sidecars[].path`. Sidecar paths are resolved relative to the report
  when not absolute. A report that references a sidecar not in the registry, or
  two reports for the same system, fails with `D4-G114`.
- **Runtime snapshots:** a snapshot maps through its top-level `system` field. If
  absent, a single unambiguous `SYS-*` prefix from component IDs is used; an
  ambiguous prefix set fails and must be fixed by setting `system`. The mapped
  system must be registered, and duplicate snapshots for one system fail.
- Drift for a supplied snapshot is computed with the shared
  [drift comparator](drift.md) against that system's registered sidecar. The
  portfolio does not re-run the scan, contracts, EWP, evidence, or execution
  validators; run `d4 assure` first and pass its report.

## Attention levels

| Level | Rule |
| :--- | :--- |
| `unassured` | No assurance report was supplied for the registered system |
| `critical` | Assurance report status is `error`, assurance summary has errors, or drift findings include errors |
| `warning` | Assurance status is `findings`, assurance summary has warnings, or drift findings have warnings |
| `ok` | Assurance passed with no errors/warnings and no drift findings (or no snapshot supplied) |

Missing assurance is `unassured` even if a snapshot is supplied; the drift
findings are still included in the system entry.

## Risk policy integration (v2.0)

With `--policy d4.policy.yaml`, portfolio evaluates each registered system's
assurance report using the shared [conformance](conformance.md) evaluator:

- top-level `policy` records `path` and `default_tier`;
- each system gains `risk` (`tier`, `source` = `explicit`/`default`) and
  `conformance` (`status` = `conformant`/`non-conformant`/`unassured`,
  `summary`, `findings`);
- conformance findings include the v2.2 scoped-budget diagnostics
  (`D4-G126` per code, `D4-G127` per section) when a tier configures
  `max_warnings_by_code`/`max_section_warnings`;
- a `non-conformant` system becomes attention `critical` (even if its base
  attention was `warning` or `ok`);
- a system without an assurance report stays `unassured` with conformance
  status `unassured`;
- `summary` gains `conformant` and `non_conformant` counts;
- `portfolio_version` remains `"1.0"` and **without `--policy` the report is
  unchanged**.

```json
{
  "policy": {"path": "d4.policy.yaml", "default_tier": "low"},
  "systems": [
    {
      "id": "SYS-PAY",
      "attention": "ok",
      "risk": {"tier": "high", "source": "explicit"},
      "conformance": {
        "status": "conformant",
        "summary": {"errors": 0, "warnings": 0},
        "findings": []
      }
    }
  ],
  "summary": {"systems": 1, "ok": 1, "conformant": 1, "non_conformant": 0}
}
```

The conformance findings retain `D4-G121`–`D4-G124`; invalid policy or
conformance mapping errors surface policy `D4-G120` or portfolio `D4-G114`.
Full conformance detail (requirements, policy resolution, assurance summary) is
available from `d4 conformance`.

## Report

```json
{
  "portfolio_version": "1.0",
  "status": "ok",
  "registry": "d4.registry.yaml",
  "max_age_hours": 24.0,
  "systems": [
    {
      "id": "SYS-PAY",
      "sidecar": "examples/payment/system.arch.yaml",
      "version": "1.0.0",
      "assurance": {
        "report": "reports/payment.assurance.json",
        "status": "pass",
        "summary": {"errors": 0, "warnings": 0, "checks": 7}
      },
      "drift": {
        "snapshot": "reports/payment.runtime.yaml",
        "environment": "production",
        "collected_at": "2026-12-15T12:00:00Z",
        "status": "ok",
        "summary": {"errors": 0, "warnings": 0},
        "findings": []
      },
      "attention": "ok"
    }
  ],
  "summary": {
    "systems": 1,
    "ok": 1,
    "warning": 0,
    "critical": 0,
    "unassured": 0,
    "assurance_reports": 1,
    "runtime_snapshots": 1,
    "with_drift": 0,
    "drift_findings": 0
  }
}
```

- Systems are emitted in sorted system-ID order.
- `status` is `ok` when every system is `ok`, otherwise `attention`.
- `--now` fixes the staleness clock; the JSON report is otherwise deterministic.

## CI pattern

```bash
python3 tools/d4.py assure \
  --arch system.arch.yaml \
  --snapshot runtime.yaml --max-age-hours 24 \
  --json --out reports/payment.assurance.json

python3 tools/d4.py portfolio \
  --registry d4.registry.yaml \
  --assurance reports/payment.assurance.json \
  --runtime runtime.yaml \
  --policy d4.policy.yaml \
  --json --out portfolio.json
```

Publish `portfolio.json` as a governance artifact. D4 does not host dashboards
or run remediation; external tooling can consume the report.

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G114` | Portfolio configuration, mapping, or load error |
| `D4-G100` | Runtime snapshot schema/load error while loading a portfolio snapshot |
| `D4-G000` | Architecture sidecar load error while computing snapshot drift |
| `D4-G120` | Governance policy schema/load/assignment error (`--policy`) |
| `D4-G121`–`D4-G124` | Conformance findings surfaced per system (`--policy`) |
