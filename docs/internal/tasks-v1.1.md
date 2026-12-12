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
| 3 — Annotation preflight and discovery | 2 | 2 |
| 5 — Presentation and publishing | 8 | 8 |
| 6 — Positioning and release | 2 | 2 |
| **Total (listed)** | **28** | **21** |

Phase 2b–2e and Phase 4 are deferred to v1.2 by DEC-D4-032; their task rows
remain visible for planning but are not v1.1 release blockers. v1.2 execution is
tracked in [`tasks-v1.2.md`](tasks-v1.2.md).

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

## Phase 3 — Annotation preflight and discovery

### T-3.1 — Doctor preflight

- **Status:** done
- **Depends on:** DEC-D4-031
- **Acceptance:**
  - [x] `tools/d4_doctor.py` reports config, docs_dir, theme, roots, active
        entities, annotation coverage, and missing artifacts.
  - [x] Missing roots, missing annotations, and empty roots produce actionable
        output.
  - [x] Exit codes are `0` clean, `1` issues, `2` usage/config error.
  - [x] Human and `--json` output are covered by tests.

### T-3.2 — Discovery spike report

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] [`discovery-spike-v1.1.md`](discovery-spike-v1.1.md) records what
        source/API/IaC inputs can be inferred reliably.
  - [x] False-positive and human-review boundaries are documented.
  - [x] No production discovery is merged without a separate decision.

---

## Phase 5 — Presentation and publishing

### T-5.1 — Theme token model and default theme

- **Status:** done
- **Depends on:** DEC-D4-026, DEC-D4-028
- **Acceptance:**
  - [x] Default theme tokens reproduce the current spec §4.1 palette, anatomy,
        edge styles, and status modifiers.
  - [x] Themeable tokens are separated from semantic invariants.
  - [x] Unknown theme tokens fail validation.
  - [x] A theme reference is valid against `schema/d4-theme.schema.json`.

### T-5.2 — Theme loader and config integration

- **Status:** done
- **Depends on:** T-5.1
- **Acceptance:**
  - [x] `tools/d4_theme.py` loads `d4.theme.yaml`, applies `extends: default`,
        and resolves overrides deterministically.
  - [x] `d4.config.yaml` supports `theme: ./themes/acme.yaml`.
  - [x] CLI `--theme` can override the config for one run.
  - [x] Missing/invalid theme files exit with an actionable error.

### T-5.3 — Apply themes to every adapter

- **Status:** done
- **Depends on:** T-5.2
- **Acceptance:**
  - [x] Mermaid, Draw.io, PlantUML, Structurizr, and Markdown consume the
        resolved theme.
  - [x] Unsupported tokens warn instead of being ignored silently.
  - [x] The default theme leaves existing goldens byte-identical.
  - [x] A custom theme changes colors/fonts without changing IDs or topology.

### T-5.4 — Theme provenance and linter drift

- **Status:** done
- **Depends on:** T-5.2
- **Acceptance:**
  - [x] Provenance includes `theme-name` and `theme-sha256` for custom themes.
  - [x] The linter recomputes the theme hash and reports `D4-L053` when the
        artifact theme is missing or does not match the configured theme.
  - [x] The default theme keeps the v1.0 header and existing goldens valid.
  - [x] Semantic invariant checks remain separate from the theme hash; T-5.5
        covers the failure fixture.

### T-5.5 — Theme tests and fixture

- **Status:** done
- **Depends on:** T-5.3, T-5.4
- **Acceptance:**
  - [x] A custom-theme fixture exercises every visual class.
  - [x] Goldens cover Mermaid, Draw.io, and PlantUML custom themes, plus an L3
        Mermaid view for components.
  - [x] A broken theme (low contrast or locked semantic token) fails with a
        clear diagnostic.

### T-5.6 — Configurable documentation root

- **Status:** done
- **Depends on:** T-5.2
- **Acceptance:**
  - [x] `d4.config.yaml` supports `docs_dir` (default `docs`), including
        `.d4-docs`.
  - [x] Render targets support the `{docs}` token; compiler, linter, and
        `compile-all.py` resolve it against the project root.
  - [x] `d4_init.py --docs-dir` scaffolds into `.d4-docs/` without breaking
        existing projects.
  - [x] Migration from `docs/` to `.d4-docs/` is opt-in and documented.

### T-5.7 — Zensical publishing guide and template

- **Status:** done
- **Depends on:** T-5.6
- **Acceptance:**
  - [x] `docs/publishing.md` documents a minimal `zensical.toml` with
        `docs_dir`, `nav`, Mermaid fences, and link validation.
  - [x] `templates/publishing/zensical.toml` is versioned and pinned to
        `zensical/zensical:0.1.6`.
  - [x] The guide covers local build, CI build, and static-site publishing.
  - [x] The build script and CI snippet are pinned and documented.

### T-5.8 — Navigation helper and CI docs build

- **Status:** done
- **Depends on:** T-5.7
- **Acceptance:**
  - [x] `scripts/check-docs-nav.py` validates Zensical `docs_dir` and that every
        D4 Markdown page and architecture index is reachable from `nav`.
  - [x] The helper fails on missing pages and unresolved nav entries.
  - [x] CI builds the docs site with the pinned image and link validation.
  - [x] Tests cover valid, hidden-docs, missing-page, mismatch, and broken-nav
        cases.

---

## Phase 6 — Positioning and release

### T-6.1 — Apply architecture-assurance messaging

- **Status:** done
- **Depends on:** Phase 5
- **Acceptance:**
  - [x] README and release notes use the architecture governance/traceability
        framing without overclaiming v1.1 evidence.
  - [x] The documentation-first explanation remains available.

### T-6.2 — Release `v1.1.0`

- **Status:** done
- **Depends on:** all v1.1 phases
- **Acceptance:**
  - [x] Changelog, version strings, schema/registry/theme versions agree.
  - [x] `./scripts/check.sh` passes; release tag CI passes.
  - [x] Tag and GitHub Release published.

---

## Done definition

- [ ] All Phase 1 and Phase 2 tasks are done with acceptance criteria checked.
- [ ] Existing v1.0 sidecars, IDs, annotations, and diagrams remain valid.
- [ ] The sidecar schema stays at `1.0` unless a structural change is accepted.
- [ ] Registry and config files have their own version policy.
- [ ] `./scripts/check.sh` passes.
