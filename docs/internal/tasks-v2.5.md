# Tasks: PLAN-D4-014 (v2.5)

**Status:** v2.5.0 released; pilot re-review requested
**Last updated:** 2026-12-19
**Plan:** [`plan-v2.5.md`](plan-v2.5.md)
**Decisions:** DEC-D4-083

## Summary

Adapter visual parity from data-platform reviews 049/050: one model, one
anatomy, one palette, one label truncation budget in all four renderers.
Reader profile, anatomy redesign, legends, fonts, and the generated-page
template are deferred to the next round with the pilot's re-review loop.

## Phase 1 — PlantUML parity

### T-1.1 — PlantUML tags, stereotypes, and anatomy

- **Status:** done
- **Depends on:** —
- **Acceptance:**
  - [x] `AddElementTag("d4_system", boundary palette)` applied to `System`
        (L1) and `System_Boundary`/focus boundary (L2/L3), `d4_deprecated`
        when the boundary is deprecated.
  - [x] `hide stereotype` emitted in the tag block — tag ids no longer leak
        as stereotype text (docker-verified).
  - [x] Element labels carry the four-part anatomy via creole
        (`[ID]` / `**title**` / `//stereotype//` / standards line) built from
        `node_parts`; the tech param is empty (docker-verified).
  - [x] Relationship labels: multi-line, truncated at
        `label_max_chars`/`label_max_lines`/`label_max_action_chars`;
        explicit arrow-label font from the theme.

## Phase 2 — Structurizr and Mermaid parity

### T-2.1 — Structurizr and Mermaid

- **Status:** done
- **Depends on:** —
- **Acceptance:**
  - [x] Structurizr element declarations carry an empty description
        positional (sidecar prose stays in the markdown node notes only);
        relationship labels truncated.
  - [x] Mermaid emits `style <boundary-alias> ...` with the `sysBoundary`
        palette for L2/L3 clusters; edge labels truncated with `<br/>`.
  - [x] Shared truncation lives in `d4_model.edge_label_lines`; Draw.io
        output is byte-identical (it already truncated).

## Phase 3 — Docs, tests, artifacts, release

### T-3.1 — Contract, decisions, changelog

- **Status:** done
- **Depends on:** T-1.1, T-2.1
- **Acceptance:**
  - [x] Compiler contract §6/§8/§9 updated; DEC-D4-083 recorded; CHANGELOG
        and spec changelog row added.

### T-3.2 — Tests and regenerated artifacts

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] Tests: mermaid style line + truncated labels; plantuml tag/hide/
        creole/arrow-font/truncation; structurizr empty description +
        truncation; drawio unchanged.
  - [x] Payment/minimal artifacts, theme-fixture and system-map goldens
        regenerated at `2.5.0`; docker render spikes recorded.
  - [x] `./scripts/check.sh` passes.

### T-3.3 — Release `v2.5.0` and adoption

- **Status:** done
- **Depends on:** T-3.2
- **Acceptance:**
  - [x] Version strings, changelog, spec, manifest, and schema descriptions
        agree on `2.5.0`.
  - [x] Full gate and tag CI pass.
  - [x] Tag and GitHub Release published.
  - [ ] Comms 039 acknowledges 049/050 with the triage and staged plan;
        pilot evidence updated.

---

## Done definition

- [x] All tasks done or explicitly deferred.
- [x] One model, one anatomy, one palette, one label budget in all adapters.
- [x] Spec/docs/artifacts/goldens/tests are updated.
- [x] `./scripts/check.sh` passes.
- [x] `v2.5.0` tagged and released: <https://github.com/PaulKirwan/d4-docs/releases/tag/v2.5.0>
