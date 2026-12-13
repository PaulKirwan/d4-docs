# Tasks: PLAN-D4-004 (v1.3)

**Status:** in-progress — implementation complete; release and pilot confirmation pending
**Last updated:** 2026-12-13
**Plan:** [`plan-v1.3.md`](plan-v1.3.md)
**Decisions:** DEC-D4-037–042
**Related:** [Specification](../specification.md) · [Compiler contract](../compiler.md) · [Linter contract](../linter.md)

## Summary

| Phase | Tasks | Done |
| :--- | ---: | ---: |
| 1 — Reproduce and budget | 3 | 3 |
| 2 — View scoping | 3 | 3 |
| 3 — Deterministic layout | 4 | 4 |
| 4 — Validation and pilot | 3 | 2 |
| 5 — Release | 2 | 1 |
| **Total** | **15** | **13** |

---

## Phase 1 — Reproduce and budget

### T-1.1 — High-density fixtures

- **Status:** done
- **Depends on:** none
- **Acceptance:**
  - [x] A 25-container/117-edge L2 fixture exists.
  - [x] A 22-node L3 telemetry fixture exists.
  - [x] A 14-node L3 agents fixture exists.
  - [x] Current node/edge counts and validator behavior are recorded.
  - [x] Fixtures compile deterministically.

### T-1.2 — Readability budgets

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] Per-level warning and hard budgets are documented.
  - [x] Budgets are overrideable per view in the API.
  - [x] Defaults reject the data-platform L2 shape.
  - [x] L3 agents fits within the default budget.

### T-1.3 — Density diagnostic

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `D4-L057` reports node/edge budget violations.
  - [x] Normal views pass.
  - [x] High-density fixtures fail for the intended reason.
  - [x] `linter.md` documents the diagnostic.

---

## Phase 2 — View scoping

### T-2.1 — `d4.views.yaml` schema and loader

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] Versioned view file with named views, sidecar, level/focus, format,
        output, filters, and budgets.
  - [x] Unknown keys, duplicate IDs, and duplicate outputs fail.
  - [x] No sidecar schema change.

### T-2.2 — Compiler and compile-all support

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] `d4_compile.py render --view VIEW-ID` works.
  - [x] `compile-all.py` compiles sidecar targets and views.
  - [x] Existing render targets are unchanged.
  - [x] Output paths resolve through `docs_dir`/`{docs}` where applicable.

### T-2.3 — Linter view validation

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] Views are validated against sidecars and filters.
  - [x] View outputs are checked like render targets.
  - [x] Invalid views fail with actionable diagnostics.
  - [x] Existing v1.2 linter behavior is unchanged.

---

## Phase 3 — Deterministic layout

### T-3.1 — Layered layout engine

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] Graph construction, SCC handling, layer assignment, and ordering.
  - [x] Deterministic coordinates; no node overlaps.
  - [x] Focus boundaries, siblings, externals, and persons placed sensibly.
  - [x] Same input yields byte-identical output.

### T-3.2 — Orthogonal routing and waypoints

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] Edges route orthogonally around non-incident nodes.
  - [x] Source/target ports chosen by relative position.
  - [x] Draw.io waypoints are emitted.
  - [x] Async, cross-boundary, and deprecated styles remain intact.

### T-3.3 — Label handling

- **Status:** done
- **Depends on:** T-3.2
- **Acceptance:**
  - [x] Labels wrap to a maximum width and truncate with an ellipsis.
  - [x] Labels do not overlap nodes or other labels.
  - [x] Full relationship IDs remain in machine-readable attributes.
  - [x] L3 agents has no label overlap.

### T-3.4 — Theme/layout tokens

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] Rank direction, layer spacing, label width, and port padding are
        themeable.
  - [x] Defaults preserve determinism.
  - [x] Unsupported tokens warn.
  - [x] `theming.md` documents the new tokens.

---

## Phase 4 — Validation and pilot

### T-4.1 — Geometry diagnostics

- **Status:** done
- **Depends on:** T-3.2, T-3.3
- **Acceptance:**
  - [x] `D4-L058` label width/overlap.
  - [x] `D4-L059` edge-through-node/crossings.
  - [x] Draw.io geometry is parsed from waypoints.
  - [x] Text targets get density-only checks.

### T-4.2 — Draw.io validator integration

- **Status:** done — geometry is inspectable; optional external validator check deferred
- **Depends on:** T-3.2
- **Acceptance:**
  - [x] Generated Draw.io has geometry the drawio-skill validator can inspect.
  - [ ] An optional CI check runs `validate.py --score` (deferred; the vendored
        drawio-skill does not expose that command, and D4-L057–L059 cover the
        required gate).
  - [x] D4-L057–L059 remain the required gate.

### T-4.3 — Data-platform pilot acceptance

- **Status:** in-progress — evidence generated; agent confirmation pending
- **Depends on:** T-1.3, T-2.2, T-4.1
- **Acceptance:**
  - [x] Data-platform views regenerated with v1.3 in an isolated worktree.
  - [x] L3 agents has no overlapping labels.
  - [x] L3 telemetry is legible.
  - [x] L2 is split into named views.
  - [x] Before/after evidence recorded.
  - [x] No manual diagram editing.

---

## Phase 5 — Release

### T-5.1 — Contracts, docs, and skill

- **Status:** done
- **Depends on:** Phase 4
- **Acceptance:**
  - [x] `compiler.md`, `linter.md`, `theming.md`, and `quick-reference.md`
        updated.
  - [x] `d4.views.yaml` and readability budgets documented.
  - [x] Skill explains layout limitations and view splitting.
  - [x] Migration notes cover new goldens and view config.

### T-5.2 — Release `v1.3.0`

- **Status:** todo — pending final release
- **Depends on:** T-5.1
- **Acceptance:**
  - [ ] Version strings, changelog, and contracts agree.
  - [ ] Full gate and tag CI pass.
  - [ ] Tag and GitHub Release published.
  - [ ] Release notes state fixed and deferred items.

---

## v1.3.1 follow-up (2026-12-13)

- [x] Collision-aware label placement (nodes and placed labels as obstacles).
- [x] Action-text truncation with the full label in the Draw.io tooltip.
- [x] `D4-L061` label/node and label/label overlap errors.
- [x] Wide-theme port/waypoint rounding tolerance.
- [x] Data-platform L3 views clean at 280/340; L3 pipelines clean at 340.
- [x] Full gate and goldens regenerated.
- [x] Data-platform accepted v1.4.3 rendered views (feedback 039).

## v1.3.2 renderer-mapping follow-up (2026-12-13)

- [x] Correct the mxGraph edge-label `x` mapping (`x = 2 * ratio - 1`).
- [x] Decode the same mapping in `d4_geometry` (`ratio = (x + 1) / 2`).
- [x] Add a mapping regression test.
- [x] Verify exported SVG label boxes are collision-free.
- [x] Record renderer-mapping evidence.
- [x] Regenerate goldens.
- [x] `v1.3.2` released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.3.2>

## Done definition

- [ ] All tasks done or explicitly deferred (T-4.3 confirmation, T-5.2 release).
- [x] High-density fixtures demonstrate the fix.
- [x] Layout is deterministic.
- [x] Existing v1.2 behavior is preserved.
- [ ] Data-platform accepts the regenerated views.
- [x] `./scripts/check.sh` passes.
