# Plan: D4 v1.3 — Readable Diagrams at Scale

**Plan ID:** PLAN-D4-004
**Status:** released — v1.3.2 maintenance patch; data-platform accepted (feedback 039)
**Author:** Architecture
**Date:** 2026-12-13
**Parent:** [`plan-v1.2.md`](plan-v1.2.md) · [v1.2.0 release](https://github.com/PaulKirwan/d4-docs/releases/tag/v1.2.0)
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Tasks:** [`tasks-v1.3.md`](tasks-v1.3.md)
**Decisions:** DEC-D4-037–042
**Inputs:**
`agent-comms/from-data-platform/034-drawio-layout-unusable-at-scale.md` ·
[`Strategic Horizons`](2026-12-13/D4_Strategic_Horizons_Agentic_Engineering.md) ·
[`v1.3 prospect`](2026-12-13/V-1.3-prospect.md) ·
[`v1.3/v1.4 proposal`](2026-12-13/D4-v1.3-v1.4-Proposal.md) ·
[`pilot evidence`](pilot-data-platform.md)

---

## 1. Why v1.3 changed

The data-platform agent upgraded to v1.1.0 and found that the Draw.io views are
structurally valid but unusable as architecture diagrams at real model density:

| View | Nodes | Relationships | Rendered size | Problem |
| :--- | ---: | ---: | :--- | :--- |
| L2 | 25 containers + 5 externals + 3 persons | 117 | 3255×1893 | edges through nodes, labels >2700 px, unreadable middle |
| L3 telemetry | 21 containers + 1 component | 21 | 989×2793 | vertical stack, collisions, long edges |
| L3 agents | 9 containers + 4 components + 1 external | 10 | 1048×1253 | overlapping labels even at 14 nodes |

The compiler’s fixed 2-column/vertical-stack layout and lack of waypoints cause
this. The drawio-skill validator reports 0 errors because D4 emits no edge
geometry for it to inspect.

This is a release blocker for the primary human-facing view. It must be fixed
before adding EWPs, contracts, or assurance features.

## 2. Roadmap shift

| Release | Theme | Scope |
| :--- | :--- | :--- |
| **v1.3** | **Readable diagrams at scale** | Layout, view scoping, readability diagnostics, Draw.io waypoints, data-platform acceptance |
| **v1.4** | **Governed Intent** | EWPs, semantic diff, generic contract references, evidence schema, registry verify |
| **v1.5** | **Verified Implementation** | Annotation-aware evidence scan, contract adapters/compatibility, `d4 assure`, basic IaC linkage |
| **v1.6** | **Governed Agent Execution** | Capability profiles, execution boundaries, work-package lifecycle enforcement, action provenance, approvals |
| **v1.7 / v2.0** | **Continuous Assurance** | Runtime evidence, drift detection, portfolio governance |

The three 2026-12-13 strategy documents remain valid direction, but their
Governed Intent work moves to v1.4. The v1.3/v1.4 proposal becomes the v1.4/v1.5
proposal.

## 3. Objective

Make D4’s generated diagrams usable at realistic density:

- A 14-node L3 view has no overlapping labels.
- A 25-container/100+-relationship L2 view is either legible, split into named
  views, or rejected with an actionable density diagnostic.
- Layout remains deterministic.
- The sidecar remains the source of truth; no manual artifact editing.
- No schema-major change.

## 4. Scope

### In scope

- Deterministic layered layout for Draw.io.
- Orthogonal edge routing with waypoints and ports.
- Label wrapping, truncation, and collision avoidance.
- Per-view scoping/filtering through a separate `d4.views.yaml`.
- Readability budgets and diagnostics in the linter.
- Draw.io geometry validation and meaningful drawio-skill integration.
- Theme/layout tokens for spacing, rank direction, label width, and budgets.
- High-density fixtures and updated goldens.
- Data-platform pilot acceptance and release v1.3.0.

### Out of scope

- EWP, contracts, evidence, and `d4 assure` (v1.4/v1.5).
- Full Graphviz/ELK dependency; optional adapters may be explored.
- Hand-authored layout hints (deferred to v1.4 unless auto layout fails).
- Changing Mermaid/PlantUML/Structurizr layout engines; they receive density
  diagnostics but not a new layout engine.
- Agent runtime enforcement.

## 5. Phases

### Phase 1 — Reproduce and budget (High) — **done**

**Problem:** the failure is not covered by fixtures, and there is no explicit
readability contract.

**Changes:**

- Add fixtures with the data-platform shapes: 25-container/117-edge L2,
  22-node L3 telemetry, 14-node L3 agents.
- Record current viewport sizes, label widths, and validator scores.
- Define readability budgets per level and view.
- Add `D4-L057` density diagnostics.

**Status:** implemented. `tests/test_readability.py` covers the dense L2, L3
agents, and L3 telemetry shapes; `D4-L057` enforces the defaults.

**Verification:** high-density fixtures fail for the intended reason; normal
views pass; budgets are documented and overrideable.

### Phase 2 — View scoping (High) — **done**

**Problem:** a 25-container/117-edge L2 is not one useful view. Teams need
named, filtered views without duplicating the sidecar.

**Changes:**

- Add `d4.views.yaml` with named views, sidecar/level/focus, output, and
  include/exclude filters by relationship ID, protocol, classification, status,
  and tag.
- Compiler `render` and `compile-all` support views.
- Linter validates view definitions, outputs, and budgets.

**Verification:** data-platform can split L2 into a primary data-flow view and a
telemetry view; existing render targets still compile.

### Phase 3 — Deterministic layout (High) — **done**

**Problem:** fixed grid placement ignores topology.

**Changes:**

- Layered layout: graph construction, SCC handling, layer assignment,
  barycenter ordering, coordinate assignment.
- Place focus boundaries, components, siblings, externals, and persons.
- Orthogonal routing with waypoints and ports.
- Label wrapping/truncation and collision avoidance.
- Emit full relationship IDs in machine-readable attributes when labels are
  truncated.

**Verification:** 14-node L3 has no label overlaps; high-density L2 uses layers
or is split; output is byte-identical across runs.

### Phase 4 — Validation and pilot (High) — **done; accepted in feedback 039**

**Problem:** geometry and readability are not independently checked, and the
pilot has not accepted the result.

**Changes:**

- Add `D4-L058` label width/overlap and `D4-L059` edge-through-node/crossings.
- Make drawio-skill validation meaningful with waypoints; optional CI check.
- Regenerate data-platform views and export PNG/SVG.
- Record before/after evidence.

**Verification:** data-platform accepts the result; no manual diagram editing.

### Phase 5 — Release (Medium) — **done**

- Update compiler/linter/theming/quick-reference/skill.
- Update goldens and determinism tests.
- Tag and release `v1.3.0`.

## 6. Decisions

| ID | Decision | Status |
| :--- | :--- | :--- |
| D1 | v1.3 scope = readable diagrams; Governed Intent moves to v1.4 | accepted — DEC-D4-037 |
| D2 | Built-in deterministic layered layout; optional external engines later | accepted — DEC-D4-038 |
| D3 | Separate `d4.views.yaml`; no sidecar schema change | accepted — DEC-D4-039 |
| D4 | Readability budgets and diagnostics | accepted — DEC-D4-040 |
| D5 | Emit Draw.io waypoints/ports; defer layout hints | accepted — DEC-D4-041 |
| D6 | Edge labels are positioned child cells; long IDs use a wider node | accepted — DEC-D4-042 |

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Layered layout is a large implementation | H | H | Phase it: budgets/views first, then layout, then routing/labels |
| Determinism breaks with external layout engines | M | H | Built-in layout is the default; pin optional engines |
| Label truncation hides traceability | M | H | Keep full IDs in machine-readable attributes; linter checks IDs |
| View config duplicates sidecar outputs | M | M | Views are additive and validated; no sidecar schema change |
| Data-platform still rejects layout | M | H | Accept split views as a valid outcome; add layout hints in v1.4 |
| Scope creep into EWP/contracts | M | H | v1.3 non-goals; v1.4 plan is separate |

## 8. Definition of done

- High-density fixtures demonstrate the old failure and the new result.
- L3 14-node view has no overlapping labels.
- L2 25/117 view is legible, split into named views, or rejected with a clear
  density diagnostic.
- Draw.io emits waypoints; D4-L057–L059 are actionable.
- Determinism and existing v1.2 behavior are preserved.
- Data-platform accepts the regenerated views (accepted in feedback 039).
- v1.3.2 maintenance patch is tagged and released.
- v1.4.3 carries the same renderer-mapping fix on the Governed Intent line.

## 9. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); update at the end of every
session.
