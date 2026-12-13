# Tasks: PLAN-D4-004 (v1.3)

**Status:** in-progress
**Last updated:** 2026-12-13
**Plan:** [`plan-v1.3.md`](plan-v1.3.md)
**Decisions:** DEC-D4-037–041
**Related:** [Specification](../specification.md) · [Compiler contract](../compiler.md) · [Linter contract](../linter.md)

## Summary

| Phase | Tasks | Done |
| :--- | ---: | ---: |
| 1 — Reproduce and budget | 3 | 3 |
| 2 — View scoping | 3 | 0 |
| 3 — Deterministic layout | 4 | 0 |
| 4 — Validation and pilot | 3 | 0 |
| 5 — Release | 2 | 0 |
| **Total** | **15** | **3** |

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

- **Status:** todo
- **Depends on:** T-1.2
- **Acceptance:**
  - [ ] Versioned view file with named views, sidecar, level/focus, format,
        output, filters, and budgets.
  - [ ] Unknown keys, duplicate IDs, and duplicate outputs fail.
  - [ ] No sidecar schema change.

### T-2.2 — Compiler and compile-all support

- **Status:** todo
- **Depends on:** T-2.1
- **Acceptance:**
  - [ ] `d4_compile.py render --view VIEW-ID` works.
  - [ ] `compile-all.py` compiles sidecar targets and views.
  - [ ] Existing render targets are unchanged.
  - [ ] Output paths resolve through `docs_dir`/`{docs}` where applicable.

### T-2.3 — Linter view validation

- **Status:** todo
- **Depends on:** T-2.2
- **Acceptance:**
  - [ ] Views are validated against sidecars and filters.
  - [ ] View outputs are checked like render targets.
  - [ ] Invalid views fail with actionable diagnostics.
  - [ ] Existing v1.2 linter behavior is unchanged.

---

## Phase 3 — Deterministic layout

### T-3.1 — Layered layout engine

- **Status:** todo
- **Depends on:** T-1.1
- **Acceptance:**
  - [ ] Graph construction, SCC handling, layer assignment, and ordering.
  - [ ] Deterministic coordinates; no node overlaps.
  - [ ] Focus boundaries, siblings, externals, and persons placed sensibly.
  - [ ] Same input yields byte-identical output.

### T-3.2 — Orthogonal routing and waypoints

- **Status:** todo
- **Depends on:** T-3.1
- **Acceptance:**
  - [ ] Edges route orthogonally around non-incident nodes.
  - [ ] Source/target ports chosen by relative position.
  - [ ] Draw.io waypoints are emitted.
  - [ ] Async, cross-boundary, and deprecated styles remain intact.

### T-3.3 — Label handling

- **Status:** todo
- **Depends on:** T-3.2
- **Acceptance:**
  - [ ] Labels wrap to a maximum width and truncate with an ellipsis.
  - [ ] Labels do not overlap nodes or other labels.
  - [ ] Full relationship IDs remain in machine-readable attributes.
  - [ ] L3 agents has no label overlap.

### T-3.4 — Theme/layout tokens

- **Status:** todo
- **Depends on:** T-3.1
- **Acceptance:**
  - [ ] Rank direction, layer spacing, label width, and port padding are
        themeable.
  - [ ] Defaults preserve determinism.
  - [ ] Unsupported tokens warn.
  - [ ] `theming.md` documents the new tokens.

---

## Phase 4 — Validation and pilot

### T-4.1 — Geometry diagnostics

- **Status:** todo
- **Depends on:** T-3.2, T-3.3
- **Acceptance:**
  - [ ] `D4-L058` label width/overlap.
  - [ ] `D4-L059` edge-through-node/crossings.
  - [ ] Draw.io geometry is parsed from waypoints.
  - [ ] Text targets get density-only checks.

### T-4.2 — Draw.io validator integration

- **Status:** todo
- **Depends on:** T-3.2
- **Acceptance:**
  - [ ] Generated Draw.io has geometry the drawio-skill validator can inspect.
  - [ ] An optional CI check runs `validate.py --score`.
  - [ ] D4-L057–L059 remain the required gate.

### T-4.3 — Data-platform pilot acceptance

- **Status:** todo
- **Depends on:** T-1.3, T-2.2, T-4.1
- **Acceptance:**
  - [ ] Data-platform views regenerated with v1.3.
  - [ ] L3 agents has no overlapping labels.
  - [ ] L3 telemetry is legible or split.
  - [ ] L2 is legible or split into named views.
  - [ ] Before/after evidence recorded.
  - [ ] No manual diagram editing.

---

## Phase 5 — Release

### T-5.1 — Contracts, docs, and skill

- **Status:** todo
- **Depends on:** Phase 4
- **Acceptance:**
  - [ ] `compiler.md`, `linter.md`, `theming.md`, and `quick-reference.md`
        updated.
  - [ ] `d4.views.yaml` and readability budgets documented.
  - [ ] Skill explains layout limitations and view splitting.
  - [ ] Migration notes cover new goldens and view config.

### T-5.2 — Release `v1.3.0`

- **Status:** todo
- **Depends on:** T-5.1
- **Acceptance:**
  - [ ] Version strings, changelog, and contracts agree.
  - [ ] Full gate and tag CI pass.
  - [ ] Tag and GitHub Release published.
  - [ ] Release notes state fixed and deferred items.

---

## Done definition

- [ ] All tasks done or explicitly deferred.
- [ ] High-density fixtures demonstrate the fix.
- [ ] Layout is deterministic.
- [ ] Existing v1.2 behavior is preserved.
- [ ] Data-platform accepts the regenerated views.
- [ ] `./scripts/check.sh` passes.
