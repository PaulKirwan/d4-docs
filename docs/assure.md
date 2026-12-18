# Unified Assurance (`d4 assure`) (v1.5; drift section v1.7)

`d4 assure` runs the requested D4 validators and emits one deterministic report
with provenance. It is a thin orchestrator: each section calls the shared
loader or validator rather than duplicating its logic.

**Related:** [Specification](specification.md) · [Scan](scan.md) ·
[Contracts](contracts.md) · [Evidence](evidence.md) · [Diff](diff.md) ·
[Registry verification](registry-verify.md) · [Runtime snapshots](runtime.md) ·
[Drift](drift.md) · [Portfolio](portfolio.md) · [Governance policy](policy.md) ·
[Conformance](conformance.md) · [Governance overview](governance.md)

## Sections

| Section | Runs when | What it checks |
| :--- | :--- | :--- |
| `scan` | `--src`, `--tests`, or `--iac` is supplied | Declared-vs-annotated coverage, missing/ghost IDs, code refs, IaC linkage |
| `contracts` | `--contracts` | Reference integrity + content parse/basic validation |
| `ewp` | `--ewp` | EWP lifecycle, architecture/contract references, evidence |
| `evidence` | `--evidence` | Record subjects, provenance, artifacts, hashes |
| `execution` | `--execution`, `--agents`, `--ewp` | EWP state, agent/EWP permission intersection, approvals, completion evidence |
| `drift` | `--snapshot` | Declared-vs-observed runtime drift and snapshot staleness (v1.7) |
| `diff` | `--before` and `--arch` | Semantic sidecar changes (informational) |
| `registry` | `--registry` | Cross-system identity and references |

A section is omitted when its inputs are not supplied. An input that cannot be
loaded becomes an `error` section and exit code `2`.

## Command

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
  --json
```

```bash
python3 tools/d4.py assure \
  --arch system.arch.yaml \
  --before /tmp/base/system.arch.yaml \
  --registry d4.registry.yaml \
  --exceptions docs/planning/exceptions.yaml \
  --out assurance.json
```

Exit codes: `0` pass, `1` findings, `2` usage/load error. `--strict` fails on
warnings.

## Runtime drift section (v1.7)

`--snapshot <file>` loads a runtime snapshot and adds a `drift` section using
the shared [drift comparator](drift.md) against the loaded architecture and
optional `--contracts` index. `--snapshot-now <iso8601>` fixes the staleness
clock and `--max-age-hours` sets the threshold (default `24`).

The section is additive; `assurance_version` remains `"1.0"` and existing
sections are unchanged. It carries `snapshot`, `environment`, `collected_at`,
`components`, `dependencies`, `contracts`, `status`, `summary`, and `findings`.
Drift errors or stale-snapshot warnings make the section `findings`; existing
exception filtering applies to drift findings like any other section.

## Report

```json
{
  "assurance_version": "1.0",
  "status": "pass",
  "tool": "d4-assure",
  "tool_version": "2.1.0",
  "generated_at": "2026-12-14T00:00:00Z",
  "sections": {
    "scan": {"status": "ok", "summary": {"errors": 0, "warnings": 2}, ...},
    "contracts": {"status": "ok", "summary": {"errors": 0, "warnings": 0}, ...},
    "ewp": {"status": "ok", "summary": {"errors": 0, "warnings": 0}, ...},
    "evidence": {"status": "ok", "summary": {"errors": 0, "warnings": 0}, ...}
  },
  "summary": {"checks": 4, "errors": 0, "warnings": 2},
  "provenance": {
    "sidecars": [{"path": "system.arch.yaml", "sha256": "..."}]
  }
}
```

- `status` is `pass`, `findings`, or `error`.
- Only `generated_at` and external command outputs vary between runs; the
  section structure and ordering are stable.
- `--out` writes the report; `--json` prints it.

## Exceptions

`--exceptions <file>` loads a separate `*.exceptions.yaml` and moves matching
findings into an `exceptions` section. Expired exceptions do not suppress
findings and are reported as `D4-G081` errors.

```yaml
exceptions_version: "1.0"
exceptions:
  - id: EXC-PAY-01
    finding: D4-G052
    subject: SYS-PAY.CNT-API.CMP-ROUTER
    owner: payments-team
    reason: The router source path is illustrative in the reference fixture.
    created: 2026-12-14
    expires: 2027-01-14
    approved_by: architecture
```

Use `d4 exceptions validate --exceptions <file>` in CI. Exceptions are
time-bounded and auditable; they never modify the model or evidence.

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G060` | Assure usage/input error |
| `D4-G061`–`D4-G069` | Reserved for orchestration refinements |
| `D4-G080` | Exception file/schema/duplicate error |
| `D4-G081` | Exception expired or date-invalid |

Section findings retain their own `D4-L*`, `D4-G*`, or contract codes,
including runtime/drift/portfolio codes `D4-G100`–`D4-G114` for the drift
section (see [runtime.md](runtime.md), [drift.md](drift.md), and
[portfolio.md](portfolio.md)).

## Operational conformance (v2.0)

The assurance JSON report is the input to
[`d4 conformance`](conformance.md) and `d4 portfolio --policy`. A governance
policy can require this report to include sections such as `scan`, `contracts`,
`ewp`, `evidence`, `execution`, and `drift`, enforce error/warning budgets, and
limit snapshot age. `d4 assure` itself is unchanged and remains
`assurance_version: "1.0"`; conformance evaluates the emitted report against
the policy.

## CI pattern

```bash
python3 tools/d4.py assure \
  --arch system.arch.yaml \
  --src src --tests tests --iac iac \
  --contracts d4.contracts.yaml \
  --ewp docs/planning/payment.ewp.yaml \
  --evidence docs/planning/payment.evidence.yaml \
  --exceptions docs/planning/exceptions.yaml \
  --json --out assurance.json
```

Publish `assurance.json` as the CI artifact. The report is the review record;
individual validators remain available for focused runs.
