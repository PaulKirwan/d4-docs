# Execution Requests (v1.6)

An execution request binds an agent profile, an EWP, actions, paths, approvals,
evidence, and recorded outcomes. `d4 execute check` is a pre-flight boundary
check; it never runs the commands.

**Related:** [Agent profiles](agents.md) · [EWP](ewp.md) ·
[Assurance](assure.md)

## File shape

```yaml
execution_version: "1.0"

requests:
  - id: RUN-PAY-API-01
    ewp: EWP-PAY-API-01
    agent: AGENT-PAY-BUILDER
    status: requested
    actions:
      - type: write
        paths:
          - examples/payment/src/router/engine.go
          - examples/payment/tests/test_api.py
        status: pending
      - type: run-tests
        command: python3 -m pytest examples/payment/tests -q
        status: pending
    approvals: []
    evidence: []
    notes: Pre-flight request for the idempotency change.
```

## Fields

| Field | Required | Meaning |
| :--- | :--- | :--- |
| `id` | yes | `RUN-<SLUG>-<NN>`; unique |
| `ewp` | yes | EWP ID |
| `agent` | yes | Agent profile ID |
| `status` | yes | `requested`, `approved`, `denied`, `in-progress`, `completed`, `aborted` |
| `actions` | yes | Action list |
| `approvals` | no | Scoped approvals |
| `evidence` | no | Evidence record IDs |
| `started_at` / `completed_at` | no | ISO 8601 timestamps |
| `notes` | no | Context |

An action has `type`, optional `paths`, optional `command`, `status`
(`pending`, `allowed`, `denied`, `done`, `failed`, `skipped`), and optional
`result`.

An approval has `id` (`APR-<SLUG>-<NN>`), `approver`, `status`
(`pending`, `approved`, `denied`), `scope` (action types), `created`, `expires`,
and optional `note`.

## Pre-flight check

```bash
python3 tools/d4.py execute check \
  --execution payment.execution.yaml \
  --agents d4.agents.yaml \
  --ewp payment.ewp.yaml \
  --evidence payment.evidence.yaml
```

The check enforces:

1. **EWP state:** `approved` or `in-progress` (a completed request may reference
   a completed EWP).
2. **Action permission:** allowed by both the agent profile and the EWP.
3. **Path permission:** each path allowed by both boundaries; deny wins.
4. **Approvals:** `deploy`, `delete`, and `network` require an approved,
   unexpired approval scoped to the action. Agent/EWP `required_for` can add
   more actions. The approver must be allowed by the profiles that declare
   approvers.
5. **Completion evidence:** a completed request should have a passing evidence
   record that references the EWP. With `--evidence`, a missing record is an
   error; without it, a warning.

Path globs are matched against repository-relative paths after stripping only
leading `./` segments. Dot-prefixed names such as `.github/workflows/d4.yml`
are preserved, so patterns like `.github/**` match hidden directories.

Exit codes: `0` pass, `1` findings, `2` usage/load error. `--strict` fails on
warnings. `--today` fixes the approval-expiry clock for deterministic tests.

## Validation

```bash
python3 tools/d4.py execute validate \
  --execution payment.execution.yaml \
  --agents d4.agents.yaml \
  --ewp payment.ewp.yaml
```

`validate` checks the schema, unique IDs, EWP/agent/evidence references, dates,
and approval expiry. It does not enforce the permission boundaries; use
`check` for that.

## Action provenance

The request records the planned actions and their status/result. The execution
wrapper updates the request after running the action:

- `allowed` / `denied` from the pre-flight check;
- `done` / `failed` with a result;
- `evidence` IDs for the proof records.

D4 does not execute the `command` field. It is description/audit data for the
wrapper.

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G095` | Execution file/schema/reference/date/approval error |
| `D4-G096` | EWP state does not permit the request |
| `D4-G097` | Action or path denied by the agent or EWP boundary |
| `D4-G098` | Required approval missing, expired, out of scope, or wrong approver |
| `D4-G099` | Completed request lacks passing evidence |

## Related lifecycle

The EWP must be approved before execution. Use
`d4 ewp transition` to move it through `approved` → `in-progress` →
`completed`; see [ewp.md](ewp.md#lifecycle-transitions).
