# Plan: D4 v1.6 — Governed Agent Execution

**Plan ID:** PLAN-D4-007
**Status:** in-progress — implementation and pilot complete; release pending
**Author:** Architecture
**Date:** 2026-12-15
**Parent:** [`plan-v1.5.md`](plan-v1.5.md) · [v1.5.1 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v1.5.1)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v1.6.md`](tasks-v1.6.md)
**Decisions:** DEC-D4-056–062
**Inputs:**
[`Strategic Horizons`](2026-12-13/D4_Strategic_Horizons_Agentic_Engineering.md) ·
[`v1.5 pilot`](pilot-data-platform-v1.5.md) ·
[`v1.5.1 evidence`](pilot-data-platform-v1.5.1.md)

---

## 1. Why v1.6

v1.4 defined governed intent; v1.5 verified the implementation trail. v1.6
governs **how an agent is allowed to act** on that intent:

- which agent capabilities and paths are permitted;
- which EWP is being executed and in what lifecycle state;
- which actions require approval;
- what action and approval provenance is recorded.

This is a declarative execution model and pre-flight validator. D4 still does
not run agents, manage models, or enforce a runtime sandbox.

## 2. Roadmap position

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v1.6** | **Governed Agent Execution** | Agent profiles, execution requests, pre-flight checks, approvals, EWP lifecycle transitions, action provenance |
| **v1.7 / v2.0** | **Continuous Assurance** | Runtime evidence, drift detection, portfolio governance |

## 3. Objective

- An agent profile declares capabilities, repositories, paths, actions, and
  required approvals.
- An execution request binds an agent, an EWP, allowed actions/paths, approvals,
  and recorded outcomes.
- `d4 execute check` fails when the EWP state, agent boundary, EWP boundary, or
  approvals do not permit the requested action.
- EWP lifecycle transitions are explicit, validated, and auditable.
- `d4 assure` can include the execution section.
- The sidecar and existing v1.4/v1.5 artifacts remain compatible.

## 4. Scope

### In scope

- `d4.agents.yaml` and `schema/d4-agents.schema.json`.
- `*.execution.yaml` and `schema/d4-execution.schema.json`.
- `d4 agents validate` / `d4 agents list`.
- `d4 execute validate` / `d4 execute check`.
- Approval records embedded in execution requests (scope, approver, status,
  expiry).
- EWP lifecycle transitions with an audit trail.
- `d4 assure --agents --execution`.
- Action provenance fields in execution requests.
- Payment examples, data-platform pilot, docs, tests, release.

### Out of scope

- Running commands or agents.
- Runtime sandboxing, secret injection, or network policy.
- Model/prompt management and agent framework integrations.
- Hosted approval workflows; approvals are declarative records.
- Continuous runtime assurance and drift detection.

## 5. Phases

### Phase 1 — Agent profiles (High) — **done**

**Changes:**

- Add `schema/d4-agents.schema.json` and `tools/d4_agents.py`.
- Agent fields: `id`, `name`, `owner`, `capabilities`, `repositories`,
  `paths.allow/deny`, `actions.allow/deny`, `approvals.required_for`,
  `approvers`, `model` (optional, informational).
- Validate unique IDs, closed action/capability enums, path patterns, and
  approver lists.
- `d4 agents validate` / `d4 agents list`.

**Verification:** the payment agent profile validates; duplicate IDs, unknown
actions, and empty capabilities fail.

### Phase 2 — Execution requests and approvals (High) — **done**

**Changes:**

- Add `schema/d4-execution.schema.json` and `tools/d4_execute.py`.
- Request fields: `id`, `ewp`, `agent`, `status`, `actions` (type, paths,
  command, status, result), `approvals`, `evidence`, `started_at`,
  `completed_at`, `notes`.
- Approval fields: `id`, `approver`, `status`, `scope`, `created`, `expires`,
  `note`.
- `d4 execute validate` checks schema, references, and dates.
- `d4 execute check` checks the pre-flight boundary.

**Verification:** a valid request passes; unknown EWP/agent, expired approval,
and disallowed paths fail.

### Phase 3 — Pre-flight boundary checks (High) — **done**

**Changes:**

- `d4 execute check` loads the EWP, agent profile, execution request, and
  optional evidence/contracts.
- Require the EWP to be `approved` or `in-progress`.
- Require every requested action/path to be allowed by **both** the agent and
  the EWP permissions.
- Require approvals for high-impact actions (`deploy`, `delete`, `network`) or
  any action listed in the agent/EWP approval requirements.
- Require a passing evidence record for completed requests when evidence is
  supplied.
- Emit `D4-G090`–`D4-G099` findings.

**Verification:** allowed write/test passes; deploy without approval fails;
path outside both boundaries fails; completed without evidence warns/fails.

### Phase 4 — EWP lifecycle transitions (High) — **done**

**Changes:**

- Add optional `transitions` to the EWP schema:
  `{from, to, actor, at, reason, approval}`.
- Add `d4 ewp transition --ewp ... --id ... --to ... --actor ... [--reason]`.
- Enforce valid transitions:
  - `draft` → `approved` / `rejected`
  - `approved` → `in-progress` / `rejected`
  - `in-progress` → `completed` / `rejected`
- `rejected` requires a reason; `completed` requires passing evidence when
  supplied.
- `d4 ewp validate` checks transition consistency (latest `to` matches status).

**Verification:** valid transitions update the EWP and append an audit record;
invalid transitions fail; completed without evidence fails.

### Phase 5 — Assurance integration (Medium) — **done**

**Changes:**

- Add `--agents` and `--execution` to `d4 assure`.
- Add an `execution` section that runs `d4 execute check`.
- Report the EWP state, agent, requested actions, approvals, and findings.
- Keep the report schema `assurance_version: "1.0"` (additive section).

**Verification:** a clean execution passes; a denied execution fails the
assurance report; existing sections are unchanged.

### Phase 6 — Docs, examples, pilot, release (Medium) — **pilot done; release pending**

**Changes:**

- Add `docs/agents.md` and `docs/execution.md`; update `docs/ewp.md`,
  `docs/assure.md`, `docs/quick-reference.md`, and the skill.
- Add payment examples: `d4.agents.yaml`, `payment.execution.yaml`.
- Add templates for agent profiles and execution requests.
- Run the data-platform EWP/agent/execution pilot.
- Update the spec, migration notes, changelog, manifest, and gate.
- Tag and release `v1.6.0`.

**Verification:** full gate and tag CI green; pilot evidence recorded.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | v1.6 scope = Governed Agent Execution; no runtime | accepted — DEC-D4-056 |
| D2 | Agent profiles are a separate `d4.agents.yaml` | accepted — DEC-D4-057 |
| D3 | Execution requests are separate `*.execution.yaml` with embedded approvals | accepted — DEC-D4-058 |
| D4 | `d4 execute check` is pre-flight only; it never runs commands | accepted — DEC-D4-059 |
| D5 | EWP transitions are enforced and audited | accepted — DEC-D4-060 |
| D6 | Effective permission is the intersection of agent and EWP boundaries | accepted — DEC-D4-061 |
| D7 | High-impact actions require scoped, expiring approvals | accepted — DEC-D4-062 |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Model becomes an agent runtime | M | H | Pre-flight only; no command execution |
| Permission intersection is confusing | M | H | Explain agent vs EWP vs effective permissions |
| Approval records are self-asserted | M | H | Require approver identity, scope, expiry; audit in report |
| EWP transition rewrites YAML | M | M | Document comment loss; keep schema additive |
| Execution schema grows into orchestration | M | H | Limit to actions, paths, approvals, provenance |
| Scope creep into model/prompt management | M | H | `model` is informational only |

## 8. Definition of done

- Agent profiles validate and are referenced by execution requests.
- Execution requests validate and pre-flight checks enforce EWP/agent/path/action
  boundaries.
- Approvals are scoped, expiring, and required for high-impact actions.
- EWP transitions are validated and audited.
- `d4 assure` includes the execution section.
- Payment and data-platform pilots are recorded.
- Docs, skill, quick reference, spec, and migration notes are updated.
- Full gate and tag CI pass.
- `v1.6.0` is tagged and released.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
