# D4 Traceability and Drift Linter Contract

**Status:** Definitive — v2.14.0
**Date:** 2026-12-05
**Owner:** Architecture
**Normative spec:** [specification.md](specification.md)
**Implementation target:** `d4_linter.py`
**Related:** [Documentation index](README.md) · [Compiler contract](compiler.md) · [Tooling reference](tooling.md) · [Implementation plan](internal/plan-v1.md) · [Tasks](internal/tasks-v1.md) · [Decision log](internal/decisions.md)

> **Implementation status:** implemented as of 2026-12-05 — the root-level
> script implements this contract (plan-v1.md Phase 3) and is covered by
> `tests/test_linter.py` and the CI gate in `.github/workflows/d4.yml`.

---

## 1. Purpose

The linter is the CI gate that proves the sidecar, diagrams, and code annotations
agree. It validates the model, enforces the status matrix, checks diagram contents
in both directions, verifies content-hash provenance, and audits cross-boundary
changes.

## 2. CLI contract

```bash
python3 d4_linter.py \
  --arch path/to/system.arch.yaml \
  [--arch path/to/other.arch.yaml ...] \
  --src path/to/src [--src path/to/more-src ...] \
  [--tests path/to/tests ...] \
  [--iac path/to/iac ...] \
  [--schema schema/d4-arch.schema.json] \
  [--base-ref origin/main] \
  [--changed-files changed.txt] \
  [--fail-on-boundary] \
  [--security-label security-reviewed] \
  [--strict-tickets] \
  [--strict-drift] \
  [--config path/to/d4.config.yaml] \
  [--no-config] \
  [--theme path/to/d4.theme.yaml] \
  [--registry path/to/d4.registry.yaml] \
  [--no-registry] \
  [--system-map path/to/system-map.mmd] \
  [--views path/to/d4.views.yaml] \
  [--json]
```

Rules:

- `--arch` is repeatable and MAY be a glob. Each match is a separate sidecar.
- `--src`, `--tests`, and `--iac` are repeatable. All configured roots are scanned
  for all sidecars. Explicit CLI roots override the corresponding
  `d4.config.yaml` list.
- `--config` loads default roots from a D4 config file. If it is omitted, the
  linter looks for `d4.config.yaml` next to the sidecar(s); multiple distinct
  files are a configuration error. `--no-config` disables auto-discovery.
- `--theme` selects the diagram theme for theme drift checks; it overrides the
  `theme` in `d4.config.yaml`. Theme application is v1.1 (T-5.3/T-5.4).
- `--registry` loads a `d4.registry.yaml` and all sidecars it lists, enabling
  cross-system relationship resolution. If it is omitted, the linter looks for
  `d4.registry.yaml` next to the sidecar(s); multiple distinct files are a
  configuration error. `--no-registry` disables auto-discovery.
- `--system-map` validates a registry-level system-map artifact against the
  loaded registry. It checks the `registry-sha256` header, expected systems, and
  expected `SYS-ID/REL-ID` edges using `D4-L020` and `D4-L040`–`L043`.
- `--views` loads `d4.views.yaml` and validates every named view as a render
  target over its filtered model. A view that references an unloaded sidecar is
  `D4-L060`. If `--views` is omitted, the linter discovers the file next to the
  sidecar(s).
- `--schema` defaults to `schema/d4-arch.schema.json` relative to the repository
  root, not the current working directory.
- Render-target `output` paths resolve relative to the sidecar. A v1.1 path
  beginning with `{docs}/` substitutes `docs_dir` from `d4.config.yaml` (default
  `docs`) and resolves against the project root.
- `--base-ref` and `--changed-files` are for the boundary audit. They are mutually
  exclusive; if neither is supplied, the boundary audit only reports declared
  cross-boundary flows.
- `--fail-on-boundary` makes a changed cross-boundary flow a failure.
- `--security-label` names the PR label that satisfies the boundary gate.
- Exit codes: `0` pass, `1` validation/lint failure, `2` usage/configuration
  error.
- `--json` emits a structured result with `status`, `sidecars`, `diagnostics`, and
  `summary`.

## 3. Multi-sidecar model

All sidecars in one run share one **global ID registry**:

- every `SYS`, `CNT`, `CMP`, `EXT`, `PER`, and `REL` ID MUST be unique across the
  run;
- a duplicate is `D4-L001` with both sidecar paths and the ID;
- relationships are resolved **within their own sidecar**; cross-sidecar
  relationships are out of scope for v1.0;
- diagram checks are performed per sidecar and per `render_target`;
- annotation checks use the union of the configured `--src`, `--tests`, and
  `--iac` roots.

v1.0 requires one root set per run. The v1.1 `d4.config.yaml` support adds
per-sidecar root entries; the linter still scans the union of all configured
roots, so annotations remain globally visible. If a repository needs strict
per-sidecar isolation, run the linter once per sidecar with the appropriate
`--src` and `--arch`.

### 3.1 v1.1 configuration

`d4.config.yaml` supplies default roots. It contains paths and defaults only; it
does not carry model semantics.

```yaml
config_version: "1.0"

src: [src, apps]
tests: [tests]
iac: [iac, compose]

sidecars:
  - path: system.arch.yaml
    src: [src, apps]
```

Rules:

- Paths are resolved relative to the config file's directory.
- Precedence: explicit CLI roots > sidecar entry > top-level roots.
- A sidecar entry may override `src`, `tests`, or `iac` independently; omitted
  categories fall back to the top-level lists.
- `config_version` is required. A different major version is a configuration
  error.
- Unknown keys are configuration errors.
- With no `--config`, the linter discovers `d4.config.yaml` next to the sidecar.
  If multiple distinct config files are discovered, the run fails and asks for
  `--config`.

The sidecar schema remains v1.0; the config file is a tool-level convenience and
does not change the model.

### 3.2 v1.1 cross-sidecar registry

`d4.registry.yaml` lists independently owned sidecars so the linter can resolve
cross-system relationships:

```yaml
registry_version: "1.0"
systems:
  - id: SYS-PAY
    sidecar: systems/pay/system.arch.yaml
    version: "1.0.0"
  - id: SYS-BILLING
    sidecar: systems/billing/system.arch.yaml
```

Rules:

- The registry is optional for single-system repositories.
- Paths resolve relative to the registry file. The linter never fetches remote
  sidecars.
- Every registry `id` MUST match the loaded sidecar's `system.id`; a mismatch is
  `D4-L048`.
- Registry sidecars participate in the same global node registry as `--arch`
  sidecars. Sidecar paths are compared after absolute-path normalization, so a
  relative `--arch` path that resolves to a registry entry is loaded once.
- Relationship identity is `(system.id, REL-ID)`. The same short `REL-*` string
  MAY appear in different systems; within one system it remains unique. A short
  `@arch-rel` that is used by multiple systems produces `D4-L049` and should be
  qualified as `SYS-ID/REL-ID`.
- A cross-system target is a fully qualified `SYS-*.CNT-*` or `SYS-*.CNT-*.CMP-*`
  node in another registered system. It resolves in that system's sidecar.
- `EXT-*` and `PER-*` identity is `(system.id, ID)` in registry runs (v1.2).
  The same short external or person name MAY appear in different systems; within
  one system it remains unique. They are not cross-system relationship targets.
- Existing per-sidecar diagrams do not include cross-system edges; those belong
  to the registry-level system map. Validate it with `--system-map`; the map
  header uses `registry-sha256`, not a sidecar hash.

## 4. Validation order

The linter runs in this order and stops before later checks when an earlier
structural check fails:

1. Load and canonicalize each sidecar.
2. Validate against the JSON Schema.
3. Build the global ID registry; check duplicates and reserved IDs.
4. Validate referential integrity, same-sidecar endpoints, and self-edges.
5. Validate status applicability and defaults.
6. Scan annotations.
7. Run orphan/ghost and status checks.
8. Validate each declared diagram artifact.
9. Verify provenance hashes.
10. Run the boundary audit.

This ordering guarantees actionable errors: an unresolved endpoint is reported
before a diagram “missing ID” cascade.

## 5. Schema and model checks

| Check | Code | Failure |
| :--- | :--- | :--- |
| YAML parse / duplicate keys | `D4-L002` | error |
| Unfilled `{{placeholders}}` in scaffold | `D4-L008` | error |
| Duplicate Structurizr declaration | `D4-L009` | error |
| JSON Schema validation | `D4-L003` | error |
| Unknown field / bad enum | `D4-L003` | error |
| Duplicate ID across sidecars | `D4-L001` | error |
| Unresolved `source`/`target` | `D4-L004` | error |
| Self-edge | `D4-L004` | error |
| `status` on `SYS`/`EXT`/`PER` | `D4-L005` | error |
| L3 target without `focus` | `D4-L006` | error |
| `focus` on L1/L2 target | `D4-L006` | error |

All model errors are fatal. A warning does not make the run pass if it is
configured as an error.

> **Schema-first note:** the JSON Schema already rejects `status` on
> `SYS`/`EXT`/`PER` (§2.4), L3 targets without `focus`, `focus` on L1/L2, and
> non-v1.0 formats, so those violations normally surface as `D4-L003`.
> `D4-L005`–`D4-L007` remain defined as defense-in-depth for tools that
> skip schema validation.

### 5a. Diagram and boundary diagnostic codes

The contract tables above do not name codes for diagram-content and
boundary-audit findings; the v1.0 implementation defines them (DEC-D4-015):

| Check | Code | Severity |
| :--- | :--- | :--- |
| Changed cross-boundary flow without security label | `D4-L030` | error (with `--fail-on-boundary`) |
| Declared/changed cross-boundary flow reported for review | `D4-L031` | warning |
| Boundary-audit input failure (bad `--base-ref` / `--changed-files`) | `D4-L032` | error |
| Expected node missing from artifact | `D4-L040` | error |
| Expected relationship missing from artifact | `D4-L041` | error |
| Unexpected node in artifact for this view | `D4-L042` | error |
| Unexpected relationship in artifact for this view | `D4-L043` | error |
| Broken local link in a Markdown artifact | `D4-L044` | error |
| Architecture index omits a declared target | `D4-L045` | error |
| Container/component has no incident relationships | `D4-L046` | warning |
| Node ID appears more than once in a non-Markdown artifact | `D4-L047` | error |
| Registry entry system ID does not match the sidecar | `D4-L048` | error |
| Relationship ID is used by multiple systems in a registry run | `D4-L049` | warning |
| Draw.io edge endpoint references a missing cell | `D4-L050` | error |
| Draw.io cell has a missing parent | `D4-L051` | error |
| Duplicate Draw.io cell ID | `D4-L052` | error |
| Artifact theme provenance missing or mismatched | `D4-L053` | error |
| Short annotation is ambiguous across systems | `D4-L054` | error |
| Changed cross-system flow reported for review | `D4-L055` | warning |
| Changed cross-system flow without review label | `D4-L056` | error (with `--fail-on-boundary`) |
| View exceeds readability density budget | `D4-L057` | warning/error |
| Label is wider or taller than its box | `D4-L058` | warning |
| Edge route passes through a non-incident node or view has excessive crossings | `D4-L059` | error/warning |
| View references a sidecar that is not loaded | `D4-L060` | error |
| Label placement covers a node, another label, or its own endpoint's text | `D4-L061` | error |
| Effective body font below 9 px at the declared display width | `D4-L062` | warning |

`D4-L046` warns per component with zero incident relationships; a container is
warned only when neither it nor any of its components has an incident
relationship. This avoids noise when the model uses precise component-level
edges.

Escalation flags: `--strict-tickets` makes `D4-L010` fatal;
`--strict-drift` makes `D4-L022` fatal.

## 6. Status and annotation checks

### 6.1 Status rules

- `planned` and `deprecated` are exempt from orphan checks.
- `active` `CNT`, `CMP`, and `REL` require annotations.
- `SYS`, `EXT`, and `PER` never require annotations.
- `deprecated` entities are still expected in every diagram view where their
  endpoints are rendered; they are not silently omitted.
- An `active` entity with empty `plan_refs` emits an advisory (`D4-L010`) but
  does not fail the run unless configured `--strict-tickets`.

### 6.2 Annotation formats

| Format | Pattern | Roots |
| :--- | :--- | :--- |
| Canonical node | `@arch-id:\s*(SYS-ID/)?<ID>` | `--src`, `--tests`, `--iac` |
| Canonical relationship | `@arch-rel:\s*(SYS-ID/)?<REL-ID>` | `--src`, `--tests`, `--iac` |
| IaC tag | `ArchID\s*=\s*"(SYS-ID/)?<ID>"` or `arch_id\s*=\s*"(SYS-ID/)?<ID>"` | `--iac` |
| Test name | `Test_REL_<SRC>_<TGT>_<NN>_...` | `--tests` |

The test-name convention normalizes hyphens to underscores:
`REL-API-STRIPE-01` → `Test_REL_API_STRIPE_01_...`.

Qualified annotations (`SYS-PAY/EXT-STRIPE`, `SYS-PAY/REL-API-LEDGER-01`)
resolve in the named system. Short annotations resolve in the sidecar mapped to
the source/test/IaC root; if the root is shared and the ID exists in multiple
systems, the linter reports `D4-L054` and asks for the qualified form.
Test names resolve through the `--tests` root of the mapped sidecar.

The scanner skips binaries, `.git`, `node_modules`, `vendor`, `dist`, `build`,
and paths matched by `.gitignore`. It reads text as UTF-8 with replacement; an
unreadable file is a warning, not a silent skip.

### 6.3 Orphan and ghost checks

| Finding | Code | Meaning |
| :--- | :--- | :--- |
| Orphan node | `D4-L011` | Active `CNT`/`CMP` has no `@arch-id`/IaC tag |
| Orphan relationship | `D4-L012` | Active `REL` has no `@arch-rel`/test name |
| Ghost node | `D4-L013` | Annotation ID is not declared in any sidecar |
| Ghost relationship | `D4-L014` | `@arch-rel` ID is not declared in any sidecar |
| Missing ticket ref | `D4-L010` | Active entity has empty `plan_refs` (advisory) |

A short `EXT-*` or `PER-*` annotation keeps the v1.0 known-ID rule when the
local model does not declare it. A qualified `SYS-ID/EXT-*` or `SYS-ID/PER-*`
MUST resolve in that system. An `@arch-id` for a `SYS-*` root (no dot in the ID)
is allowed but not required; any other undeclared `SYS-*`-prefixed annotation is
a ghost.

## 7. Diagram validation

For each `render_target` in each sidecar, the linter derives the expected set from
spec §3 and checks both directions:

- expected node IDs are present;
- expected constituent `REL-*` IDs are present;
- no extra node IDs;
- no extra `REL-*` IDs.

Artifact handling:

| Target | Parse | ID extraction |
| :--- | :--- | :--- |
| Mermaid | text | `[ID]` in node labels; `[REL-*]` in edge labels |
| PlantUML | text | `[ID]` in C4 labels; `[REL-*]` in `Rel` labels |
| Structurizr | text | `[ID]` in element names; `[REL-*]` in relationship descriptions |
| Markdown | text | `[ID]` in title/Mermaid block; `[REL-*]` in Mermaid labels |
| Architecture index | text | `[SYS-ID]` in title/embedded L1; links checked for existence/completeness |
| Draw.io | XML | cell values/labels; `[ID]` and `[REL-*]`; cell ID uniqueness, parent references, and edge `source`/`target` references |

The linter MUST NOT rely on filename heuristics such as `L2` in the path or on the
number of diagram files. The declared `zoom_level` and `focus` are authoritative.
A missing artifact is an error. An artifact with a missing or malformed provenance
header is an error.

### 7.1 Expected sets

- L1: `SYS`, connected `EXT`/`PER`; constituent relationships between those
  rendered endpoints.
- L2: `SYS` boundary, all `CNT`, connected `EXT`/`PER`; relationships after
  promoting `CMP` to `CNT` and dropping same-container edges.
- L3: focus `CNT` boundary, its `CMP`, directly connected sibling `CNT`,
  connected `EXT`/`PER`; relationships after promoting non-focus `CMP` endpoints
  to their containers.

An aggregated edge is valid when every constituent `REL-*` ID appears in the
artifact. The linter does not require a synthetic aggregate ID.

### 7.2 Readability budgets

A structurally valid view can still be unusable. The linter applies density
budgets to each declared view:

- `D4-L057` warns above the warning budget and fails above the hard budget.
- Defaults: L2 warning 20 nodes/60 edges, hard 30/100; L3 warning 15/25, hard
  25/50; viewport hard 2400×1600.
- A dense view must be legible, split into named views, or rejected with the
  diagnostic. Budgets are overrideable per view (v1.3 view config).
- `D4-L058` warns when a node or edge label is wider than its box (v2.13:
  using each line's rendered font size and reporting the width the label
  needs, `need ≥ N px vs W px`; v2.14: monospace 0.6 em advance for anatomy
  ID lines, sans-serif 0.542 em otherwise, and the allowance is
  `2 × layout.node_padding` for left-aligned labels, 16 px otherwise), and
  since v2.10 also when the estimated wrapped label lines are taller than
  the box. Since v2.13 the wrap estimate is shared with the layout's
  `auto_node_height` (same rendered text, per-part font sizes and faces,
  and the same padding); a token wider than the box counts as one line,
  matching the renderer.
- `D4-L061` fails when an edge label overlaps a node or another edge label. It
  decodes the mxGraph `[-1, 1]` label position to a `[0, 1]` path ratio and
  applies the label offset, so the check matches the Draw.io renderer. Since
  v2.9.1 it also fails when a label covers its own endpoint's **text band**
  (the node's estimated label area, centred in the box and inset 4 px) —
  overlapping the whole endpoint box is still allowed because a label may
  touch the border next to its port, but covering the node's text hides the
  node the edge points at.
- `D4-L059` fails when an edge segment passes through a non-incident node or is
  not orthogonal, and warns above 40 edge crossings.
- All three are computed from Draw.io geometry (ports, waypoints, label offsets);
  text targets get density checks only. Label metrics scale with the theme
  body size (v2.6): the 6.5 px character width and 16 px line height are the
  12 px defaults.
- `D4-L062` (v2.6) warns when the theme declares `layout.display_width` and
  the effective body font size at that width (`body_size × display_width /
  natural canvas width`) drops below 9 px — the reader-first bar from pilot
  review 049. The declared display width is verified against the theme in
  every header check (D4-L020 on mismatch). Non-Draw.io artifacts have no
  compiler-known natural size; per-renderer measurement stays with publisher
  capture scripts. Since v2.7 the canvas includes edge-label boxes (closer
  to published bounds) and the message states it is a geometry-based
  estimate. Since v2.13 the hint recommends splitting the view when the theme
  body size is already 14 px or more (a reader profile is in use), and the
  reader-profile advice only for smaller body sizes.
- The hard viewport budget (D4-L057) scales with the theme body size (v2.7):
  2400×1600 at the 12 px default, ×body/12 otherwise, so a reader profile's
  taller rows are not penalized for the type scale itself. Since v2.10 the
  canvas spans min..max coordinates (negative extents included) and includes
  edge-label boxes, so both D4-L057 and D4-L062 measure published bounds
  rather than only the positive quadrant.

## 8. Drift verification

The linter parses the header:

```text
d4-generated: model-sha256=<hex> sidecar-sha256=<hex> [theme-name=<name> theme-sha256=<hex>] schema_version=1.0 level=<1|2|3> focus=<CNT-ID|-> target=<mermaid|drawio|plantuml|structurizr|markdown|architecture-index> generator=d4-compiler/<semver>
```

The theme fields are present only for a custom theme; the default theme omits
them. It recomputes `model-sha256` using the same canonicalization as the
compiler (spec §4.6) and compares. Failure cases:

- header missing or malformed → `D4-L020`;
- `model-sha256` mismatch → `D4-L021` (stale artifact);
- `sidecar-sha256` mismatch → `D4-L022` (warning; error if `--strict-drift`);
- schema version mismatch → `D4-L023`;
- mtime older than the sidecar → `D4-L024` (fallback warning only);
- theme provenance missing or mismatched → `D4-L053` (custom theme expected,
  wrong theme, or a themed artifact linted without its theme).

Fresh clones, checkout order, and file restoration MUST NOT cause false failures.
The content hash is the source of truth.

## 9. Boundary audit

A cross-boundary flow is a relationship with exactly one `EXT-*` endpoint and one
`CNT-*`/`CMP-*` endpoint. A cross-system flow is a relationship whose target is a
`CNT`/`CMP` in another registered system.

- Without a diff input, the linter lists declared cross-boundary `REL-*` IDs and
  exits successfully unless `--fail-on-boundary` is set.
- With `--base-ref` or `--changed-files`, it reports only relationships whose
  sidecar entry changed in the diff. With `--base-ref`, git runs in the sidecar's
  directory and a relationship counts as changed when its ID appears in a changed
  hunk of its sidecar; with `--changed-files` (paths only), every declared
  cross-boundary flow of a changed sidecar is reported.
- With `--fail-on-boundary`, a changed cross-boundary flow fails unless
  `--security-label` is present in the CI metadata, supplied via the
  `D4_PR_LABELS` (or `PR_LABELS`) environment variable as a comma-separated
  label list.
- Data classification and resilience are reported for review; they do not
  automatically approve a flow.
- Cross-system changes are reported as `D4-L055`; with `--fail-on-boundary`
  they become `D4-L056` unless the security label is present.

## 10. Output and CI

Human output is grouped by sidecar and check. `--json` output is stable and
machine-parseable:

```json
{
  "status": "fail",
  "sidecars": ["examples/payment/system.arch.yaml"],
  "summary": {"errors": 2, "warnings": 1},
  "diagnostics": [
    {"code": "D4-L011", "severity": "error", "id": "SYS-PAY.CNT-LEDGER", "path": "examples/payment/system.arch.yaml", "message": "..."}
  ]
}
```

CI must run the linter on:

1. the positive reference example;
2. every negative fixture, asserting the intended diagnostic code and exactly one
   primary failure;
3. a clean tree and a deliberately stale artifact;
4. a cross-boundary change with and without the security label.

## 11. Test requirements

- Orphan, ghost, missing relationship annotation.
- `EXT-*` and `PER-*` annotations are not ghosts.
- Planned/deprecated exemptions; active requirements.
- Duplicate IDs across two sidecars.
- Unresolved endpoint and self-edge.
- Each zoom level, including aggregated edge IDs and ghost relationships.
- `focus` required for L3; rejected for L1/L2.
- Missing/malformed/stale provenance header.
- Fresh-clone mtime does not false-fail.
- Boundary audit with base ref, changed files, and security label.
- Hostile labels in diagrams.
- `d4.config.yaml` loading, auto-discovery, precedence, and invalid-config
  diagnostics (v1.1).
- `d4.registry.yaml` loading, system-ID matching, cross-system target
  resolution, unregistered systems, missing nodes, and cross-system source
  rejection (v1.1).
- Theme selection from config/CLI, invalid theme diagnostics, and theme drift
  (v1.1).
- System-scoped EXT/PER identity, qualified annotations, ambiguous short
  annotations (`D4-L054`), and per-sidecar root mapping (v1.2).
- System-map validation, registry hash drift, and cross-system boundary audit
  (`D4-L055`/`L056`) (v1.2).

## 12. Relationship to the pre-v1.0 script

The root script currently:

- hardcodes `system.arch.yaml` and `src/`;
- honors only `planned` in expected sets;
- never registers `externals` or `persons`;
- checks diagram IDs only when the filename contains `L2` or only one diagram
  exists;
- checks nodes but not relationships;
- uses mtime for drift;
- scans only `@arch-id`/`@arch-rel`.

Those behaviors are defects under this contract. The implementation plan replaces
them; the pre-v1.0 script MUST NOT be used as the normative reference.
