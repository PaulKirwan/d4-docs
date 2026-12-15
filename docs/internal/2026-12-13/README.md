# Review Inputs: 2026-12-13

**Status:** Non-normative planning inputs
**Dispositions:** [DEC-D4-037](../decisions.md#dec-d4-037--v13-scope-and-roadmap-shift) · [DEC-D4-043](../decisions.md#dec-d4-043--v14-scope-and-roadmap-position)
**Plans:** [`plan-v1.3.md`](../plan-v1.3.md) · [`plan-v1.4.md`](../plan-v1.4.md) · **Evidence:** [`pilot-data-platform-v1.3.md`](../pilot-data-platform-v1.3.md)

These documents are strategy and feedback inputs. They do not override the
specification or the compiler/linter contracts.

## Documents

| Document | Focus | Disposition |
| :--- | :--- | :--- |
| [Strategic Horizons](D4_Strategic_Horizons_Agentic_Engineering.md) | Long-term governance/assurance vision, five horizons | Accepted as direction; v1.6 implements the agent-execution governance model |
| [v1.3 prospect](V-1.3-prospect.md) | Governed Intent backlog: diff, registry verify, contracts, evidence, EWPs | v1.4 implemented the intent artifacts; v1.5 implements the scan/assurance backlog |
| [v1.3/v1.4 proposal](D4-v1.3-v1.4-Proposal.md) | Pragmatic EWPs, annotations, contracts, evidence, assurance | v1.4 implemented EWPs, contracts, evidence, and diff; v1.5 implements annotation scan, IaC linkage, contract compatibility, and `d4 assure` |
| Data-platform layout feedback (`agent-comms/from-data-platform/034-drawio-layout-unusable-at-scale.md`) | Draw.io layout unusable at real density | **P0 v1.3 input**; layout, views, and diagnostics take priority |
| Data-platform v1.3 acceptance (`agent-comms/from-data-platform/035-d4-v1.3-acceptance.md`) | Label collisions and wide-theme rounding | Fixed in v1.3.1/v1.4.1; `D4-L061` added |
| Data-platform v1.4 adoption (`agent-comms/from-data-platform/036-d4-v1.4-adoption.md`) | EWP/contracts/evidence adoption; path, tool-version, and permissions frictions | Adoption green; frictions addressed in v1.4.2 |
| Data-platform v1.4.2 adoption (`agent-comms/from-data-platform/038-d4-v1.4.2-adoption.md`) | Evidence helper, declarative permissions, data-product guidance | **Accepted**; adoption feedback closed |
| Data-platform v1.4.3 acceptance (`agent-comms/from-data-platform/039-d4-v1.4.3-acceptance.md`) | Renderer mapping fix; rendered L3 views | **Accepted**; v1.3 rendered-label issue closed |
| Data-platform SVG/boundary feedback (`agent-comms/from-data-platform/040-svg-export-and-boundary-fix.md`) | Missing SVG labels in non-browser renderers; boundary title over children | v1.4.4 top-aligned boundary; export flags documented; edge-aware labels deferred |
| Data-platform v1.3.1 acceptance (`agent-comms/from-data-platform/037-d4-v1.3.1-acceptance.md`) | Formal checks pass but rendered labels collide | Renderer mapping fixed in v1.3.2/v1.4.3; **accepted** in 039 |

## Why the roadmap changed

The data-platform feedback is a release blocker for the primary human-facing
view. A 25-container/117-edge L2 is structurally valid but unreadable; a 14-node
L3 already has overlapping labels. The existing layout is a fixed grid with no
waypoints, so the drawio-skill validator cannot see the geometry defects.

v1.3 therefore becomes **Readable diagrams at scale**. The Governed Intent work
(EWPs, diff, contracts, evidence schema) moves to v1.4; independent verification
moves to v1.5.

## Accepted direction

- Architecture remains authoritative intent; discovery and annotations provide
  evidence, not truth.
- Agents are contributors, not authorities.
- Evidence and provenance are first-class, but “observed” and “assured” are
  reserved for independent evidence.
- D4 stays independent of specific agent models and frameworks.
- Do not build an agent orchestrator, contract registry, or general-purpose
  scanner.

## Deferred

- EWPs, semantic diff, contract references, evidence schema: **v1.4, in progress**.
- Annotation-aware evidence scan, contract adapters, `d4 assure`: implemented in v1.5.
- Agent execution governance: implemented in v1.6 as a pre-flight model (agent profiles, execution requests, approvals).
- Runtime/continuous assurance: v1.7/2.0.
- Layout hints: deferred beyond v1.4; the v1.3 pilot did not require them.
- Edge-aware label placement (avoid other edges' segments): implemented in v1.5.1.
