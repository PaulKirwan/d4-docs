# Plan: D4 v1.0.0 Release Hardening (Phase 6)

**Plan ID:** PLAN-D4-001-P6
**Status:** in-progress
**Author:** Architecture
**Date:** 2026-12-12
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Parent plan:** [`plan-v1.md`](plan-v1.md) (Phase 6)
**Tasks:** [`tasks-v1.md`](tasks-v1.md) (T-6.1–T-6.8)
**Decisions:** [`decisions.md`](decisions.md) (DEC-D4-022–025)
**Inputs:**
[`Critical Evaluation`](2026-12-12/D4-Critical-Evaluation.md) ·
[`Independent Critical Review`](2026-12-12/D4_Independent_Critical_Review.md) ·
[`Repository Structure Proposal`](2026-12-12/D4-Repo-Structure-Proposal.md) ·
[`Versioning and Release Example`](2026-12-12/D4-Versioning-and-Release-Example.md)

---

## 1. Objective

Ship a defensible `v1.0.0`: prove the current implementation conforms to its
normative contracts, remove repository-layout clutter, capture real-world pilot
evidence, and publish a tagged release with reproducible artifacts — before
starting any v1.1 feature work.

## 2. Decisions locked for this phase

| Decision | Choice | Record |
| :--- | :--- | :--- |
| Release before v1.1 | Ship `v1.0.0` first; v1.1 is planned after pilot evidence | DEC-D4-022 |
| Harness-folder restructure | Before the `v1.0.0` tag | DEC-D4-023 |
| Audit depth | Requirement → code → test traceability plus targeted adversarial and large-model tests | DEC-D4-022 |
| `.opencode` location | Keep at repository root; move the other long-tail harness folders | DEC-D4-023 |
| Pilot target | `/home/paul/repos/data-platform` (already in use) | DEC-D4-022 |
| Positioning | Record the architecture-assurance decision now; apply messaging in v1.1 | DEC-D4-025 |

## 3. Current state

### d4-docs

- Toolchain implemented; `python3 -m pytest tests/ -q` → **107 passed** locally
  on 2026-12-12.
- `./scripts/check.sh` covers syntax, links, tests, artifact freshness,
  determinism, positive lint, and optional Structurizr validation.
- No git tag exists yet.
- T-4.5 (CI run URL) and T-5.3 (pilot + `v1.0.0` tag) remain open.
- The four documents in [`2026-12-12/`](2026-12-12/) are review inputs, not
  normative.
- Some review observations are stale: the current README does not say the
  linter is not v1.0-conformant, and the schema/compiler contracts have been
  frozen since 2026-12-05.

### data-platform pilot

Read-only inspection at commit `fa363a9` (2026-12-06):

| Metric | Value |
| :--- | ---: |
| Containers | 21 |
| Components | 51 |
| Relationships | 135 |
| Externals / persons | 4 / 3 |
| Render targets | 56 |
| Generated tickets | 52 |
| `plan_refs` entries | 155 |
| `@arch-id` in `apps/` | 60 |
| `@arch-rel` in `apps/` | 50 |
| `Test_REL_*` annotations | 96 |
| IaC tags | 9 |

- `scripts/compile-all.py --check` reports every artifact **FRESH**.
- Correct lint invocation:
  `python3 d4_linter.py --arch system.arch.yaml --src src --src apps --tests tests --iac iac --iac compose`
  → **0 errors, 6 boundary warnings**.
- Incomplete invocation (only `--src src --iac iac`) → **62 false `D4-L011`
  errors**, because the real code lives in `apps/` and `compose/`. This is the
  strongest friction signal for v1.1: roots are implicit and easy to omit.

## 4. Scope

### In scope

- Review intake and decision dispositions.
- Conformance matrix and gap closure for the v1.0 contracts.
- Repository layout cleanup and harness distribution.
- Data-platform pilot evidence and friction report.
- Release versioning, changelog, CI, tag, and GitHub Release.
- v1.1 scope decisions and plan draft (design only).

### Out of scope

- Implementing cross-sidecar relationships, `d4.config.yaml`, automated
  discovery, tracker adapters, or interop in this phase.
- Renaming D4 or changing the core model/ID grammar.
- Rewriting the specification beyond clarifying gaps found by the audit.
- Modifying the data-platform repository beyond running read-only checks for
  evidence.

## 5. Tasks

The task IDs and acceptance criteria are authoritative in
[`tasks-v1.md`](tasks-v1.md). Summary:

### T-6.1 — Review intake and decision triage

Index the four review documents as non-normative inputs, record dispositions,
and accept DEC-D4-022–025.

**Acceptance:** every recommendation has accept/defer/reject and a rationale;
stale claims are recorded as stale; no review is presented as normative.

### T-6.2 — Conformance matrix and audit

Create [`audit-v1.md`](audit-v1.md) mapping every normative requirement to its
implementation, tests, status, and evidence; rank gaps P0/P1/P2.

**Acceptance:** no unclassified rows; gaps mapped to T-6.3 or v1.1; commands
run against a clean checkout.

### T-6.3 — Close v1.0 conformance gaps

Add a version-consistency test, a large-model fixture, adversarial cases, and
the repeatable-root documentation fix; resolve any spec/compiler/linter drift.

**Acceptance:** each gap has a failing-then-passing regression test or a
documented deferral; no open P0; `./scripts/check.sh` green.

### T-6.4 — Repository layout restructure

Keep `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONVENTIONS.md`,
`.aider.conf.yml`, `.claude/`, `.cursor/`, `.github/`, `.opencode/`, and
`skills/d4/` at root. Move `.agents/`, `.windsurf/`, `.clinerules/`, `.roo/`,
`.continue/`, `.junie/`, `.amazonq/`, and `.kilocode/` under
`integrations/agent-harnesses/`.

Extend the manifest with source → destination mappings and update
`d4_init.py`, links, tests, and indexes.

**Acceptance:** scaffold, `--update`, `--no-skill`, and link checks pass; root
matches the approved list.

### T-6.5 — Data-platform pilot evidence

Create [`pilot-data-platform.md`](pilot-data-platform.md) with the model
metrics, exact commands, compile/lint results, friction log, and go/no-go.

**Acceptance:** commands are reproducible; findings feed DEC-D4-022 and v1.1.

### T-6.6 — Release preparation

Add a root `CHANGELOG.md`, release checklist, version-consistency test, CI tag
trigger, and a decision on Structurizr validation in CI.

**Acceptance:** release notes match the tree; clean checkout passes; CI runs on
the release tag; versions agree.

### T-6.7 — Tag and publish `v1.0.0`

Create the annotated tag and GitHub Release; record the URL in the progress log.

**Acceptance:** tag and release exist; a fresh clone at the tag passes the gate.

### T-6.8 — v1.1 scope and plan

Draft `plan-v1.1.md` plus decisions for cross-sidecar modelling,
`d4.config.yaml`, annotation/discovery, interop/contracts, and positioning.

**Acceptance:** decisions accepted; scoped phases and non-goals; no v1.1 code
before `v1.0.0`.

## 6. Sequence and dependencies

```
T-6.1 ──> T-6.2 ──> T-6.3 ──┐
   │                        ├──> T-6.5 ──> T-6.6 ──> T-6.7
   └──> T-6.4 ──────────────┘                         │
                                                      └──> T-6.8
```

T-6.4 may run in parallel with T-6.2/T-6.3. T-6.5 needs both the audit fixes and
the restructured repository. T-6.8 may start after T-6.5, but no code is merged
before T-6.7.

## 7. Release gate

Do not tag until all are true:

- [ ] Audit matrix has no open P0 gaps.
- [ ] `./scripts/check.sh` passes on a clean checkout.
- [ ] CI run URL is recorded, including a tag-triggered run.
- [ ] `d4_init.py --target` and `--update` tests pass after the restructure.
- [ ] Link check passes; root layout matches the approved list.
- [ ] Data-platform pilot report is complete and accepted.
- [ ] Release notes and version strings are consistent.
- [ ] DEC-D4-022–025 are accepted.

## 8. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Restructure breaks `d4_init.py` path handling | M | H | Manifest mapping tests; scaffold/update tests on examples/minimal and data-platform |
| Audit becomes an open-ended rewrite | M | H | Timebox to the normative matrix; classify gaps and defer non-P0 |
| CI Structurizr validation is flaky or slow | M | M | Separate job or scheduled run; keep text goldens as the required check |
| Pilot evidence exposes unresolved annotation friction | H | M | Document it; do not expand v1.0 scope; carry into v1.1 config decision |
| Release notes repeat stale review claims | M | M | Base notes on the audit, not the review documents |
| v1.1 scope creep before release | M | H | Gate v1.1 to design-only until `v1.0.0` is tagged |

## 9. v1.1 candidate priorities (for T-6.8)

Ordered by evidence, not by the review wish list:

1. **Configuration and roots** — `d4.config.yaml` for per-sidecar roots and
   render paths. Directly motivated by the data-platform pilot.
2. **Cross-sidecar / multi-repository modelling** — the largest capability gap;
   requires an ID-namespacing decision and likely a schema version change.
3. **Annotation and discovery** — reduce manual burden; start with a discovery
   spike, not a production commitment.
4. **Interop and contracts** — Structurizr/LikeC4 exchange, OpenAPI/AsyncAPI
   relationship contracts.
5. **Positioning** — apply the architecture-assurance framing once release
   evidence exists.

## 10. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); add a dated entry after each
session with completed tasks, blockers, decisions, and evidence.
