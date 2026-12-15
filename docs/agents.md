# Agent Profiles (v1.6)

An agent profile declares what an agent may read, write, run, or deploy, and
which approvals it needs. It is a separate `d4.agents.yaml` artifact; it does
not grant runtime access or replace an execution sandbox.

**Related:** [Execution requests](execution.md) · [EWP](ewp.md) ·
[Assurance](assure.md)

## File shape

```yaml
agents_version: "1.0"

agents:
  - id: AGENT-PAY-BUILDER
    name: Payment Platform Builder
    owner: payments-team
    capabilities: [read, write, run-tests, run-lint]
    repositories: [d4-docs]
    paths:
      allow:
        - examples/payment/src/**
        - examples/payment/tests/**
      deny:
        - "**/secrets/**"
    actions:
      allow: [read, write, run-tests, run-lint]
      deny: [deploy, delete, network]
    approvals:
      required_for: [deploy, delete]
      approvers: [architecture, security]
    model: any coding agent
    notes: Reference profile for the payment example.
```

## Fields

| Field | Required | Meaning |
| :--- | :--- | :--- |
| `id` | yes | `AGENT-<SLUG>`; unique in the file |
| `name` | yes | Human-readable name |
| `owner` | yes | Accountable team |
| `capabilities` | yes | Declared action capabilities |
| `repositories` | yes | Repositories the profile applies to |
| `paths.allow` / `paths.deny` | no | Glob patterns; deny wins |
| `actions.allow` / `actions.deny` | no | Actions; defaults to capabilities if `allow` is absent |
| `approvals.required_for` | no | Actions requiring approval |
| `approvals.approvers` | no | Allowed approver identities |
| `model` | no | Informational model/framework label |
| `notes` | no | Context |

Actions and capabilities use the closed set: `read`, `write`, `run-tests`,
`run-lint`, `deploy`, `delete`, `network`.

## Validation

```bash
python3 tools/d4.py agents validate --agents d4.agents.yaml
python3 tools/d4.py agents list --agents d4.agents.yaml --json
```

- Duplicate agent IDs fail.
- An allowed action must be in `capabilities` (`D4-G091`).
- An action cannot be both allowed and denied (`D4-G091`).
- `approvals.required_for` without `approvers` fails (`D4-G092`).
- Approval requirements for actions that are not allowed are warnings
  (`D4-G092`).

Exit codes: `0` pass, `1` findings, `2` usage/load error. `--strict` fails on
warnings.

## Boundary model

The agent profile is one of two permission boundaries. The other is the EWP.
An execution action must be allowed by **both**; a deny in either boundary
wins. See [execution.md](execution.md).

## Runtime boundary

Agent profiles are declarative. They do not:

- run commands or agents;
- inject secrets;
- enforce a network or filesystem sandbox;
- authenticate the agent or approver.

The execution wrapper must honor the `d4 execute check` result.
