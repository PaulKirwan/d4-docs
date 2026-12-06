# Decision Log: D4 v1.0

**Log ID prefix:** DEC-D4
**Maintained by:** Architecture
**Rule:** Decisions are append-only. Superseding a decision marks it `superseded`
and links to the replacement. Never delete or rewrite an entry.

**Related:** [Documentation index](../README.md) · [Specification](../specification.md) · [Implementation plan](plan-v1.md) · [Tasks](tasks-v1.md) · [Migration notes](migration.md)

---

## DEC-D4-001 — Canonical documentation home and spec filename

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001, PLAN-D4-001

### Context

The root-level spec has a long name and is referenced by two documents under a
short name that does not exist. The workspace is untracked except for `README.md`,
so history cannot be preserved yet.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Keep root filenames and fix links | Minimal churn | Root docs remain a flat, ambiguous set |
| 2 | Rename at root | Short name | Adds churn without a documentation home |
| 3 | Create a documentation directory and canonical spec | Clear home; links resolve; templates colocated | Root files must be marked historical |

### Decision

The canonical documentation lives in
`docs/`. The spec is
`specification.md`. Root D4 files are historical and are not edited as
canonical sources after this decision.

### Consequences

- Positive: one home for spec, compiler, linter, catalog, plan, tasks, and
  decisions; short stable spec path.
- Negative: root files temporarily duplicate content until migration is complete.
- Follow-ups: `migration.md`; Phase 0 link check.

---

## DEC-D4-002 — Supported targets in v1.0

- **Date:** 2026-12-05
- **Status:** superseded by DEC-D4-016
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §1.1

### Context

Structurizr is advertised but has no adapter, linter support, or golden fixture.
PlantUML, Draw.io, and Mermaid all have adapter prose and can be implemented.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Support all four targets | Matches old advertising | Structurizr is unimplemented; would deepen the false claim |
| 2 | Support Mermaid, Draw.io, PlantUML; defer Structurizr | Honest; achievable | Structurizr users wait |
| 3 | Support only Mermaid | Smallest scope | Drops two viable targets |

### Decision

Mermaid, Draw.io, and PlantUML are supported. Structurizr is explicitly
**Planned — not implemented** in the spec, linter, compiler, catalog, and README.
No `structurizr` value is accepted in `render_targets.format`.

### Consequences

- Positive: the support statement is truthful and testable.
- Negative: enterprise Structurizr users are deferred.
- Follow-ups: v1.1 backlog for an Adapter D only with a maintained owner.

---

## DEC-D4-003 — Committed artifacts and manual editing

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §4.5–§4.6

### Context

Diagrams are described as ephemeral, but consumers need reviewable artifacts.
Draw.io invites manual layout edits that would be lost on recompile.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Commit text sources; no binary exports | Diffable, hashable, deterministic | No direct PNG/SVG assets |
| 2 | Commit text plus SVG/PNG | Ready for docs sites | Binary drift, large diffs |
| 3 | Treat Draw.io as hand-edited | Best manual layout | Breaks determinism and provenance |

### Decision

Commit `.mmd`, uncompressed `.drawio`, and `.puml` sources. Do not commit binary
exports. Generated artifacts are never hand-edited; manual presentation copies
are outside the tracked artifact path. Manual Draw.io layout is out of scope for
v1.0.

### Consequences

- Positive: reviewable text diffs and content-hash drift checks.
- Negative: documentation sites must render assets in CI.
- Follow-ups: artifact policy documented in README and templates.

---

## DEC-D4-004 — Sidecar cardinality and global ID uniqueness

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §2.1, §2.3.3

### Context

One sidecar per bounded context is useful, but repositories may have several.
Short relationship IDs without a system segment make cross-sidecar uniqueness
non-obvious. Multiple sidecars in one lint run need a deterministic registry.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Per-sidecar ID namespace | Short IDs; independent contexts | Ambiguous annotations and diagrams across sidecars |
| 2 | Global ID namespace across the lint run | Deterministic; supports one linter run | Teams must avoid `REL-*` collisions |
| 3 | System-namespaced `REL-*` in v1.0 | Global by construction | Breaks all existing examples |

### Decision

Allow multiple sidecars per repository. All node and relationship IDs must be
unique across every sidecar linted in one run. The v1.0 `REL-*` grammar remains
pair-scoped; teams choose non-colliding endpoint abbreviations. Cross-sidecar
relationships and system-namespaced `REL-*` IDs are v1.1.

### Consequences

- Positive: one global registry, unambiguous annotations, per-sidecar diagram
  checks.
- Negative: some multi-sidecar teams must rename relationship abbreviations.
- Follow-ups: linter duplicate-ID diagnostic with sidecar paths; v1.1 system
  prefix research.

---

## DEC-D4-005 — Relationship ID grammar

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §2.3.2

### Context

The spec’s example `REL-LEDGER-STRIPE-01` matches no flow. Existing examples use
`REL-API-LEDGER-01` where the source is a component (`CMP-ROUTER`) abbreviated to
its container. “Last segment or container abbreviation” is ambiguous.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Always last ID segment | Deterministic | Breaks existing examples; component names can collide |
| 2 | Always containing container for components | Matches examples; readable | Relationship ID does not name the exact component |
| 3 | Allow both with a consistency rule | Flexible | Hard to enforce and reason about |

### Decision

`REL-<SRC>-<TGT>-<NN>`; for a `CMP-*` endpoint, `<SRC>`/`<TGT>` is the containing
container name. Sequence is per ordered abbreviation pair, zero-padded two digits.
IDs are globally unique across the lint run and never reused. Self-edges are not
allowed.

### Consequences

- Positive: deterministic derivation; existing examples unchanged.
- Negative: component-to-component flows in one container use an `API-API` pair.
- Follow-ups: compiler derives and validates IDs; linter checks uniqueness.

---

## DEC-D4-006 — Lifecycle vocabulary and semantics

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §2.4, §5.4

### Context

`status` is used but undefined. The linter honors only `planned`; the compiler skips
`deprecated` for tickets. `retired` is unused. Ticket behavior for planned items
was previously described as “active-only,” which is backwards for planning.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | `planned`/`active`/`deprecated`/`retired` | Expressive | `retired` is unused and complicates rendering |
| 2 | `planned`/`active`/`deprecated` | Covers observed behavior | No separate retired state |
| 3 | Binary active/deprecated | Simple | No planned-work exemption |

### Decision

Use `planned`, `active` (default), and `deprecated` on containers, components, and
relationships only. Planned and deprecated are exempt from orphan checks; active
requires annotations. Deprecated is excluded from tickets. Ticket mode includes
planned and active items with empty `plan_refs`; items with existing refs are
skipped.

### Consequences

- Positive: planning work generates tickets; deprecated work does not.
- Negative: deprecated items remain in diagrams until removed from the sidecar.
- Follow-ups: status table in spec §2.4 and enforcement matrix §5.4.

---

## DEC-D4-007 — Asynchronous edges

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §4.3

### Context

The spec describes async dashes but does not define the field. Each target has a
different syntax for dashed/open edges.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | `async: true` | Reads naturally | Second boolean; conflicts with `sync` |
| 2 | `sync: false` | Minimal change; default true | Double negative |
| 3 | `type: async` on relationship | Explicit | Duplicates relationship semantics |

### Decision

Use `sync: true` (default) for synchronous and `sync: false` for asynchronous.
Target equivalents: Mermaid `-.->`; Draw.io `dashed=1;endArrow=open;endFill=0`;
PlantUML dashed `Rel` with an async tag.

### Consequences

- Positive: one field, one default, explicit per-target mapping.
- Negative: `sync: false` can be misread; docs show examples.
- Follow-ups: adapters and hostile-label tests.

---

## DEC-D4-008 — Annotation formats

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §5.3

### Context

The spec advertises `@arch-id`, `@arch-rel`, IaC `ArchID`, and test-name
annotations, but the linter scans only the first two under `src/`.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Canonical comments only | Simple | Contradicts the spec’s IaC/test examples |
| 2 | Comments + IaC + test names | Matches advertised workflow | More scanner complexity |
| 3 | Remove IaC/test examples | Smaller spec | Loses useful traceability |

### Decision

Canonical `@arch-id` / `@arch-rel` comments are required for active code. IaC
`ArchID`/`arch_id` tags and `Test_REL_*` names are recognized when `--iac` and
`--tests` roots are configured. `EXT-*` and `PER-*` are known IDs, not ghosts.

### Consequences

- Positive: spec examples become enforceable.
- Negative: test-name normalization and IaC scanning need tests.
- Follow-ups: linter Phase 3.

---

## DEC-D4-009 — Compiler ownership and ticket generation

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §5.1–§5.2

### Context

The compiler is prose in an agent skill. Deterministic output, provenance, and
ticket rules need executable ownership.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Keep prose generation | Flexible | Non-deterministic; no CI guarantee |
| 2 | Python CLI; skill wraps it | Deterministic; matches linter runtime | More code to maintain |
| 3 | External compiler | Separation | Another supply chain and version surface |

### Decision

`tools/d4_compile.py` is the deterministic compiler with `render` and `tickets`
modes. The agent skill orchestrates it and never hand-writes format syntax. Tickets:
Epic for `CNT`, Story for `CMP`, Integration Task for `REL`; planned/active with
empty `plan_refs`; skip deprecated and already-tracked items.

### Consequences

- Positive: byte-identical output and testable ticket rules.
- Negative: the skill becomes a thin wrapper.
- Follow-ups: compiler tests and golden artifacts.

---

## DEC-D4-010 — Render target location

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §2.7

### Context

`render_targets` couples a shared topology model to repository build paths, but
moving it to `d4.config.yaml` would add a second configuration format during
v1.0.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Keep in `.arch.yaml` | Linter already reads it; one format | Couples model to build paths |
| 2 | Move to `d4.config.yaml` | Clean separation | New format; migration |
| 3 | Support both | Flexible | Ambiguity and drift |

### Decision

Keep `render_targets` in `.arch.yaml` for v1.0. Add optional `focus` with the
conditional rules. The config split is v1.1.

### Consequences

- Positive: no second config format in v1.0.
- Negative: per-repo paths remain in the sidecar.
- Follow-ups: v1.1 design for `d4.config.yaml`.

---

## DEC-D4-011 — Provenance hash contract

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §4.6

### Context

The prior plan mixed `sidecar_sha256`, `source_sha256`, and “hash of the
canonicalized filtered model.” A whole-sidecar hash invalidates every artifact on
an unrelated change; a filtered-model hash needs exact canonicalization to match
between compiler and linter.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Whole-sidecar hash only | Simple | Noisy invalidation |
| 2 | Filtered-model hash only | Precise drift | Needs shared canonicalization |
| 3 | Both: sidecar + model | Trace source and precise drift | Two fields |

### Decision

Emit both `sidecar-sha256` and `model-sha256`. `model-sha256` is the drift
authority and is computed from the canonicalized filtered model. `sidecar-sha256`
is informational. Canonicalization: YAML with duplicate-key detection, defaults,
validation, then JSON with sorted keys, compact separators, UTF-8, no trailing
newline, SHA-256. No timestamps in headers.

### Consequences

- Positive: precise drift, source identity, no mtime false failures.
- Negative: compiler and linter must share a canonicalization helper.
- Follow-ups: contract tests with fixed hash vectors.

---

## DEC-D4-012 — Multi-sidecar linter execution

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §2.1, §2.3.3; `linter.md` §3

### Context

Multiple sidecars per repo are allowed, but per-sidecar source roots would require
a config format that is deferred to v1.1. Without a model, annotations can
cross-contaminate orphan/ghost checks.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | One sidecar per invocation | Simple | Poor CI ergonomics |
| 2 | Global registry, shared roots, per-sidecar diagram checks | One run; deterministic | Requires globally unique IDs |
| 3 | Per-sidecar roots in v1.0 | Precise | New config surface |

### Decision

One run loads all sidecars into a global ID registry, validates global uniqueness,
resolves relationships within each sidecar, scans the union of configured roots,
and performs diagram checks per sidecar. Cross-sidecar relationships are out of
scope. Per-sidecar roots are v1.1.

### Consequences

- Positive: one CI command, unambiguous annotations.
- Negative: teams with clashing relationship abbreviations must rename.
- Follow-ups: duplicate-ID diagnostics; v1.1 config.

---

## DEC-D4-013 — Schema versioning

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §2.10

### Context

The sidecar declares `schema_version: "1.0"` but no policy exists.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | No versioning | Simple | Silent breakage |
| 2 | Major/minor with major failure | Predictable | Requires migration notes |
| 3 | Date-based versions | Informative | Harder to compare |

### Decision

Use `MAJOR.MINOR`. A major mismatch fails. A minor mismatch warns. `1.0` is frozen
for v1.0. Incompatible changes bump the major and add a `schema/CHANGELOG.md` entry.

### Consequences

- Positive: explicit compatibility contract.
- Negative: schema changes need coordination.
- Follow-ups: schema changelog and negative fixture.

---

## DEC-D4-014 — Canonical skill catalog and supply chain

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** `tooling.md`

### Context

The catalog lists two `mermaid-diagrams` skills with no precedence, no pins, one
missing license, and no audit dates. It violates its own supply-chain advice.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Keep all entries, add notes | Complete | Ambiguous and risky |
| 2 | Canonical roles; exclude unlicensed/duplicate | Clear, safer | Drops some optional skills |
| 3 | Remove external skills entirely | Safest | Loses useful accelerators |

### Decision

Keep a small canonical role table: internal compiler; `softaworks` for Mermaid
authoring; `imxv` for Mermaid rendering; `Agents365-ai/drawio-skill` for Draw.io;
`jovd83/plantuml-skill` with a high-risk/vendor note; `lmammino` for brownfield
bootstrap. Exclude `hoodini` (no declared license, duplicate name, installer
pattern). Every entry carries license, pin, audit date, runtime, and risk.

### Consequences

- Positive: unambiguous choices and enforceable supply-chain metadata.
- Negative: some users must switch skills.
- Follow-ups: re-audit on update; update pin and date together.
---

## DEC-D4-015 — Implementation decisions for the v1.0 toolchain

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture (implementation session, plan Phases 1–4)
- **Traceability:** `linter.md`, `compiler.md`, `tools/d4_model.py`

### Context

The contracts leave several details unspecified: diagnostic codes for
diagram-content and boundary-audit findings, the exact meaning of "a
relationship changed in the diff", render-target path resolution, and how the
CI security label reaches the linter. JSON Schema also cannot express some
cross-field rules the spec assigns to schema enforcement.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Leave gaps implicit per tool | Fast | Compiler and linter could diverge |
| 2 | Shared model module + documented codes/semantics | Deterministic, testable | One more module to keep in sync |

### Decision

- Compiler and linter share `tools/d4_model.py` for loading, validation,
  zoom filtering, aggregation, and canonicalization — they cannot diverge.
- New diagnostic codes (documented in `linter.md` §5a):
  `D4-L009` duplicate Structurizr declaration,
  `D4-L030` changed cross-boundary flow without label (error),
  `D4-L031` cross-boundary flow advisory, `D4-L032` audit input failure,
  `D4-L040`–`L043` diagram content checks (both directions).
- Boundary diff semantics: with `--base-ref`, git runs in the sidecar's
  directory and a relationship changed when its ID appears in a changed hunk;
  with `--changed-files`, every cross-boundary flow of a changed sidecar is
  reported. The security label arrives via the `D4_PR_LABELS` (or
  `PR_LABELS`) environment variable.
- Render-target `output` paths resolve **relative to the sidecar's directory**
  (spec §2.7 wording updated). This keeps example trees portable and mirrors
  how sidecars live next to their artifacts.
- Cross-field violations that the JSON Schema already rejects (status on
  SYS/EXT/PER, focus rules, unsupported formats) surface as `D4-L003`
  schema errors; `D4-L005`–`L007` remain as defense-in-depth.
- Diagram-name attribute of Draw.io files carries the bracketed system label
  (contract §7.1); the linter reads only `mxCell` values so it never leaks
  into node-set checks.
- Ghost rules: `EXT-*`/`PER-*` are known; a `SYS-*` root (no dot) is allowed
  but not required; any other undeclared ID is a ghost.

### Consequences

- Positive: compiler and linter are provably consistent (shared module, 64
  tests, byte-identical goldens); every check has a stable code.
- Negative: `d4_model.py` is a second normative artifact beside the
  contracts; behavior changes must update both.
- Follow-ups: keep §5a in `linter.md` in sync; record new codes there
  first.

---

## DEC-D4-016 — Promote the Structurizr adapter into v1.0

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §1.1, §9; compiler.md §9

### Context

DEC-D4-002 deferred Structurizr, but v1.0 has not been tagged and the adapter is
now small enough to complete the target set. The compiler already has a shared
filtered model and three adapter implementations; Structurizr DSL can consume the
same nodes/edges.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Keep Structurizr deferred | No new surface | Leaves the advertised target unfinished |
| 2 | Implement Adapter D now | Completes the C4 target set; text artifact; straightforward linter checks | Adds DSL syntax and styles to maintain |
| 3 | Add only a partial adapter | Less work | Still not usable; violates the support statement |

### Decision

Implement Structurizr as Adapter D in v1.0. The target value is `structurizr`,
the artifact is `.dsl`, the provenance header uses `//`, and the adapter emits
L1 `systemContext`, L2 `container`, and L3 `component` views with D4 tags/styles.
The linter treats `.dsl` as text and checks it like Mermaid/PlantUML.

### Consequences

- Positive: all four C4 targets are supported and golden-tested.
- Negative: Structurizr DSL syntax becomes part of the v1.0 contract.
- Follow-ups: validate goldens with the pinned Structurizr CLI when available;
  keep the adapter's tags/styles in sync with spec §4.1.

---

## DEC-D4-017 — Add a Markdown page render target

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §1.1, §4.6, §9; compiler.md §10

### Context

The four diagram adapters emit text sources that Git forges do not render
natively. Non-CLI reviewers need a human-readable artifact without adding an
external docs site.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Keep text sources only | Minimal scope | Poor review UX |
| 2 | Add a Markdown page target | Renders on GitHub/GitLab; embeds Mermaid; hash-checked | One more target to maintain |
| 3 | Build a separate docs-site generator | More features | Scope creep and duplicate tooling |

### Decision

Add `markdown` as a first-class render target. It emits a `.md` page with an
HTML-comment provenance header, a fenced Mermaid block, and links to the sidecar
and raw Mermaid target. Links are computed from the declared output path so the
artifact remains deterministic when compiled elsewhere.

### Consequences

- Positive: human-readable review artifact with the same drift protection.
- Negative: Markdown pages are another generated artifact to commit.
- Follow-ups: keep the embedded Mermaid body aligned with Adapter A.

---

## DEC-D4-018 — Add an architecture index target

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** SPEC-D4-001 §1.1, §4.6, §9; compiler.md §11

### Context

Markdown pages made individual views reviewable, but there was no generated
architectural landing page combining the high-level system context with links to
the detailed L1/L2/L3 pages.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Hand-maintain an index | Flexible | Drifts from the target list |
| 2 | Generate an architecture index | Deterministic; link-checkable; embeds L1 | One more generated artifact |
| 3 | Generate a full docs site | More features | Scope creep |

### Decision

Add `architecture-index` as a level-1 render target. It embeds the L1 System
Context Mermaid view and links every declared view/target, grouped by level.
The linter checks local links and index completeness, and verifies the usual
`model-sha256` provenance.

### Consequences

- Positive: one reviewable architecture landing page per sidecar.
- Negative: all targets must be recompiled when the index is regenerated.
- Follow-ups: keep link labels free of non-L1 traceability IDs so the L1 ID
  check remains exact.

---

## DEC-D4-019 — Structural review hardening

- **Date:** 2026-12-05
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** linter.md §5, compiler.md §12

### Context

Architecture review found two classes of defect that the gate missed: components
with no incident relationships, and adapter bugs that rendered a node twice.
Integration-task tickets were also hollow when relationships had no explicit
description.

### Decision

Add `D4-L046` as a warning for components with zero incident relationships;
containers warn only when neither the container nor any component is wired, `D4-L047` as an error for duplicate node IDs in non-Markdown
artifacts, and synthesize relationship-ticket descriptions from the model fields
when no description exists.

### Consequences

- Positive: structurally hollow models are visible; duplicate-node adapter bugs
  fail the gate; integration tasks are actionable.
- Negative: planned/deprecated floating components now produce warnings.
- Follow-ups: none.

---

## DEC-D4-020 — Manifest-driven project upgrades

- **Date:** 2026-12-06
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** `templates/d4-manifest.yaml`, `tools/d4_init.py`, `docs/upgrading.md`

### Context

Existing projects had no safe upgrade path. Refreshing the D4 checkout by hand
could overwrite project-owned `README.md`, `AGENTS.md`, `system.arch.yaml`, or
the project CI workflow with D4 repository files.

### Decision

Add `templates/d4-manifest.yaml` with three categories: tooling, scaffold-once,
and repo-internal. `tools/d4_init.py --update <target>` refreshes only tooling,
prints the manifest version, and reports the scaffold-once paths left untouched.

### Consequences

- Positive: tooling can be refreshed without clobbering project files.
- Negative: the manifest must be updated when a new tooling path is added.
- Follow-ups: keep `docs/upgrading.md` and the manifest in sync.

---

## DEC-D4-021 — Stable generated ticket IDs

- **Date:** 2026-12-06
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** `tools/d4_model.py`, `docs/compiler.md` §12

### Context

Generated tickets used only the entity ID, so there was no ticket identifier to
write into `plan_refs` and no stable local handle across regeneration.

### Decision

Every generated ticket gets `D4-T-<8 uppercase hex>` derived from the entity ID.
The ID appears in the heading, a `**Ticket ID:**` line, and the final acceptance
criterion telling teams to replace it with the tracker ID in `plan_refs`.

### Consequences

- Positive: stable local ticket IDs, diff-stable regeneration, clear tracker
  handoff.
- Negative: IDs are hashes rather than sequential human numbers.
- Follow-ups: optional tracker-pattern validation remains future work.
