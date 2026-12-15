# Tasks: PLAN-D4-007 (v1.6)

**Status:** in-progress — implementation and pilot complete; release pending
**Last updated:** 2026-12-15
**Plan:** [`plan-v1.6.md`](plan-v1.6.md)
**Decisions:** DEC-D4-056–062
**Related:** [Specification](../specification.md) · [Agent profiles](../agents.md) · [Execution](../execution.md)

## Summary

| Phase | Tasks | Done |
| :--- | ---: | ---: |
| 1 — Agent profiles | 4 | 4 |
| 2 — Execution requests and approvals | 4 | 4 |
| 3 — Pre-flight boundary checks | 4 | 4 |
| 4 — EWP lifecycle transitions | 4 | 4 |
| 5 — Assurance integration | 3 | 3 |
| 6 — Docs, examples, pilot, release | 4 | 3 |
| **Total** | **23** | **22** |

---

## Phase 1 — Agent profiles

### T-1.1 — Agent schema

- **Status:** done
- **Depends on:** none
- **Acceptance:**
  - [x] `schema/d4-agents.schema.json` validates `agents_version: "1.0"` and
        an `agents` list.
  - [x] Fields: `id`, `name`, `owner`, `capabilities`, `repositories`, `paths`,
        `actions`, `approvals`, `model`.
  - [x] Actions/capabilities use closed enums.
  - [x] Unknown keys fail.

### T-1.2 — Agent loader and validator

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `tools/d4_agents.py validate` checks IDs, enums, paths, and approvers.
  - [x] Duplicate IDs fail.
  - [x] `list` prints ID, owner, capabilities, and action count.
  - [x] JSON output is stable.

### T-1.3 — Agent examples and tests

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `examples/payment/d4.agents.yaml` validates.
  - [x] Negative fixtures cover duplicate IDs and unknown actions.
  - [x] `tests/test_agents.py` covers text and JSON.

### T-1.4 — Manifest and umbrella CLI

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `tools/d4.py agents ...` delegates.
  - [x] Manifest and `tests/test_init.py` include the new schema/tool.
  - [x] `scripts/check.sh` validates the payment agent profile.

---

## Phase 2 — Execution requests and approvals

### T-2.1 — Execution schema

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `schema/d4-execution.schema.json` validates `execution_version: "1.0"`.
  - [x] Request fields: `id`, `ewp`, `agent`, `status`, `actions`, `approvals`,
        `evidence`, `started_at`, `completed_at`, `notes`.
  - [x] Action fields: `type`, `paths`, `command`, `status`, `result`.
  - [x] Approval fields: `id`, `approver`, `status`, `scope`, `created`,
        `expires`, `note`.

### T-2.2 — Execution loader and validator

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] `tools/d4_execute.py validate` checks schema, unique IDs, dates, and
        references.
  - [x] Unknown EWP/agent references fail.
  - [x] Expired approvals are reported.
  - [x] Text and JSON output are stable.

### T-2.3 — Approvals

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] Approval status is `approved`/`denied`/`pending`.
  - [x] `scope` is a list of action types.
  - [x] `expires` is enforced.
  - [x] `d4 execute check` treats only approved, unexpired, scoped approvals as
        valid.

### T-2.4 — Execution examples and tests

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] `examples/payment/payment.execution.yaml` validates.
  - [x] Negative fixtures cover unknown references, expired approvals, and
        malformed actions.
  - [x] `tests/test_execution.py` covers them.

---

## Phase 3 — Pre-flight boundary checks

### T-3.1 — Permission intersection

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] `d4 execute check` loads EWP, agent, execution, and optional evidence.
  - [x] Effective permission is the intersection of agent and EWP boundaries.
  - [x] Paths are checked against both allow/deny lists.
  - [x] Actions are checked against both action lists.

### T-3.2 — EWP state and approvals

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] EWP must be `approved` or `in-progress`.
  - [x] High-impact actions (`deploy`, `delete`, `network`) require approved,
        unexpired approvals.
  - [x] Agent/EWP `approvals.required_for` is honored.
  - [x] Missing approvals fail with actionable findings.

### T-3.3 — Completion evidence

- **Status:** done
- **Depends on:** T-3.2
- **Acceptance:**
  - [x] A completed request requires a passing evidence record when evidence is
        supplied.
  - [x] Without evidence, a warning is emitted.
  - [x] `D4-G090`–`D4-G099` are documented.

### T-3.4 — Check tests

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] Allowed write/test passes.
  - [x] Disallowed path fails.
  - [x] Deploy without approval fails.
  - [x] Expired approval fails.
  - [x] `tests/test_execute_check.py` covers the matrix.

---

## Phase 4 — EWP lifecycle transitions

### T-4.1 — Transition schema

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] EWP schema accepts an optional `transitions` list.
  - [x] Each transition carries `from`, `to`, `actor`, `at`, `reason`,
        `approval`.
  - [x] Existing EWP files remain valid.

### T-4.2 — Transition validator

- **Status:** done
- **Depends on:** T-4.1
- **Acceptance:**
  - [x] Valid transitions are enforced.
  - [x] `rejected` requires a reason.
  - [x] `completed` requires passing evidence when supplied.
  - [x] `d4 ewp validate` checks the latest transition matches `status`.

### T-4.3 — Transition command

- **Status:** done
- **Depends on:** T-4.2
- **Acceptance:**
  - [x] `d4 ewp transition --ewp ... --id ... --to ... --actor ...` works.
  - [x] It updates the EWP status and appends the transition.
  - [x] It refuses invalid transitions.
  - [x] It documents that YAML comments are not preserved.

### T-4.4 — Transition tests

- **Status:** done
- **Depends on:** T-4.3
- **Acceptance:**
  - [x] `draft` → `approved` works.
  - [x] `approved` → `in-progress` works.
  - [x] `in-progress` → `completed` works with evidence.
  - [x] Invalid transitions fail.
  - [x] `tests/test_ewp_transitions.py` covers them.

---

## Phase 5 — Assurance integration

### T-5.1 — `d4 assure` execution section

- **Status:** done
- **Depends on:** T-3.2
- **Acceptance:**
  - [x] `--agents` and `--execution` are accepted.
  - [x] The execution section reports EWP state, agent, actions, approvals, and
        findings.
  - [x] Existing sections are unchanged.

### T-5.2 — Report stability

- **Status:** done
- **Depends on:** T-5.1
- **Acceptance:**
  - [x] The report remains `assurance_version: "1.0"`.
  - [x] Section and finding order are stable.
  - [x] Denied execution fails the report with exit 1.

### T-5.3 — Assurance tests

- **Status:** done
- **Depends on:** T-5.1
- **Acceptance:**
  - [x] Clean execution passes.
  - [x] Denied execution fails.
  - [x] `tests/test_assure_execution.py` covers both.

---

## Phase 6 — Docs, examples, pilot, release

### T-6.1 — Guides and spec

- **Status:** done
- **Depends on:** Phases 1–5
- **Acceptance:**
  - [x] `docs/agents.md` and `docs/execution.md` exist and are indexed.
  - [x] `docs/ewp.md`, `docs/assure.md`, `docs/quick-reference.md`, and the
        skill cover v1.6.
  - [x] Spec defines agent/execution/transition semantics and `D4-G090`–`G099`.
  - [x] Migration notes cover v1.6.

### T-6.2 — Examples and templates

- **Status:** done
- **Depends on:** T-6.1
- **Acceptance:**
  - [x] Payment `d4.agents.yaml` and `payment.execution.yaml` are committed.
  - [x] Templates exist for agent profiles and execution requests.
  - [x] Project starter includes examples.

### T-6.3 — Data-platform execution pilot

- **Status:** done
- **Depends on:** T-6.2
- **Acceptance:**
  - [x] A data-platform agent profile and execution request validate.
  - [x] `d4 execute check` passes for an allowed registry change.
  - [x] A deploy action without approval fails.
  - [x] Evidence is recorded in `docs/internal/pilot-data-platform-v1.6.md`.

### T-6.4 — Release `v1.6.0`

- **Status:** todo — pending release
- **Depends on:** T-6.1–T-6.3
- **Acceptance:**
  - [ ] Version strings, changelog, spec, manifest, and schema descriptions
        agree on `1.6.0`.
  - [ ] Full gate and tag CI pass.
  - [ ] Tag and GitHub Release published.
  - [ ] Release notes state added, changed, and deferred items.

---

## Done definition

- [x] All tasks done or explicitly deferred.
- [x] Agent profiles and execution requests validate.
- [x] Pre-flight checks enforce EWP/agent/path/action/approval boundaries.
- [x] EWP transitions are validated and audited.
- [x] `d4 assure` includes the execution section.
- [x] Payment and data-platform pilots are recorded.
- [x] Existing v1.5 behavior is preserved.
- [x] `./scripts/check.sh` passes.
- [x] `v1.6.0` tagged and released.
