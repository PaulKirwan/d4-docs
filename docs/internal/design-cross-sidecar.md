# Design: Cross-Sidecar and Multi-Repository Modelling

**Status:** Accepted for implementation — see
[DEC-D4-027](decisions.md#dec-d4-027--cross-sidecar-model-and-relationship-identity)
**Date:** 2026-12-12
**Plan:** [`plan-v1.1.md`](plan-v1.1.md) (Phase 2)
**Decision requested:** D2 (model) and D3 (identity) in
[`plan-v1.1.md`](plan-v1.1.md#6-decisions-required-before-implementation)
**Related:** [D4 specification](../specification.md) ·
[Compiler contract](../compiler.md) · [Linter contract](../linter.md) ·
[DEC-D4-022](decisions.md#dec-d4-022--review-dispositions-and-v11-priorities) ·
[Pilot evidence](pilot-data-platform.md)

---

## 1. Problem

v1.0 requires every relationship endpoint to resolve inside one sidecar. Real
systems span repositories and bounded contexts. Teams either force everything
into one giant sidecar or model the other system as `EXT-*`, losing
traceability and ownership.

The independent review calls this a critical gap. The v1.0 backlog assumed the
fix was system-namespaced relationship IDs. That would break every existing
relationship and force a schema-major migration. This proposal argues for a
smaller, backward-compatible model.

## 2. Requirements

1. Each repository owns its sidecar; no central edit bottleneck.
2. Cross-repository relationships are declared, validated, and reviewable.
3. Identity remains stable across repositories and releases.
4. Existing v1.0 sidecars, IDs, annotations, and diagrams remain valid.
5. The linter must detect unresolved systems, unresolved endpoints, duplicates,
   and ownership violations.
6. The compiler must remain deterministic.
7. No remote fetching or network access inside the linter.
8. AI agents must be able to resolve a reference without guessing.

## 3. Options considered

### 3.1 Relationship placement

| Option | Description | Assessment |
| :--- | :--- | :--- |
| Consumer declares | The source system declares its outbound dependency to a target node | Recommended — matches ownership and existing relationship direction |
| Provider declares | The target system declares inbound dependencies | Rejected — providers do not own their consumers |
| Central registry declares | A registry file owns cross-system edges | Rejected as the default — creates an edit bottleneck; may be useful for system-level contracts later |
| Both sides declare | Either side may declare; linter deduplicates | Rejected — ambiguity and duplicate-edge rules |

### 3.2 Identity

| Option | Description | Assessment |
| :--- | :--- | :--- |
| System-prefixed `REL-*` | `REL-SYS-PAY-API-INVOICE-01` | Breaking; long; migration for every relationship |
| Namespace field | `system: SYS-PAY` plus short `REL-*` | Additive, but adds a field to every relationship |
| Implicit system namespace | The sidecar's `system.id` namespaces its relationship IDs | Recommended — no field, no ID rewrite |
| Qualified reference only | `SYS-PAY/REL-API-INVOICE-01` at reference sites | Recommended as the cross-repo reference form, alongside short local annotations |

### 3.3 Registry vs federation

| Option | Description | Assessment |
| :--- | :--- | :--- |
| Registry file | A `d4.registry.yaml` maps system IDs to sidecar paths and optional pins | Recommended for v1.1 |
| Recursive imports | Each sidecar imports other sidecars | Rejected — cycles, trust, and ordering complexity |
| Central mega-sidecar | Merge all systems | Rejected — defeats ownership and scale |
| Registry plus local paths | The registry lists local paths; CI checks out dependencies before linting | Recommended — linter stays offline and deterministic |
| Registry plus remote fetch | Linter clones or downloads sidecars | Rejected for v1.1 — security, caching, and reproducibility concerns |

## 4. Recommended model

**A registry of independently owned sidecars, with implicit system namespacing
and consumer-owned cross-system relationships.**

- Each sidecar remains authoritative for its own `system.id`, nodes, and
  relationships.
- A sidecar may declare a relationship whose `target` is a fully qualified node
  in another registered system, for example
  `SYS-BILLING.CNT-INVOICE`.
- The declaring sidecar's `system.id` is the namespace for its relationship IDs.
  Global relationship identity is `(system.id, REL-ID)`, not a new string form.
- A `d4.registry.yaml` lists the systems and sidecars. The linter resolves
  cross-system targets through it.
- The registry contains local paths only in v1.1; CI checks out the sidecars
  before linting. A separate future tool may materialise remote pins.
- Existing per-sidecar diagrams remain unchanged. A new registry-level
  system-map view shows cross-system edges (Phase 2c).

### 4.1 Registry example

```yaml
# d4.registry.yaml
registry_version: "1.0"

systems:
  - id: SYS-PAY
    sidecar: systems/pay/system.arch.yaml
    version: "1.0.0"
  - id: SYS-BILLING
    sidecar: systems/billing/system.arch.yaml
    version: "1.2.0"
```

- `id` must match the sidecar's `system.id`.
- `sidecar` resolves relative to the registry file.
- `version` and optional `ref` are informational pins for review.
- Duplicate system IDs, duplicate sidecar paths, and missing files are errors.
- A registry is optional for single-system repositories.

### 4.2 Cross-system relationship example

In `systems/pay/system.arch.yaml`:

```yaml
relationships:
  - id: REL-API-INVOICE-01
    source: SYS-PAY.CNT-API
    target: SYS-BILLING.CNT-INVOICE
    label: Request invoice
    protocol: HTTPS / JSON
    data_classification: internal: invoice request
```

Rules:

- `source` must belong to the declaring sidecar's system.
- `target` may belong to the declaring system or another registered system.
- The target system is derived from the `SYS-*` prefix of the target node ID.
- If the target system is not in the registry, the relationship is unresolved
  (`D4-L004` or a new cross-system code).
- The target node must exist in the target sidecar.
- The relationship ID remains local to the declaring sidecar. Its global
  identity is `SYS-PAY/REL-API-INVOICE-01`.
- Cross-system edges are not `EXT-*` edges. `EXT-*` remains reserved for
  systems outside D4 governance.
- Self-edges and cycles between systems are allowed at the graph level; a
  relationship from a system to itself is not a cross-system edge.

### 4.3 Identity and annotations

- Node IDs are already globally qualified for containers and components:
  `SYS-PAY.CNT-API`, `SYS-PAY.CNT-API.CMP-ROUTER`. `EXT-*` and `PER-*` are
  global names in the registry run.
- Relationship IDs remain short. The owning system supplies the namespace.
- Existing annotations remain valid:
  `@arch-id: SYS-PAY.CNT-API`, `@arch-rel: REL-API-INVOICE-01`.
- For cross-repository references and multi-system lint runs, a qualified
  annotation is also accepted:
  `@arch-rel: SYS-PAY/REL-API-INVOICE-01`.
- A short `@arch-rel` that matches multiple systems is an ambiguity error; the
  fix is the qualified form or a `--system` context.
- The linter's duplicate check changes from "REL IDs unique across every
  sidecar" to "REL IDs unique within a system; global identity is
  `(system.id, REL-ID)`". This relaxes a v1.0 constraint without invalidating
  existing models. Node IDs remain globally unique.

## 5. Validation model

### 5.1 Registry validation

| Check | Failure |
| :--- | :--- |
| `registry_version` supported | configuration error |
| Unique system IDs | error |
| Unique sidecar paths | error |
| Sidecar file exists and loads | error |
| Sidecar `system.id` matches the registry entry | error |
| Optional `version`/`ref` is a string | configuration error |

### 5.2 Model validation

When a registry is supplied, the linter loads every listed sidecar and builds:

- a global node registry keyed by node ID;
- a relationship registry keyed by `(system.id, REL-ID)`;
- a system map from `system.id` to sidecar path.

Checks:

- Every relationship `source` resolves inside the declaring sidecar.
- A `target` with the declaring system prefix resolves inside the same sidecar.
- A `target` with another system prefix resolves through the registry.
- A cross-system target node exists in the target sidecar.
- The target system is registered.
- No duplicate node IDs across the registry.
- No duplicate relationship identity within a system.
- No cross-system edge to an unregistered `SYS-*` prefix.
- `EXT-*` and `PER-*` remain external/person endpoints, not registry lookups.

### 5.3 Annotation and diagram checks

- Annotation checks run per sidecar and per configured root. v1.1 config may map
  roots to sidecars to keep short annotations unambiguous.
- Qualified annotations are accepted anywhere; short annotations are accepted
  when unique.
- Existing per-sidecar diagram checks validate only the edges that belong to
  that sidecar. Cross-system edges are not required in L1/L2/L3 artifacts.
- A new registry-level system-map target validates cross-system edges.

## 6. Rendering and the system map

### 6.1 Existing views

v1.1 keeps L1/L2/L3 semantics per sidecar. A cross-system edge is not rendered
in those views by default. This avoids changing the visual contract and every
golden. The per-sidecar L1 remains the context of that system, not an enterprise
context.

### 6.2 New `system-map` view

Add a registry-level generated view:

```bash
python3 tools/d4_compile.py system-map \
  --registry d4.registry.yaml \
  --target mermaid \
  --out architecture/system-map.mmd
```

- Nodes: every registered system, rendered as a system boundary/black box.
- Edges: aggregated cross-system relationships, grouped by
  `(source_system, target_system, sync)`, with all constituent
  `SYS/REL` identities in the label.
- Deterministic sorting and provenance header, using a registry hash instead of
  a sidecar hash.
- Mermaid first. Draw.io, PlantUML, Structurizr, and Markdown can follow if the
  Mermaid view proves useful.
- The linter validates the system map against the registry and the sidecars.

### 6.3 Boundary audit

Cross-system edges are governance boundaries. Changes should be reviewable even
when they are not `EXT-*` trust boundaries.

- Report changed cross-system edges in the boundary audit.
- Use a distinct diagnostic/severity from `EXT-*` changes, or reuse the
  existing boundary advisory with a `scope: cross-system` label.
- Do not automatically treat a cross-system edge as a security failure; it is an
  ownership/contract review trigger.

## 7. Compatibility and migration

| Concern | Impact |
| :--- | :--- |
| Existing sidecars | Valid unchanged; no new required fields |
| Existing relationship IDs | Valid unchanged; namespaced by `system.id` |
| Existing annotations | Valid unchanged; qualified form is additive |
| Existing diagrams | Unchanged; cross-system edges are not injected into L1/L2/L3 |
| Schema `1.0` | No structural change; only descriptions mention registered sidecars |
| Single-system repos | No registry required; behavior is unchanged |
| Multi-system repos | Add `d4.registry.yaml` and cross-system targets |

This is a **minor** release, not a schema-major break. If the implicit namespace
proves insufficient, a later major release can add explicit system-prefixed
`REL-*` strings with a migration tool.

## 8. Schema and version impact

- **Sidecar schema:** no new required fields. The `source`/`target` descriptions
  change from "same sidecar" to "same sidecar or a registered sidecar". The
  existing CNT/CMP patterns already accept fully qualified IDs.
- **Registry schema:** new file, versioned independently as
  `registry_version: "1.0"`.
- **Spec:** add a v1.1 section or a separate contract for cross-sidecar
  modelling. The v1.0 spec remains the baseline.
- **Linter contract:** update identity, resolution, annotation qualification,
  and system-map checks.
- **Compiler contract:** add the `system-map` mode; existing modes unchanged.
- **Versioning:** release as v1.1.0; schema major remains 1. Keep
  `schema_version: "1.0"` in sidecars unless a structural change is added.

## 9. Implementation phases

| Phase | Work | Exit criterion |
| :--- | :--- | :--- |
| 2a | Registry loader, model validation, cross-system resolution | Two sidecars resolve a declared edge; unresolved system/node/ownership errors are covered |
| 2b | Qualified annotations and config-to-sidecar root mapping | Multi-system annotation ambiguity is detected; short annotations still work in single-system repos |
| 2c | `system-map` Mermaid target and linter validation | Deterministic system map golden; registry hash provenance |
| 2d | Cross-system boundary audit and migration guide | Changed cross-system edges reported; v1.0 models remain unchanged |
| 2e | Other system-map targets, if justified | Only after 2c proves useful |

## 10. Open questions

1. Should the registry live at the repository root, in a parent workspace, or be
   passed explicitly? Recommendation: `d4.registry.yaml` at the workspace root,
   explicit `--registry` in CI, auto-discovery next to the registry consumer.
2. Should registry entries support remote `repo`/`ref` pins in v1.1? Recommendation:
   document the shape but do not fetch; CI materialises local paths.
3. Should per-sidecar L1 eventually render governed systems as collapsed nodes?
   Recommendation: defer until the system map proves insufficient.
4. Should cross-system relationships be visible in `EXT-*`-style red? Recommendation:
   use a distinct governance style, not the external trust style.
5. Should qualified annotations use `SYS-PAY/REL-...` or a separate
   `@arch-rel-system` field? Recommendation: the slash form is compact and
   readable.
6. Should the linter accept a `--system` context to resolve short annotations?
   Recommendation: yes, but only after config-to-sidecar root mapping exists.

## 11. Rejected alternatives

- **System-prefixed `REL-*` strings in v1.1:** breaks every existing relationship
  and annotation; the implicit namespace solves the same problem additively.
- **One global sidecar:** destroys repository ownership and does not scale.
- **Linter fetches remote sidecars:** makes linting network-dependent,
  non-deterministic, and a supply-chain risk.
- **Cross-system edges in every per-sidecar L1:** changes the visual contract and
  every golden; use the system map first.

## 12. Decision

Accepted as D2/D3 in
[DEC-D4-027](decisions.md#dec-d4-027--cross-sidecar-model-and-relationship-identity):

- **D2:** registry of independently owned sidecars; consumer-owned cross-system
  relationships; local paths only in v1.1.
- **D3:** implicit `system.id` namespace for relationship IDs; qualified
  `SYS-ID/REL-ID` annotations for cross-repository references; no REL string
  rewrite.

Phase 2a is implemented in the registry loader and linter resolution. Phase 2b
must decide whether `EXT-*`/`PER-*` IDs become system-scoped in registry runs;
the v1.0 global-uniqueness rule is still applied to them in Phase 2a.
