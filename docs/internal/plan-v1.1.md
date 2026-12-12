# Plan: D4 v1.1 — Configuration, Multi-Repository Modelling, and Friction Reduction

**Plan ID:** PLAN-D4-002
**Status:** complete — v1.1.0 released 2026-12-12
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

The v1.1 scope is complete and released as `v1.1.0`. Multi-repository
visualization and interop are deferred to v1.2 by DEC-D4-032; see
[`plan-v1.2.md`](plan-v1.2.md).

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
- Interoperability: model export/import with Structurizr/LikeC4 where feasible
  (deferred to v1.2 by DEC-D4-032).
- Relationship contracts for OpenAPI/AsyncAPI-style interfaces, if the model
  decision is accepted (deferred to v1.2 by DEC-D4-032).
- A diagram theme system: a built-in default theme plus project/in-house theme
  overrides that preserve the semantic visual contract.
- A configurable documentation root (default `docs/`, with `.d4-docs/` as the
  isolation option) for generated pages and the published site.
- Zensical publishing guidance and a project template: `zensical.toml`, Mermaid
  fences, link validation, navigation generation, and a pinned build image.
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

**Status:** Phase 2a implemented on `main`. Phase 2b–2e are deferred to v1.2 by
DEC-D4-032; v1.1 ships registry validation only.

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

**Status:** D4 accepted in DEC-D4-031; preflight implementation in T-3.1.
Discovery remains a documented spike (T-3.2).

**Verification:** doctor output explains the data-platform false-error case;
spike report records what can and cannot be inferred reliably.

### Phase 4 — Interop and contracts (Medium)

**Problem:** D4 models cannot move cleanly to established tools, and
relationships do not carry machine-verifiable interface contracts.

**Changes:**

- Export/import mapping for Structurizr DSL and, if feasible, LikeC4.
- Optional relationship `contract` fields for OpenAPI/AsyncAPI references.
- Schema version and migration notes for any new fields.

**Status:** deferred to v1.2 by DEC-D4-032.

**Verification:** round-trip a reference model without losing traceability IDs;
contract references validate; deterministic output remains stable.

### Phase 5 — Presentation, docs folder, and Zensical publishing (Medium)

**Problem:** D4's visual contract is fixed, so teams cannot match an in-house
style. Generated pages assume `docs/`, and there is no documented publishing
path. The data-platform pilot already builds a Zensical site from D4-generated
pages, which proves the workflow but leaves it undocumented and unautomated.

**Status:** complete. Theme model (DEC-D4-028), documentation root (DEC-D4-029),
and Zensical support depth (DEC-D4-030) are accepted; T-5.1–T-5.8 are
implemented, including the guide, pinned template, nav validator, and CI build
pattern.

**Changes:**

- Add a theme layer with a built-in `default` theme (the current spec §4.1
  palette and anatomy) and a project theme file, for example `d4.theme.yaml`.
  `d4.config.yaml` references the theme with `theme: ./themes/acme.yaml`.
- Define which tokens are themeable: palette, typography, spacing, node size,
  border/edge styles, and optional shapes. Preserve semantic invariants:
  cross-boundary alert styling, async dashes, planned/deprecated suffixes, ID
  badges, and the four-part anatomy.
- Add `tools/d4_theme.py`, apply the resolved theme consistently across Mermaid,
  Draw.io, PlantUML, Structurizr, and Markdown, and add `theme-name` /
  `theme-sha256` to provenance. The linter recomputes the theme hash.
- Add `docs_dir` to `d4.config.yaml` (default `docs/`; `.d4-docs/` for projects
  that want generated docs isolated from hand-written docs). Define whether it
  rebases render outputs or only controls the scaffold/publishing helper; keep
  v1.0 projects working without changes.
- Add `docs/publishing.md` and `templates/publishing/zensical.toml` for
  Zensical: `docs_dir`, `nav`, Mermaid custom fences, `invalid_links` /
  `invalid_link_anchors`, pinned `zensical/zensical:0.1.6` build image, and a
  CI job example.
- Add a navigation helper that derives the Zensical `nav` entries from the
  sidecar render targets, or documents the manual equivalent.
- Add a custom-theme fixture that changes colors and fonts but keeps every
  semantic check green.

**Verification:** the default theme reproduces existing goldens; the custom
theme changes appearance without breaking status/cross-boundary checks; a
Zensical build validates generated pages and links; `docs_dir` migration is
opt-in and documented.

### Phase 6 — Positioning and release (Low)

- Apply the architecture-assurance framing to README, release notes, and the
  portable skill.
- Tag `v1.1.0` only after the phases above pass their gates.

**Status:** complete. `v1.1.0` tagged and released 2026-12-12; DEC-D4-032 records
the included/deferred scope.

## 5. Work breakdown

Executed via [`tasks-v1.1.md`](tasks-v1.1.md). Each task names its schema,
compiler/linter, or docs impact and its verification command. Phase 3 and Phase 4
tasks will be added after their decisions are accepted.

## 6. Decisions required before implementation

| ID | Decision | Options | Impact |
| :--- | :--- | :--- | :--- |
| D1 | `d4.config.yaml` shape and precedence | **accepted** — top-level plus per-sidecar roots, CLI override, auto-discovery (DEC-D4-026) | tool-level; schema unchanged |
| D2 | Cross-sidecar model | **accepted** — registry of independently owned sidecars; consumer-owned edges; local paths only (DEC-D4-027) | sidecar schema unchanged; new registry file |
| D3 | Cross-sidecar ID grammar | **accepted** — implicit `system.id` namespace; qualified `SYS-ID/REL-ID` annotations; no REL rewrite (DEC-D4-027) | additive; no migration |
| D4 | Discovery scope | **accepted** — preflight `d4 doctor`; source/API discovery stays a documented spike (DEC-D4-031) | tool-level; no model inference |
| D5 | Interop direction | deferred to v1.2 (DEC-D4-032) | contract surface |
| D6 | Contract fields | deferred to v1.2 (DEC-D4-032) | schema |
| D7 | Positioning | **accepted** — architecture governance/traceability framing applied in README and release messaging | docs/skill |
| D8 | Theme model | **accepted** — separate `d4.theme.yaml` referenced by config; built-in default; semantic invariants locked (DEC-D4-028) | compiler/linter/spec/goldens |
| D9 | Documentation root | **accepted** — `docs_dir` default `docs/`; explicit `{docs}` token in render outputs; `.d4-docs/` opt-in (DEC-D4-029) | initializer/compiler/config |
| D10 | Zensical support | **accepted** — guide, pinned template, nav validator, CI pattern; no site generator (DEC-D4-030) | docs/CI/template |

## 7. Gate and sequencing

- **Release gate:** `v1.0.0` was tagged; all v1.1 included phases pass their
  gates. Deferred items are recorded in DEC-D4-032.
- Phase 1 (config) and Phase 2a (registry validation) are implemented.
- Phase 2b–2e and Phase 4 are v1.2 work.
- Phase 3 (doctor/report), Phase 5 (presentation/publishing), and Phase 6
  (positioning/release) are complete.

## 8. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| `d4.config.yaml` becomes a second source of truth | M | H | Define precedence; config holds paths and defaults, not model semantics |
| Cross-sidecar IDs create migration churn | H | H | Write the migration and compatibility note before implementation; consider a compatibility mode |
| Discovery produces false architectural claims | H | H | Treat discovery as evidence for review, not authority; keep human approval |
| Interop round-trip loses traceability | M | M | Use the reference example as a round-trip fixture; assert ID preservation |
| A custom theme hides cross-boundary, async, or lifecycle semantics | M | H | Define semantic invariants; linter checks required contrast/modifiers; default theme goldens |
| `docs_dir` migration breaks existing links or render paths | M | H | Default to `docs/`; make `.d4-docs/` opt-in; migration guide and link check |
| Zensical version or config drift | M | M | Pin `zensical/zensical:0.1.6`; build in CI; keep the template versioned with D4 |
| v1.1 scope delays adoption feedback | M | M | Ship Phase 1 first; keep each phase independently useful |
| Positioning outruns the evidence | M | M | Apply messaging after the v1.1 evidence, not before |

## 9. Progress log

Create `progress-v1.1.md` when implementation starts. Until then, record planning
updates in [`progress-v1.md`](progress-v1.md).
