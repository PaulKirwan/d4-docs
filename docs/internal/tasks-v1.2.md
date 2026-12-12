# Tasks: PLAN-D4-003 (v1.2)

**Status:** in-progress
**Last updated:** 2026-12-12
**Plan:** [`plan-v1.2.md`](plan-v1.2.md)
**Decisions:** DEC-D4-033, DEC-D4-034, DEC-D4-035
**Related:** [Specification](../specification.md) · [Compiler contract](../compiler.md) · [Linter contract](../linter.md)

## Summary

| Phase | Tasks | Done |
| :--- | ---: | ---: |
| 1 — System-scoped entities and annotations | 4 | 4 |
| 2 — System map and cross-system audit | 5 | 0 |
| 3 — Interop and contracts | 0 | 0 |
| 4 — Release v1.2 | 2 | 0 |
| **Total (listed)** | **11** | **4** |

Phase 3 tasks will be added after D5/D6 are accepted.

---

## Phase 1 — System-scoped entities and annotations

### T-1.1 — EXT/PER system identity

- **Status:** done
- **Depends on:** DEC-D4-033
- **Acceptance:**
  - [x] Node identity for EXT/PER is `(system.id, ID)`.
  - [x] Duplicate EXT/PER within one system still fails.
  - [x] Cross-system reuse of the same EXT/PER ID passes.
  - [x] Single-system models and diagrams are unchanged.
  - [x] Registry and linter tests cover both cases.

### T-1.2 — Qualified annotations and ambiguity

- **Status:** done
- **Depends on:** T-1.1, DEC-D4-034
- **Acceptance:**
  - [x] `@arch-id: SYS-ID/ID` and `@arch-rel: SYS-ID/REL-ID` are accepted.
  - [x] Short annotations remain valid when exactly one system owns the ID.
  - [x] Ambiguous short annotations fail with `D4-L054`.
  - [x] IaC tags accept the qualified form.
  - [x] Scanner/ghost/orphan tests cover both forms.

### T-1.3 — Root-to-sidecar mapping

- **Status:** done
- **Depends on:** T-1.2
- **Acceptance:**
  - [x] `d4.config.yaml` sidecar `src`/`tests`/`iac` roots are scanned per
        system.
  - [x] Test names resolve through the mapped test root.
  - [x] Shared roots fall back to registry ownership and report ambiguity.
  - [x] CLI roots override config roots for all sidecars.

### T-1.4 — Multi-system fixture and migration notes

- **Status:** done
- **Depends on:** T-1.2, T-1.3
- **Acceptance:**
  - [x] A two-system fixture shares at least one EXT/PER name.
  - [x] Qualified and short annotations are both covered.
  - [x] Single-system v1.0/v1.1 fixtures still pass.
  - [x] Upgrade guidance explains when qualification is required.

---

## Phase 2 — System map and cross-system audit

### T-2.1 — System-map command and Mermaid output

- **Status:** todo
- **Depends on:** Phase 1
- **Acceptance:**
  - [ ] `d4_compile.py system-map --registry ... --target mermaid --out ...`.
  - [ ] Nodes are registered systems; edges aggregate cross-system flows.
  - [ ] Labels include every constituent `SYS/REL` identity.
  - [ ] Output is deterministic and carries registry provenance.

### T-2.2 — System-map provenance

- **Status:** todo
- **Depends on:** T-2.1
- **Acceptance:**
  - [ ] Header includes `registry-sha256`, system/edge counts, target, generator.
  - [ ] No sidecar hash is presented as the map's drift authority.
  - [ ] Re-running the map on the same registry is byte-identical.

### T-2.3 — Linter system-map validation

- **Status:** todo
- **Depends on:** T-2.1
- **Acceptance:**
  - [ ] `--system-map path` validates a map against the registry.
  - [ ] Missing/extra system nodes and edges fail (`D4-L040`–`L043` reuse).
  - [ ] The check does not alter per-sidecar diagram validation.

### T-2.4 — Cross-system boundary audit

- **Status:** todo
- **Depends on:** T-2.1
- **Acceptance:**
  - [ ] Changed cross-system edges are reported with source/target systems.
  - [ ] The audit distinguishes `EXT-*` trust boundaries from governed
        cross-system boundaries.
  - [ ] `--fail-on-boundary` composes with the existing external-boundary gate.
  - [ ] Codes and semantics are recorded in `linter.md`.

### T-2.5 — System-map goldens and scale test

- **Status:** todo
- **Depends on:** T-2.1, T-2.3
- **Acceptance:**
  - [ ] Golden covers at least two systems and sync/async edges.
  - [ ] A larger registry fixture proves deterministic output.
  - [ ] Per-sidecar L1/L2/L3 goldens remain unchanged.

---

## Phase 3 — Interop and contracts

TBD after D5/D6.

---

## Phase 4 — Release v1.2

### T-4.1 — Release preparation

- **Status:** todo
- **Depends on:** Phases 1–3
- **Acceptance:**
  - [ ] Version strings, changelog, and contract versions agree.
  - [ ] Migration notes cover EXT/PER scoping, qualified annotations, roots,
        and interop.
  - [ ] `./scripts/check.sh` passes.

### T-4.2 — Tag and publish `v1.2.0`

- **Status:** todo
- **Depends on:** T-4.1
- **Acceptance:**
  - [ ] Annotated tag and GitHub Release exist.
  - [ ] Fresh clone at the tag passes the gate.
  - [ ] Release notes state included and deferred scope.

---

## Done definition

- [ ] All v1.2 tasks done or explicitly deferred.
- [ ] Single-system v1.0/v1.1 models remain valid.
- [ ] Multi-system fixtures prove identity, annotations, and system map.
- [ ] Sidecar schema remains `1.0` unless a separate migration decision is
      accepted.
- [ ] `./scripts/check.sh` passes.
