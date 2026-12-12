# Plan: D4 v1.1 — Configuration, Multi-Repository Modelling, and Friction Reduction

**Plan ID:** PLAN-D4-002
**Status:** in-progress — Phase 1 (configuration), other decisions open
**Author:** Architecture
**Date:** 2026-12-12
**Parent:** [`plan-v1.md`](plan-v1.md) · [v1.0.0 hardening](plan-v1.0-hardening.md)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Inputs:** [DEC-D4-022](decisions.md#dec-d4-022--review-dispositions-and-v11-priorities) ·
[`audit-v1.md`](audit-v1.md) · [`pilot-data-platform.md`](pilot-data-platform.md)
**Design:** [Cross-sidecar and multi-repository modelling](design-cross-sidecar.md)
(proposal for D2/D3)

---

## 1. Objective

Reduce the operational friction found in the v1.0 pilot and add the
multi-repository capabilities that real teams need, without reopening the v1.0
model or ID grammar until the evidence and decisions justify it.

This is a draft. No v1.1 implementation starts before `v1.0.0` is tagged and the
decision points in §6 are accepted.

## 2. Evidence driving v1.1

The data-platform pilot supports 21 containers, 51 components, 135
relationships, and 56 render targets. It passes with 0 lint errors when invoked
with the full root set, but produces 62 false `D4-L011` errors when only
`--src src --iac iac` is supplied because the project also uses `apps/` and
`compose/`.

That single finding outranks the review wish lists:

1. **Configuration is the first problem to solve.** Users should not have to
   remember every source, test, and IaC root on every invocation.
2. **Cross-repository modelling is the largest capability gap.** It needs a
   design decision, not an incremental patch.
3. **Annotation burden is real but manageable.** The pilot has annotations in
   `apps/` and tests; the pain is configuration and discovery, not the annotation
   format itself.
4. **Interop and contracts are valuable but secondary.** They should follow the
   model and configuration work.

## 3. Scope

### In scope

- `d4.config.yaml` for per-project and per-sidecar roots, render paths, and
  optional defaults.
- Cross-sidecar and cross-repository relationships, including ID namespacing and
  a system-level registry.
- Annotation ergonomics: a `d4 doctor`-style preflight, root discovery, and
  optional discovery/reconciliation research.
- Interoperability: model export/import with Structurizr/LikeC4 where feasible.
- Relationship contracts for OpenAPI/AsyncAPI-style interfaces, if the model
  decision is accepted.
- Positioning and README/skill messaging for the architecture-assurance framing.

### Out of scope

- A hosted service, web UI, or diagram editor.
- Replacing human architecture or security review.
- Tracker-specific bidirectional sync in v1.1 (adapter design may be explored,
  but not required).
- A full production implementation of automated architecture discovery.

## 4. Candidate phases

### Phase 1 — Configuration and roots (High)

**Problem:** Root configuration is implicit; an omitted root produces a burst of
false missing-annotation errors. The pilot demonstrates the cost.

**Changes:**

- Add `d4.config.yaml` with per-sidecar `src`, `tests`, `iac`, and optional
  render-target overrides.
- Resolve config relative to the sidecar or project root; define precedence with
  CLI flags.
- Update the linter CLI (`--config`) and `d4_init.py` scaffold.
- Keep the current CLI behavior working when no config file exists.
- Decide whether this is schema `1.1` (backward compatible) or a compiler/linter
  convention outside the sidecar schema.

**Status:** implemented on `main` after v1.0.0; see DEC-D4-026 and
`tests/test_config.py`.

**Verification:** pilot project runs without repeating roots; existing payment
example and all goldens still pass; negative fixture for an invalid config.

### Phase 2 — Cross-sidecar and multi-repository modelling (High)

**Problem:** v1.0 relationships resolve inside one sidecar. Real systems span
repositories, and forcing one giant sidecar undermines ownership.

**Changes:**

- Decide the model: registry file, cross-sidecar references, or federated
  sidecars.
- Decide the ID grammar: system-namespaced `REL-*` or a qualified reference
  field. This likely requires a schema major bump.
- Add compiler/linter support for the chosen model, including duplicate and
  unresolved-reference diagnostics.
- Add a multi-sidecar example and a cross-repository fixture.

**Status:** Phase 2a implemented on `main`; Phase 2b–2e remain.

**Verification:** two sidecars resolve a declared cross-sidecar relationship;
the linter rejects unresolved references and duplicate IDs; diagrams remain
deterministic; migration notes exist.

### Phase 3 — Annotation ergonomics and discovery spike (Medium)

**Problem:** Annotations are usable but easy to omit; discovery could reduce the
burden, but a full implementation is research-heavy.

**Changes:**

- Add a preflight/`doctor` mode that reports missing roots, unannotated entities,
  and suggested fixes before the full lint run.
- Prototype discovery from source imports/API definitions in an isolated spike;
  do not merge production discovery without evidence.
- Document annotation patterns for monorepos and multiple roots.

**Verification:** doctor output explains the data-platform false-error case;
spike report records what can and cannot be inferred reliably.

### Phase 4 — Interop and contracts (Medium)

**Problem:** D4 models cannot move cleanly to established tools, and
relationships do not carry machine-verifiable interface contracts.

**Changes:**

- Export/import mapping for Structurizr DSL and, if feasible, LikeC4.
- Optional relationship `contract` fields for OpenAPI/AsyncAPI references.
- Schema version and migration notes for any new fields.

**Verification:** round-trip a reference model without losing traceability IDs;
contract references validate; deterministic output remains stable.

### Phase 5 — Positioning and release (Low)

- Apply the architecture-assurance framing to README, release notes, and the
  portable skill.
- Tag `v1.1.0` only after the phases above pass their gates.

## 5. Work breakdown

Tasks will be created in `tasks-v1.1.md` after the decisions in §6 are accepted.
Each task must name its schema impact, compiler/linter impact, and verification
command.

## 6. Decisions required before implementation

| ID | Decision | Options | Impact |
| :--- | :--- | :--- | :--- |
| D1 | `d4.config.yaml` shape and precedence | **accepted** — top-level plus per-sidecar roots, CLI override, auto-discovery (DEC-D4-026) | tool-level; schema unchanged |
| D2 | Cross-sidecar model | **accepted** — registry of independently owned sidecars; consumer-owned edges; local paths only (DEC-D4-027) | sidecar schema unchanged; new registry file |
| D3 | Cross-sidecar ID grammar | **accepted** — implicit `system.id` namespace; qualified `SYS-ID/REL-ID` annotations; no REL rewrite (DEC-D4-027) | additive; no migration |
| D4 | Discovery scope | preflight only vs source/API discovery spike vs full | cost/risk |
| D5 | Interop direction | export only vs import/export vs bidirectional | contract surface |
| D6 | Contract fields | OpenAPI/AsyncAPI references in the sidecar vs external links only | schema |
| D7 | Positioning | apply the architecture-assurance framing in v1.1 messaging | docs/skill |

## 7. Gate and sequencing

- **Gate:** `v1.0.0` is tagged and the pilot report is accepted.
- Phase 1 can start once D1 is accepted.
- Phase 2 starts only after D2 and D3 are accepted; treat it as a schema-major
  candidate and write migration notes first.
- Phase 3 can run in parallel with Phase 1 once D4 is accepted.
- Phase 4 starts after Phase 2 if the model changes affect the mapping.
- Phase 5 runs after the implementation phases pass their gates.

## 8. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| `d4.config.yaml` becomes a second source of truth | M | H | Define precedence; config holds paths and defaults, not model semantics |
| Cross-sidecar IDs create migration churn | H | H | Write the migration and compatibility note before implementation; consider a compatibility mode |
| Discovery produces false architectural claims | H | H | Treat discovery as evidence for review, not authority; keep human approval |
| Interop round-trip loses traceability | M | M | Use the reference example as a round-trip fixture; assert ID preservation |
| v1.1 scope delays adoption feedback | M | M | Ship Phase 1 first; keep each phase independently useful |
| Positioning outruns the evidence | M | M | Apply messaging after the v1.1 evidence, not before |

## 9. Progress log

Create `progress-v1.1.md` when implementation starts. Until then, record planning
updates in [`progress-v1.md`](progress-v1.md).
