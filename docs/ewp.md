# Engineering Work Packages (v1.4)

An Engineering Work Package (EWP) is a bounded, traceable unit of engineering
work. It connects an intent to the architecture elements, contracts, acceptance
criteria, evidence requirements, and declarative permissions that constrain the
change.

EWPs are a **separate versioned artifact** (`*.ewp.yaml`). They do not extend the
`.arch.yaml` sidecar, and the sidecar schema remains `1.0`.

**Related:** [Specification](specification.md) · [Contracts](contracts.md) ·
[Evidence](evidence.md) · [Diff](diff.md) · [Linter](linter.md)

## Why EWPs

An architecture model describes the system, but it does not tell an agent or a
human what bounded change is authorised. An EWP supplies that boundary:

- what problem is being solved;
- which architecture elements may change;
- which contracts must be honoured;
- what acceptance means;
- what evidence is required;
- what the worker may read, write, run, or deploy.

v1.4 validates EWPs. It does **not** assign work, schedule tasks, enforce
permissions, or execute agents; those are later releases.

## File shape

```yaml
ewp_version: "1.0"

packages:
  - id: EWP-PAY-API-01
    title: Harden payment authorization idempotency
    status: approved
    owner: payments-team
    created: 2026-12-13
    updated: 2026-12-13
    intent: |
      Make payment authorization idempotent across client retries and PSP
      timeouts, without changing the public API shape or expanding PCI scope.
    architecture:
      systems: [SYS-PAY]
      containers: [SYS-PAY.CNT-API, SYS-PAY.CNT-LEDGER]
      components: [SYS-PAY.CNT-API.CMP-ROUTER]
      relationships: [REL-API-LEDGER-01, REL-API-STRIPE-01]
    constraints:
      - No change to the public API shape.
    contracts:
      - CONTRACT-PAYMENTS-OPENAPI
    tasks:
      - id: T-01
        title: Add idempotency-key handling
        status: todo
        acceptance: Duplicate requests return the original result.
    acceptance_criteria:
      - id: AC-01
        text: Duplicate authorization requests are idempotent.
        verification: test
    evidence_requirements:
      - id: EVR-01
        type: test
        description: Unit and integration tests for duplicate requests.
        required: true
    permissions:
      enforcement: declarative   # declarative only in v1.4
      repositories: [d4-docs]
      paths:
        allow: ["src/**", "tests/**"]
        deny: ["**/secrets/**"]
      actions:
        allow: [read, write, run-tests]
        deny: [deploy, delete]
    plan_refs: [PROJ-1042]
```

## Fields

| Field | Required | Meaning |
| :--- | :--- | :--- |
| `id` | yes | `EWP-<SLUG>-<NN>`; unique in the file |
| `title` | yes | Short human-readable title |
| `status` | yes | `draft`, `approved`, `in-progress`, `completed`, `rejected` |
| `owner` | yes | Accountable team or role |
| `created` / `updated` | yes | ISO dates; `updated` should not precede `created` |
| `intent` | yes | The problem and the bounded outcome |
| `architecture` | yes | `systems`, `containers`, `components`, `relationships` lists |
| `constraints` | no | What must not change or be violated |
| `contracts` | no | `CONTRACT-*` IDs from [`d4.contracts.yaml`](contracts.md) |
| `tasks` | no | `T-NN` work items with status and acceptance |
| `acceptance_criteria` | conditional | `AC-NN` criteria with a verification type |
| `evidence_requirements` | conditional | `EVR-NN` required evidence |
| `permissions` | no | Declarative repositories, paths, and actions; `enforcement: declarative` |
| `plan_refs` | no | Tracker IDs or plan references |
| `rejection_reason` | conditional | Required when `status: rejected` |

## Lifecycle rules

- `draft` may have no architecture references, criteria, or evidence.
- `approved`, `in-progress`, and `completed` require at least one architecture
  reference, one acceptance criterion, and one evidence requirement.
- `completed` should have a passing evidence record that references the EWP.
  If `--evidence` is supplied, the record is required; otherwise the validator
  emits a warning.
- `rejected` requires `rejection_reason`.
- Task, criterion, and evidence-requirement IDs are unique within a package.
- An action cannot be both allowed and denied.

### Lifecycle transitions

An EWP can carry an optional `transitions` list. Each record has `from`, `to`,
`actor`, `at`, an optional `reason`, and an optional `approval`. The latest
transition must match the package `status`.

Allowed transitions:

| From | To |
| :--- | :--- |
| `draft` | `approved`, `rejected` |
| `approved` | `in-progress`, `rejected` |
| `in-progress` | `completed`, `rejected` |
| `completed` | — |
| `rejected` | — |

Use the transition command so the status and audit record stay in sync:

```bash
python3 tools/d4.py ewp transition \
  --ewp docs/planning/payment.ewp.yaml \
  --id EWP-PAY-API-01 \
  --to in-progress \
  --actor AGENT-PAY-BUILDER

python3 tools/d4.py ewp transition \
  --ewp docs/planning/payment.ewp.yaml \
  --id EWP-PAY-API-01 \
  --to completed \
  --actor AGENT-PAY-BUILDER \
  --evidence docs/planning/payment.evidence.yaml
```

- `rejected` requires `--reason`.
- `completed` requires `--evidence` with a passing record that references the
  EWP.
- The command rewrites the EWP file; YAML comments are not preserved.
- Execution requests require the EWP to be `approved` or `in-progress`; see
  [execution.md](execution.md).

## Commands

```bash
# Validate against one or more architecture sidecars
python3 tools/d4.py ewp validate \
  --ewp docs/planning/payment.ewp.yaml \
  --arch system.arch.yaml \
  --contracts d4.contracts.yaml

# Include evidence for completed packages
python3 tools/d4.py ewp validate \
  --ewp docs/planning/payment.ewp.yaml \
  --arch system.arch.yaml \
  --contracts d4.contracts.yaml \
  --evidence docs/planning/payment.evidence.yaml

# List packages
python3 tools/d4.py ewp list --ewp docs/planning/payment.ewp.yaml --json
```

Exit codes: `0` pass, `1` validation findings, `2` usage/configuration error.
Use `--strict` to fail on warnings.

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G001` | EWP file/schema/version error |
| `D4-G002` | Duplicate task, criterion, or evidence-requirement ID |
| `D4-G003` | Lifecycle requirement missing (criteria, evidence, architecture) |
| `D4-G004` | Architecture reference missing, wrong kind, or `--arch` not supplied |
| `D4-G005` | Contract reference missing or `--contracts` not supplied |
| `D4-G006` | Completed EWP has no passing evidence |
| `D4-G007` | Contract verification declared without a contract |
| `D4-G008` | Action both allowed and denied |
| `D4-G009` | Invalid or inconsistent dates |

## Relationship to later releases

- **v1.5** adds annotation-aware evidence scanning, contract adapters, and
  `d4 assure`.
- **v1.6** adds capability profiles, execution boundaries, work-package
  lifecycle enforcement, action provenance, and approvals.

Until then, the `permissions` block is a declaration of intent, not an
enforcement mechanism. Set `enforcement: declarative` to make that explicit to
agents reading the file. A worker MUST NOT treat `permissions` as a runtime
sandbox in v1.4.
