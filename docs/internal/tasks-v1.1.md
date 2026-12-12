# Tasks: PLAN-D4-002 (v1.1)

**Status:** in-progress
**Last updated:** 2026-12-12
**Plan:** [`plan-v1.1.md`](plan-v1.1.md)
**Design:** [`design-cross-sidecar.md`](design-cross-sidecar.md)
**Decision:** [DEC-D4-027](decisions.md#dec-d4-027--cross-sidecar-model-and-relationship-identity)
**Related:** [Specification](../specification.md) · [Compiler contract](../compiler.md) · [Linter contract](../linter.md)

## Summary

| Phase | Tasks | Done |
| :--- | ---: | ---: |
| 1 — Configuration and roots | 4 | 4 |
| 2 — Cross-sidecar modelling | 12 | 5 |
| **Total** | **16** | **9** |

---

## Phase 1 — Configuration and roots

### T-1.1 — Config loader and precedence

- **Status:** done
- **Depends on:** none
- **Acceptance:**
  - [x] `tools/d4_config.py` loads `d4.config.yaml`.
  - [x] Top-level and per-sidecar roots resolve relative to the config file.
  - [x] CLI > sidecar > top-level precedence is implemented.
  - [x] Unknown keys, missing version, and duplicate sidecar entries fail.

### T-1.2 — Linter config integration

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `--config`, `--no-config`, and auto-discovery work.
  - [x] CLI roots override config roots.
  - [x] Invalid configs exit 2 with an actionable message.

### T-1.3 — Scaffold and documentation

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `d4_init.py` scaffolds `d4.config.yaml`.
  - [x] The manifest lists `tools/d4_config.py` and `d4.config.yaml`.
  - [x] Getting started, troubleshooting, quick reference, upgrading, and the
        linter contract document the config.

### T-1.4 — Config tests

- **Status:** done
- **Depends on:** T-1.1, T-1.2
- **Acceptance:**
  - [x] Loading, precedence, discovery, duplicate/invalid configs covered.
  - [x] Linter integration and CLI override covered.
  - [x] `python3 -m pytest tests/test_config.py -q` passes.

---

## Phase 2 — Cross-sidecar modelling

### T-2.1 — Registry loader

- **Status:** done
- **Depends on:** none
- **Acceptance:**
  - [x] `tools/d4_registry.py` loads `d4.registry.yaml`.
  - [x] System IDs, sidecar paths, optional version/ref, and duplicates are
        validated.
  - [x] Paths resolve relative to the registry file.
  - [x] Remote fetching is not performed.

### T-2.2 — Cross-system model validation

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] A target in another registered system resolves through
        `registry_entities`.
  - [x] Unregistered systems and missing target nodes fail with `D4-L004`.
  - [x] Cross-system sources are rejected.
  - [x] The compiler accepts syntactically valid cross-system targets and omits
        those edges from per-sidecar views.

### T-2.3 — Linter registry CLI

- **Status:** done
- **Depends on:** T-2.1, T-2.2
- **Acceptance:**
  - [x] `--registry` and `--no-registry` work.
  - [x] Registry sidecars are added to the lint run.
  - [x] Registry system IDs are checked against sidecar `system.id` values
        (`D4-L048`).
  - [x] Relationship identity is `(system.id, REL-ID)`.

### T-2.4 — Cross-system tests

- **Status:** done
- **Depends on:** T-2.2, T-2.3
- **Acceptance:**
  - [x] Cross-system resolution, unregistered systems, missing nodes, and
        cross-system sources covered.
  - [x] Same short `REL-ID` in different systems is allowed and warns
        (`D4-L049`).
  - [x] Compiler omission is covered.
  - [x] `python3 -m pytest tests/test_registry.py -q` passes.

### T-2.5 — Contract and docs

- **Status:** done
- **Depends on:** T-2.3
- **Acceptance:**
  - [x] Linter contract §3.2 documents the registry and identity rules.
  - [x] Compiler contract documents cross-system omission.
  - [x] Spec §7 points to the v1.1 tool contracts.
  - [x] Manifest and `scripts/check.sh` include `tools/d4_registry.py`.

### T-2.6 — EXT/PER scoping in registry runs

- **Status:** todo
- **Depends on:** T-2.3
- **Acceptance:**
  - [ ] Decide whether `EXT-*`/`PER-*` IDs are system-scoped or globally unique
        in registry runs.
  - [ ] Implement the chosen identity and annotation resolution.
  - [ ] Add negative tests for ambiguous short annotations.
  - [ ] Update the design and linter contract.

### T-2.7 — Qualified annotations

- **Status:** todo
- **Depends on:** T-2.6
- **Acceptance:**
  - [ ] Accept `@arch-rel: SYS-ID/REL-ID`.
  - [ ] Short annotations remain valid when unambiguous.
  - [ ] Ambiguous short annotations fail with an actionable diagnostic.
  - [ ] Annotation tests cover both forms.

### T-2.8 — Config root-to-sidecar mapping

- **Status:** todo
- **Depends on:** T-1.2, T-2.6
- **Acceptance:**
  - [ ] `d4.config.yaml` can associate roots with a sidecar/system.
  - [ ] Short annotations resolve within the mapped system.
  - [ ] Existing flat configs remain valid.

### T-2.9 — System-map target

- **Status:** todo
- **Depends on:** T-2.1
- **Acceptance:**
  - [ ] `d4_compile.py system-map` renders registered systems and cross-system
        edges.
  - [ ] Mermaid output is deterministic and carries registry provenance.
  - [ ] The linter validates system-map nodes and edges.
  - [ ] A golden fixture covers two systems with at least one cross-system edge.

### T-2.10 — Cross-system boundary audit

- **Status:** todo
- **Depends on:** T-2.9
- **Acceptance:**
  - [ ] Changed cross-system edges are reported.
  - [ ] The audit distinguishes external (`EXT-*`) from governed cross-system
        boundaries.
  - [ ] Tests cover changed and unchanged edges.

### T-2.11 — Migration guide

- **Status:** todo
- **Depends on:** T-2.9
- **Acceptance:**
  - [ ] A v1.0 project can add a registry without changing sidecars or
        annotations.
  - [ ] The guide explains local paths, CI checkout, and system-map generation.
  - [ ] The sidecar schema version remains `1.0`.

### T-2.12 — Additional system-map formats

- **Status:** todo
- **Depends on:** T-2.9
- **Acceptance:**
  - [ ] Add Draw.io, PlantUML, or Markdown only if the Mermaid system map proves
        useful.
  - [ ] Each added format has deterministic goldens.

---

## Done definition

- [ ] All Phase 1 and Phase 2 tasks are done with acceptance criteria checked.
- [ ] Existing v1.0 sidecars, IDs, annotations, and diagrams remain valid.
- [ ] The sidecar schema stays at `1.0` unless a structural change is accepted.
- [ ] Registry and config files have their own version policy.
- [ ] `./scripts/check.sh` passes.
