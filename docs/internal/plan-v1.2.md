# Plan: D4 v1.2 — Multi-Repository Visualization and Interop

**Plan ID:** PLAN-D4-003
**Status:** complete — v1.2.0 released; interop deferred; v1.3 is now
[`plan-v1.3.md`](plan-v1.3.md) (diagram readability), and interop moves to v1.5+
**Author:** Architecture
**Date:** 2026-12-12
**Parent:** [`plan-v1.1.md`](plan-v1.1.md) · [v1.1.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v1.1.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Inputs:** [DEC-D4-032](decisions.md#dec-d4-032--v11-release-scope) ·
[`design-cross-sidecar.md`](design-cross-sidecar.md) ·
[`pilot-data-platform.md`](pilot-data-platform.md)
**Tasks:** [`tasks-v1.2.md`](tasks-v1.2.md)

---

## 1. Objective

Complete the cross-repository story deferred from v1.1 and add the first
interoperability path: resolve annotations per system, render a registry-level
system map, audit cross-system changes, and exchange models with established C4
tools.

## 2. Scope

### In scope

- EXT/PER system-scoped identity and qualified annotations.
- Per-sidecar root-to-system mapping for annotations and test names.
- Registry-level `system-map` target (Mermaid first).
- Cross-system boundary audit.
- Interop/contracts decisions (D5/D6) and an initial model exchange path.
- v1.2 release notes and migration guidance.

### Out of scope

- A hosted service, web UI, or diagram editor.
- Full automated architecture discovery.
- Tracker-specific bidirectional sync.
- A schema-major rewrite. If interop or contracts require a structural change,
  write a separate migration decision before implementation.

## 3. Evidence driving v1.2

- v1.1 ships `d4.registry.yaml` validation for cross-system targets.
- The v1.1 release explicitly deferred visualization and interop
  (DEC-D4-032).
- The data-platform pilot is a single system; multi-system behavior needs a
  dedicated fixture before it is claimed as supported.
- The drawio-skill and Zensical work prove that external tools can consume D4
  artifacts without becoming the source of truth.

## 4. Phases

### Phase 1 — System-scoped entities and annotations (High)

**Problem:** EXT/PER IDs collide across systems; short annotations are
ambiguous; roots are not associated with sidecars.

**Changes:**

- Implement DEC-D4-033: `(system.id, EXT-ID)` and `(system.id, PER-ID)`
  identity; duplicate checks within a system; cross-system reuse allowed.
- Implement DEC-D4-034: qualified `SYS-ID/ID` annotations, `D4-L054` for
  ambiguous short annotations, and per-sidecar root scanning.
- Update the linter annotation scanner, registry, orphan/ghost checks, and
  doctor.
- Add a two-system fixture with shared `EXT-*` names and qualified/unqualified
  annotations.

**Status:** implemented. `tests/test_v12_identity.py` covers shared EXT/REL IDs,
qualified annotations, ambiguity, and per-sidecar test roots.

**Verification:** v1.0/v1.1 single-system models remain valid; multi-system
fixtures resolve; ambiguity fails; no schema bump.

### Phase 2 — System map and cross-system audit (High)

**Problem:** Cross-system edges are validated but invisible; changes are not
reviewable in a diagram.

**Changes:**

- Implement DEC-D4-035: `system-map` command, Mermaid output, registry
  provenance, deterministic sorting, and linter validation.
- Add `--system-map` to the linter and validate nodes/edges against the
  registry.
- Add cross-system boundary audit reporting; exact codes recorded in the linter
  contract.
- Add a system-map golden with at least two systems and sync/async edges.

**Status:** implemented. `tests/test_system_map.py` covers the Mermaid map,
registry provenance, linter validation, cross-system audit, a committed golden,
and a 20-system scale fixture.

**Verification:** per-sidecar L1/L2/L3 goldens unchanged; system map is
byte-identical across runs; missing/extra nodes and edges fail.

### Phase 3 — Interop and contracts (Medium)

**Problem:** Models cannot move cleanly to established C4 tools, and
relationships do not carry machine-verifiable interfaces.

**Changes:**

- Decide D5 (interop direction) and D6 (contract fields).
- Implement the chosen export/import path for Structurizr DSL, and LikeC4 if
  feasible.
- Add optional relationship contract references only if D6 accepts a schema
  change and a migration note.
- Use the payment example as a round-trip fixture.

**Status:** deferred to v1.3 by DEC-D4-036. v1.2 keeps the existing Structurizr
DSL export and CLI validation; no import or contract fields.

**Verification:** round-trip preserves IDs and traceability; deterministic
output; schema/migration notes if fields change.

### Phase 4 — Release v1.2 (Low)

- Positioning and release notes based on evidence.
- Version strings, changelog, schema/registry/theme version checks.
- Tag and GitHub Release.

**Status:** complete. v1.2.0 tagged and released 2026-12-12; interop deferred to
v1.3 by DEC-D4-036.

## 5. Work breakdown

Executed via [`tasks-v1.2.md`](tasks-v1.2.md). Phase 3 tasks are added after
D5/D6 are accepted.

## 6. Decisions

| ID | Decision | Options | Status |
| :--- | :--- | :--- | :--- |
| D1 | EXT/PER identity | global vs system-scoped vs prefixed | **accepted** — DEC-D4-033 |
| D2 | Annotation resolution | short only vs qualified plus short | **accepted** — DEC-D4-034 |
| D3 | Root mapping | per-sidecar roots vs global only | **accepted** — DEC-D4-034 |
| D4 | System map | per-sidecar injection vs registry target | **accepted** — DEC-D4-035 |
| D5 | Interop direction | export only vs import/export vs bidirectional | deferred to v1.3 (DEC-D4-036) |
| D6 | Contract fields | sidecar fields vs external links | deferred to v1.3 (DEC-D4-036) |

## 7. Gate and sequencing

- **Gate:** v1.1.0 released and DEC-D4-032 accepted (done).
- Phase 1 starts after DEC-D4-033/034 (done).
- Phase 2 starts after Phase 1; it depends on the resolved annotation identity.
- Phase 3 starts after D5/D6 are accepted.
- Phase 4 runs after Phases 1–3 pass their gates.

## 8. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| EXT/PER scoping changes existing ghost/ambiguity behavior | M | H | Keep single-system behavior unchanged; add a two-system fixture and migration note |
| Qualified annotations confuse agents or users | M | M | Document both forms; prefer short in single-system repos; doctor explains ambiguity |
| System map layout becomes non-deterministic | M | H | Fixed sorting, registry hash, golden tests; no manual layout |
| Interop loses traceability IDs | M | H | Round-trip fixture; fail on ID loss |
| Contract fields force a schema-major change | M | H | Decide D6 before implementation; migration note required |
| v1.2 scope grows beyond one release | M | M | Phase gates; defer non-essential formats and tracker adapters |

## 9. Progress log

Use [`progress-v1.md`](progress-v1.md) until a `progress-v1.2.md` is created.
