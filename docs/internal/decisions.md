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

---

## DEC-D4-022 — Review dispositions and v1.1 priorities

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-001-P6; `docs/internal/2026-12-12/`

### Context

Four review inputs arrived after the v1.0 implementation: a critical evaluation,
an independent critical review, a repository-structure proposal, and a
versioning/release proposal. They disagree on direction. The critical evaluation
warns that D4 is over-engineered and recommends a pilot; the independent review
recommends expanding into discovery, cross-repository modelling, contracts, and
tracker integrations. Acting on both at once would expand scope before the
current implementation is proven.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Adopt every recommendation now | Covers all reviewer concerns | Unbounded scope; no release |
| 2 | Ignore the reviews until after v1.0.0 | Protects scope | Loses useful evidence and risks repeating known problems |
| 3 | Triage: prove v1.0.0 first, then prioritize v1.1 from pilot evidence | Bounded release; evidence-driven roadmap | Requires disciplined deferral |

### Decision

Choose option 3.

- **Accept now:** conformance audit, real-world pilot, repository-layout cleanup,
  SemVer/tagged releases, and release notes that do not overclaim maturity.
- **Defer to v1.1:** cross-sidecar and multi-repository modelling,
  `d4.config.yaml`, automated discovery/reconciliation, Structurizr/LikeC4
  exchange, API/data contracts, tracker adapters, and enterprise registry.
- **Reject as stated:** the recommendation to treat D4 only as an experiment;
  the project is shipping a tagged release with evidence. Also reject any
  simplification that changes the v1.0 model or ID grammar before the pilot
  evidence is assessed.
- **Record as stale:** the review claims that the README says the linter is not
  v1.0-conformant and that the schema/compiler contracts are still evolving.
  Both are outdated at the 2026-12-12 commit.

The data-platform pilot (`/home/paul/repos/data-platform`, commit `fa363a9`) is
accepted as the v1.0.0 pilot. It supports 21 containers, 51 components, 135
relationships, 56 render targets, 52 tickets, and 155 `plan_refs`; compile-all
reports every artifact fresh and the correct lint invocation reports 0 errors
and 6 boundary warnings. Invoking the linter with only `--src src --iac iac`
produces 62 false missing-annotation errors because the project also uses
`apps/` and `compose/`. That is the leading v1.1 configuration priority.

### Consequences

- Positive: bounded release scope, real pilot evidence, and a defensible v1.1
  ordering.
- Negative: reviewers who expected immediate feature expansion must wait for
  v1.1.
- Follow-ups: T-6.2/T-6.3 audit; T-6.5 pilot report; T-6.8 v1.1 plan.

---

## DEC-D4-023 — Repository layout and harness distribution

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-001-P6 T-6.4; `templates/d4-manifest.yaml`

### Context

The repository root contains twelve agent-harness entry points. Most are
duplicated wrappers or long-tail rules that make the root noisy. The proposed
layout moves the long tail under `integrations/agent-harnesses/` while keeping
the main entry points discoverable and making `d4_init.py` responsible for
copying harness files into target projects.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Leave the root as-is | No migration work | Root clutter persists |
| 2 | Delete the long-tail wrappers | Cleanest root | Loses reference copies and target installs |
| 3 | Move to `integrations/agent-harnesses/` and install via the manifest | Clean root; preserves support | Manifest and initializer need path mapping |

### Decision

Choose option 3.

Keep at root: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONVENTIONS.md`,
`.aider.conf.yml`, `.claude/`, `.cursor/`, `.github/`, `.opencode/`, and
`skills/d4/`.

Move under `integrations/agent-harnesses/`: `.agents/`, `.windsurf/`,
`.clinerules/`, `.roo/`, `.continue/`, `.junie/`, `.amazonq/`, and
`.kilocode/`.

`.opencode/` remains at root because OpenCode is the primary development
harness for this repository; moving it would remove skill auto-discovery from
the D4 repository itself.

`templates/d4-manifest.yaml` gains source → destination mappings so the
initializer can copy an integration source to the harness path a target project
expects. `d4_init.py` supports the mapping, `--no-skill`, and an optional
`--all-harnesses` flag.

### Consequences

- Positive: clean root, preserved reference copies, and installable harness
  support.
- Negative: one more manifest concept and initializer path to test.
- Follow-ups: T-6.4; update README, docs index, and moved-wrapper links.

---

## DEC-D4-024 — Release and versioning process

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-001-P6 T-6.6/T-6.7; `docs/upgrading.md`

### Context

The repository has no tags or releases, and version strings are scattered
across the compiler, linter, spec, schema, and manifest. Consumers need a
stable, version-pinned way to obtain D4 and run `d4_init.py` without tracking
`main`.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | No tags; consume `main` | Zero process | No reproducibility or upgrade contract |
| 2 | Long-lived version branches | Supports parallel majors | Branch maintenance overhead |
| 3 | Tags on `main` plus GitHub Releases, SemVer | Reproducible; simple; standard | Requires release discipline |

### Decision

Choose option 3.

- Use SemVer: major for breaking schema/ID/compiler/linter changes, minor for
  backward-compatible features, patch for fixes and documentation.
- Keep the schema `schema_version` aligned with the release major.minor.
- Tag `v1.0.0` only after the audit and pilot gates pass.
- Add a root `CHANGELOG.md`; the GitHub Release body mirrors its version
  section.
- Run CI on tags.
- Document that consumers should check out or download a tagged release and run
  `tools/d4_init.py`, not live on `main`.

### Consequences

- Positive: reproducible releases and a clear upgrade path.
- Negative: release notes and version checks become release chores.
- Follow-ups: T-6.6 version-consistency test; T-6.7 tag and release.

---

## DEC-D4-025 — Positioning: architecture assurance framing

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-001-P6 T-6.8; README and release messaging

### Context

The independent review recommends repositioning D4 from a diagram-driven
documentation system to an architecture assurance framework for AI-assisted
engineering. The name and v1.0 model remain diagram-driven, and the release has
not yet produced the evidence needed for stronger assurance claims.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Keep the documentation-first framing | Honest for v1.0 | Undersells the traceability and governance work |
| 2 | Reposition immediately in README and release notes | Stronger message | Overclaims beyond the audited evidence |
| 3 | Adopt as a secondary framing now; apply in v1.1 messaging | Honest; sets direction | Requires messaging discipline in the meantime |

### Decision

Choose option 3.

Keep the D4 name and the documentation-first explanation for v1.0.0. Record
“architecture governance and traceability” as the strategic framing and apply
it to README, release, and skill messaging in v1.1, after the audit and pilot
evidence exist. Release notes describe only what the audit proves.

### Consequences

- Positive: strategic direction is recorded without overclaiming v1.0.
- Negative: the v1.0.0 release will not carry the full repositioning.
- Follow-ups: T-6.8 positioning decision; v1.1 README and skill updates.

---

## DEC-D4-026 — v1.1 root configuration

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-002, Phase 1; `docs/linter.md` §3.1

### Context

The data-platform pilot produced 62 false `D4-L011` errors when the linter was
invoked with only `--src src --iac iac`; the code also lived in `apps/` and
`compose/`. Repeating every root on every invocation is error-prone, and the
failure mode looks like missing annotations rather than a missing root. The v1.0
linter contract reserved `--config` for v1.1.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Keep CLI-only roots | No new format | Repeats the pilot failure; poor CI ergonomics |
| 2 | Config file with explicit `--config` only | Predictable; no magic | Users must remember the flag |
| 3 | Config file plus auto-discovery next to the sidecar | Fixes the common case; CLI override remains | Ambiguity when multiple configs exist |

### Decision

Choose option 3.

- Add `d4.config.yaml` with `config_version: "1.0"`, top-level `src`, `tests`,
  and `iac` lists, and optional per-sidecar overrides.
- Paths resolve relative to the config file.
- Precedence: explicit CLI roots > sidecar entry > top-level roots.
- Auto-discover the file next to the sidecar; multiple distinct files are a
  configuration error and require `--config`.
- `--no-config` disables auto-discovery.
- The sidecar schema remains v1.0. The config is a tool-level convenience and
  does not carry model semantics.

### Consequences

- Positive: the pilot's root omission is fixed without changing the model; CI
  commands become stable.
- Negative: one more file format and precedence rule; users can still create
  inconsistent root lists.
- Follow-ups: keep `linter.md` §3.1, the project starter, and
  `tests/test_config.py` in sync; consider per-sidecar isolation in the
  cross-sidecar phase.

---

## DEC-D4-027 — Cross-sidecar model and relationship identity

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-002 Phase 2; `docs/internal/design-cross-sidecar.md`

### Context

v1.0 relationships resolve inside one sidecar. Real systems span repositories.
The v1.0 backlog assumed system-prefixed `REL-*` strings, which would break every
existing relationship and annotation. The design review found that fully
qualified `SYS-*.CNT-*`/`CMP-*` endpoints already fit the sidecar schema, and
that the sidecar's `system.id` can namespace relationship IDs without a string
rewrite.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | System-prefixed `REL-*` strings | Global by construction | Breaking; long; migration for every relationship |
| 2 | Registry with implicit `system.id` namespace | Additive; readable; no schema-major break | Relationship identity needs the system context |
| 3 | Central registry owns cross-system edges | Single review point | Edit bottleneck; ownership mismatch |
| 4 | Recursive sidecar imports | No registry file | Cycles, trust, and ordering complexity |

### Decision

Choose option 2.

- A `d4.registry.yaml` maps system IDs to independently owned sidecar paths and
  optional version/ref pins.
- Cross-system relationships are declared by the source sidecar using a fully
  qualified target node, for example `SYS-BILLING.CNT-INVOICE`.
- Relationship identity is `(system.id, REL-ID)`. Short `REL-*` strings and
  annotations remain valid; qualified `SYS-ID/REL-ID` annotations are the
  cross-repository form.
- The linter loads registry sidecars from local paths only; it never fetches
  remotes.
- Existing per-sidecar L1/L2/L3 views remain unchanged; cross-system edges are
  omitted there and belong to a registry-level `system-map` view (Phase 2c).
- The per-sidecar compiler accepts syntactically valid cross-system targets and
  omits those edges from its views; existence is validated by the linter with a
  registry.
- The sidecar schema remains v1.0. The registry is a separate, independently
  versioned file.

### Consequences

- Positive: cross-repository modelling is additive; existing models, IDs,
  annotations, and diagrams stay valid.
- Negative: relationship IDs are not globally unique as strings; tools and
  reviewers must carry the owning system context. Cross-system edges are not
  visible in per-sidecar diagrams until the system map lands.
- Follow-ups: Phase 2a registry loader and linter resolution; Phase 2b
  EXT/PER scoping and qualified annotations; Phase 2c system map; migration
  guide.

---

## DEC-D4-028 — Diagram theme model

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-002 Phase 5, T-5.1–T-5.5; spec §4

### Context

D4's visual contract is fixed: the palette, anatomy, edge styles, and status
modifiers are normative. Teams want their diagrams to match an in-house style
without forking the compiler or editing generated artifacts. The theme must not
change the model, IDs, traceability, or semantic distinctions.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Inline theme block in `d4.config.yaml` | One file | Bloats config; hard to share/review a large theme |
| 2 | Separate `d4.theme.yaml` referenced by config | Reusable; reviewable; config stays small | One more file and loader |
| 3 | Theme fields in the sidecar | Per-sidecar themes | Couples presentation to the model; schema change |

### Decision

Choose option 2.

`d4.config.yaml` references a project theme:

```yaml
theme: ./themes/acme.yaml
```

When omitted, the built-in `default` theme reproduces the current spec §4.1
palette and anatomy exactly. The theme file is project-owned and scaffold-once,
not overwritten by `d4_init.py --update`.

### Theme shape

```yaml
theme_version: "1.0"
name: "acme"
extends: default

palette:
  system_boundary: {fill: "#F8FAFC", stroke: "#64748B", text: "#334155"}
  container: {fill: "#DBEAFE", stroke: "#1D4ED8", text: "#1E3A8A", border_width: 2}
  datastore: {fill: "#E0E7FF", stroke: "#4338CA", text: "#312E81", border_width: 2}
  queue: {fill: "#FCE7F3", stroke: "#BE185D", text: "#831843", border_width: 2}
  cache: {fill: "#CCFBF1", stroke: "#0F766E", text: "#134E4A", border_width: 2}
  component: {fill: "#F0F9FF", stroke: "#0284C7", text: "#0C4A6E", border_width: 1.5}
  external: {fill: "#F1F5F9", stroke: "#475569", text: "#1E293B", border_width: 2}
  person_internal: {fill: "#DBEAFE", stroke: "#1D4ED8", text: "#1E3A8A", border_width: 2}
  person_external: {fill: "#FEF3C7", stroke: "#B45309", text: "#78350F", border_width: 2}
  deprecated: {fill: "#F1F5F9", stroke: "#94A3B8", text: "#64748B", border_width: 2}
  cross_boundary: {stroke: "#DC2626", text: "#DC2626", width: 2}

typography:
  font_family: ["Inter", "sans-serif"]
  title_size: 14
  body_size: 12
  code_size: 11
  title_weight: 700

layout:
  node_width: 240
  node_height: 100
  gap_x: 40
  gap_y: 40
  boundary_padding: 40
  outside_x: 680
  outside_gap: 140

edges:
  routing: orthogonal
  rounded: true
  sync_arrow: filled
  async_arrow: open

shapes:
  container: rounded_rectangle
  datastore: cylinder
  queue: hexagon
  cache: cylinder
  component: rectangle
  external: rectangle
  person: actor
  system_boundary: boundary

canvas:
  background: "#FFFFFF"
```

### Themeable vs normative

Themeable:

- Palette fill/stroke/text per visual class, border widths.
- Typography family/sizes/weights.
- Layout dimensions and gaps.
- Edge routing, rounding, sync arrow style.
- Shape variants from a fixed enum per visual class.
- Canvas background.

Normative and not themeable:

- Entity kinds and visual classes (`container`, `datastore`, `queue`, `cache`,
  `component`, `external`, `person`, boundary).
- The four-part anatomy and ID badge.
- `planned` / `deprecated` suffixes; `active` has no suffix.
- Async edges remain dashed with an open arrow.
- Cross-boundary edges remain visually distinct and carry the lock.
- Deprecated nodes/edges remain muted and dashed.
- Deterministic ordering and the provenance model.

A theme that makes classes indistinguishable, removes an invariant, or fails
contrast validation is rejected.

### Versioning and provenance

- `theme_version: "1.0"` is independent of the sidecar schema.
- Only `extends: default` is supported in v1.1; arbitrary theme-to-theme
  inheritance and per-sidecar themes are deferred.
- A custom theme adds `theme-name=<name> theme-sha256=<64-hex>` to the
  provenance header. The default theme keeps the v1.0 header so existing
  artifacts and goldens remain valid.
- `theme-sha256` is the hash of the canonicalized resolved theme (defaults
  merged with overrides, comments and paths excluded).
- The linter recomputes the theme hash when a theme is configured. A missing,
  malformed, or mismatched theme hash is `D4-L053` (stale or wrong theme).
- The compiler and linter must load the same theme; a CLI `--theme` override is
  allowed for both, and using a different theme than the one used to compile is
  reported as drift, not silently ignored.

### Adapter support

- Mermaid, Draw.io, PlantUML, Structurizr, and Markdown consume the resolved
  theme.
- Palette, typography, and layout are supported everywhere.
- Shape and edge tokens are best-effort where a renderer cannot express them;
  unsupported tokens produce a warning, never a silent fallback that changes
  semantics.
- Icons, tech-stack logos, and external asset fetches are out of scope for v1.1.

### Consequences

- Positive: in-house styling without forking; default output stays byte-stable;
  theme drift is detected.
- Negative: a theme schema, loader, adapter mapping, and test matrix to
  maintain; some renderer tokens degrade.
- Follow-ups: T-5.1–T-5.5; `docs/theming.md`; `schema/d4-theme.schema.json`;
  default theme export under `themes/default.yaml`.

---

## DEC-D4-029 — Configurable documentation root

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-002 Phase 5, T-5.6/T-5.7

### Context

D4 examples and the scaffold write generated pages under `docs/`. Projects often
already own `docs/` for hand-written documentation and want D4 output isolated,
for example under `.d4-docs/`. Changing the default or automatically prefixing
every render output would break v1.0 sidecars and the existing goldens.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Automatically rebase all relative outputs under `docs_dir` | One setting controls everything | Breaks existing `docs/...` outputs; double-prefix ambiguity |
| 2 | Explicit `{docs}` token in `render_targets.output` plus `docs_dir` | Backward compatible; one setting controls opted-in outputs | Requires editing outputs once to opt in |
| 3 | Scaffold-time setting only | No compiler/linter path changes | Changing the folder later requires rewriting every output |
| 4 | Separate `docs_dir` and `render_base` | Precise | Two overlapping path concepts |

### Decision

Choose option 2.

- `d4.config.yaml` adds `docs_dir`, default `docs`. It is relative to the config
  file (the project root) and must stay inside the project.
- `render_targets.output` may use the literal token `{docs}`. The compiler and
  linter replace it with `docs_dir` and resolve the result relative to the config
  file. Outputs without `{docs}` keep the v1.0 sidecar-relative behavior.
- `d4_init.py` gains `--docs-dir <path>` (default `docs`) and scaffolds outputs
  as `{docs}/architecture/...` with the matching `docs_dir`.
- Existing projects can keep explicit `docs/...` paths or migrate by replacing
  the leading `docs/` with `{docs}/` and moving the artifacts.
- A migration helper may rewrite outputs and move files, but it is opt-in.
- Zensical's `docs_dir` MUST match D4's `docs_dir`; the publishing helper checks
  this and fails with a clear diagnostic.
- Absolute paths and paths escaping the project root are configuration errors.

### Consequences

- Positive: projects can isolate generated docs under `.d4-docs/` without
  breaking existing sidecars; one config value controls opted-in outputs.
- Negative: `{docs}` is a small template convention in output paths; users must
  opt in once.
- Follow-ups: T-5.6 implementation; T-5.7 Zensical template; migration helper and
  docs; update the project starter and tests.

---

## DEC-D4-030 — Zensical publishing support depth

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-002 Phase 5, T-5.7/T-5.8; data-platform reference

### Context

The data-platform pilot builds a Zensical site from D4-generated Markdown pages
using `zensical/zensical:0.1.6`, a hand-maintained `nav`, Mermaid custom fences,
and link validation. Zensical is a static site generator, not part of D4's
compiler. A full site generator inside D4 would duplicate Zensical and take
ownership of project-specific navigation and theme choices.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Documentation guide only | No maintenance | Users still hand-build config and nav |
| 2 | Guide, pinned template, nav validator, CI pattern | Reusable; keeps Zensical project-owned; catches drift | One helper script and a template to maintain |
| 3 | Full `d4 docs` site generator | One command | Duplicates Zensical; fights project-owned nav/theme; scope creep |

### Decision

Choose option 2.

- Add `docs/publishing.md` with a minimal Zensical configuration, local and CI
  build commands, Mermaid fences, link validation, and static hosting guidance.
- Add `templates/publishing/zensical.toml` pinned to
  `zensical/zensical:0.1.6`, with placeholders for site name, docs root, and nav.
- Add a nav validator that checks:
  - Zensical `docs_dir` matches D4 `docs_dir` (default `docs`);
  - every D4-generated Markdown page and architecture index is reachable from
    the `nav`;
  - nav entries resolve to existing files.
  The validator reads the config and reports missing entries; it does not rewrite
  a project's hand-maintained nav in v1.1.
- Add a CI example that builds the site with the pinned image and fails on broken
  links.
- Do not add a `d4 docs` generator, commit `site/`, or own the Zensical theme.
- D4's own repository does not need a Zensical build; this is adopter support.

### Consequences

- Positive: projects get a reproducible publishing path without D4 owning their
  site; nav drift is detectable.
- Negative: nav remains project-maintained; users copy a template and wire one
  CI job.
- Follow-ups: T-5.7/T-5.8; keep the pinned image and template in sync with the
  data-platform reference; add a migration note for projects using `docs/` vs
  `.d4-docs/`.

---

## DEC-D4-031 — Discovery scope: preflight before inference

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-002 Phase 3, T-3.1/T-3.2

### Context

The independent review recommends automated architecture discovery. The
critical evaluation warns that discovery can make false claims and add
maintenance. The data-platform pilot showed that the immediate pain is not
inference: it is that an omitted root produces 62 false missing-annotation
errors, and users cannot tell a misconfigured run from a real model gap.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Full source/API discovery in v1.1 | High ambition | Large surface; false claims; unproven |
| 2 | Preflight doctor only | Fixes the observed pain; deterministic; low risk | No automatic model creation |
| 3 | Source/API discovery spike plus preflight | Evidence for a later decision | More work than the preflight alone |

### Decision

Choose option 2 for the v1.1 surface, with option 3's spike documented as
follow-up research.

- Add `tools/d4_doctor.py` as a preflight that reports:
  - config discovery and validity;
  - sidecar/theme/schema loading;
  - configured roots, missing roots, and file counts;
  - active entities and annotation coverage;
  - likely wrong-root cases (active entities with no annotations and no roots);
  - missing render artifacts;
  - actionable hints, not automatic edits.
- Doctor is advisory and deterministic. Exit `0` when no issues, `1` when it
  finds actionable issues, `2` for usage/config errors.
- Do not infer or write model entities from source/API definitions in v1.1.
  A discovery spike may record what can be inferred reliably; it does not merge
  production discovery.
- Keep `d4_linter.py` as the enforcement authority; doctor runs before it.

### Consequences

- Positive: users can diagnose root/annotation/artifact problems before a full
  lint; the pilot's false-error class gets an explicit explanation.
- Negative: annotation gaps still require manual fixes; discovery remains
  future work.
- Follow-ups: T-3.1 doctor implementation; T-3.2 discovery spike report; docs
  and tests.

---

## DEC-D4-032 — v1.1 release scope

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-002 Phase 6; `CHANGELOG.md`

### Context

The v1.1 plan contains more work than can be released safely at once. The
adoption work (config, docs root, themes, Zensical, doctor) and the registry
validation slice are implemented and tested. The remaining multi-repository
work — EXT/PER scoping, qualified annotations, root-to-sidecar mapping, the
system map, and the cross-system boundary audit — is a substantial model/UX
surface. Interop/contracts (D5/D6) are separate again.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Hold v1.1 until every planned phase lands | Complete plan | Long delay; untested scope; release risk |
| 2 | Release adoption + registry validation; defer the rest | Coherent, tested release | Multi-repo visualization not complete |
| 3 | Release only the theme/docs work; defer registry too | Smallest change | Registry validation is already useful and tested |

### Decision

Choose option 2.

**Included in v1.1.0:**

- `d4.config.yaml` root configuration and `{docs}` / `docs_dir`.
- Theme system, provenance, contrast validation, and custom-theme goldens.
- Zensical guide/template, nav validator, and CI build snippet.
- `d4_doctor.py` preflight and discovery spike report.
- `d4.registry.yaml` loading and cross-system target validation (Phase 2a).
- Draw.io L3 structural fix (also in v1.0.1).
- Architecture-assurance positioning in README/release messaging.

**Deferred to v1.2:**

- EXT/PER system scoping, qualified annotations, and config root-to-sidecar
  mapping.
- Registry-level system map and cross-system boundary audit.
- Additional system-map formats.
- Interop/contracts (D5/D6).

### Consequences

- Positive: a tested, useful release now; the multi-repo work gets a dedicated
  design and test cycle.
- Negative: cross-sidecar validation works, but cross-system edges are not yet
  visible in a system map; v1.1 release notes must state that.
- Follow-ups: v1.2 backlog; keep the registry slice marked "validation only" in
  the plan and docs.

---

## DEC-D4-033 — System-scoped EXT/PER identity

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-003 Phase 1, T-1.1

### Context

In a registry run, node IDs are currently global. Container and component IDs
include the system prefix, but `EXT-*` and `PER-*` do not. Two systems commonly
share an external name such as `EXT-STRIPE`; global uniqueness forces artificial
renames and makes annotations ambiguous.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Keep EXT/PER globally unique | No identity change | Artificial names; annotation friction |
| 2 | Scope EXT/PER by `system.id` | Natural multi-system identity | Annotations need context or qualification |
| 3 | Prefix IDs with the system, e.g. `EXT-PAY-STRIPE` | Global by construction | Breaking; verbose; changes diagrams |

### Decision

Choose option 2.

- `SYS`, `CNT`, and `CMP` IDs remain globally unique; `CNT`/`CMP` already include
  the system prefix.
- `EXT-*` and `PER-*` identity is `(system.id, ID)`. The same short external or
  person ID MAY appear in different systems.
- Within one system the short ID remains unique. Duplicate EXT/PER within a
  system is still an error.
- Cross-system relationships still target governed `CNT`/`CMP` nodes only;
  `EXT-*`/`PER-*` remain local/external endpoints.
- Diagrams and labels are unchanged; the system scope is metadata, not part of
  the displayed ID.
- The sidecar schema stays `1.0`; this is a registry/annotation identity change.

### Consequences

- Positive: systems can reuse external names naturally; no migration of
  diagrams; no schema bump.
- Negative: short annotations need a system context when the same ID exists in
  multiple systems; qualified annotations become necessary in registry runs.
- Follow-ups: T-1.1 implementation; T-1.2 qualified annotations; T-1.3
  root-to-sidecar mapping.

---

## DEC-D4-034 — Qualified annotations and root-to-sidecar mapping

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-003 Phase 1, T-1.2/T-1.3

### Context

Once EXT/PER IDs are system-scoped, a short `@arch-id: EXT-STRIPE` can match more
than one system. The linter also needs to know which roots belong to which
sidecar so an annotation found under a mapped root resolves in the right system.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Short annotations only; require global uniqueness | Simple | Reintroduces the collision problem |
| 2 | Qualified `SYS-ID/ID` plus short annotations when unambiguous | Backward compatible; explicit | One new annotation form |
| 3 | One annotation file per system | Explicit | New file format; migration |

### Decision

Choose option 2.

Accepted annotation forms:

```text
@arch-id: SYS-PAY.CNT-API
@arch-rel: REL-API-LEDGER-01
@arch-id: SYS-PAY/EXT-STRIPE
@arch-rel: SYS-PAY/REL-API-LEDGER-01
```

- The qualified prefix is a `SYS-*` ID followed by `/`.
- Short annotations remain valid when exactly one system owns the ID.
- An ambiguous short annotation is `D4-L054` and must be qualified.
- IaC tags accept the qualified form as well.
- Test names (`Test_REL_*`) resolve through the `--tests` root mapping. If a
  relationship ID exists in multiple systems and the test root is not mapped,
  the linter reports an ambiguity instead of guessing.

`d4.config.yaml` sidecar entries map roots to systems:

```yaml
sidecars:
  - path: pay/system.arch.yaml
    src: [pay/src]
    tests: [pay/tests]
    iac: [pay/iac]
  - path: billing/system.arch.yaml
    src: [billing/src]
    tests: [billing/tests]
```

- If sidecar-specific roots exist, the linter scans them per system.
- If roots are shared, short IDs resolve through the registry; ambiguity is
  `D4-L054`.
- CLI roots override config roots for all sidecars.

### Consequences

- Positive: backward-compatible annotations; unambiguous multi-system runs;
  per-sidecar roots become usable.
- Negative: one new annotation form and one diagnostic; test-name ambiguity still
  needs root mapping.
- Follow-ups: T-1.2/T-1.3; linter contract §3.2 and annotation tests.

---

## DEC-D4-035 — Registry-level system map

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-003 Phase 2, T-2.1–T-2.4

### Context

v1.1 validates cross-system edges but does not render them. Injecting them into
per-sidecar L1/L2/L3 views would change the visual contract, every golden, and
the meaning of a per-system context view.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Add cross-system edges to every per-sidecar L1 | Visible everywhere | Changes the visual contract and goldens |
| 2 | New registry-level `system-map` target | Clean separation; deterministic; optional | One more command/target |
| 3 | Generate a full docs site | More presentation | Out of scope; duplicates Zensical |

### Decision

Choose option 2.

- Add `d4_compile.py system-map --registry d4.registry.yaml --target mermaid --out ...`.
- Nodes are registered systems rendered as system boundaries/black boxes.
- Edges aggregate cross-system relationships by
  `(source_system, target_system, sync)` and include every constituent
  `SYS/REL` identity in the label.
- Deterministic sorting and provenance: `registry-sha256`, system count, edge
  count, target, generator. No sidecar hash.
- Mermaid is the first target. Draw.io/PlantUML/Markdown follow only if the
  Mermaid map proves useful.
- Per-sidecar L1/L2/L3 views remain unchanged.
- Add linter validation for a system-map artifact against the registry: missing
  or extra system nodes and edges reuse the existing diagram-content diagnostic
  family (`D4-L040`–`L043`) with a registry scope.
- Cross-system boundary audit is part of Phase 2; exact codes are recorded in
  the linter contract when implemented.

### Consequences

- Positive: cross-system edges become visible without breaking per-sidecar
  views or goldens.
- Negative: a second view family and provenance model; system-map formats beyond
  Mermaid are deferred.
- Follow-ups: T-2.1–T-2.5; registry hash contract; system-map golden.

---

## DEC-D4-036 — v1.2 interop scope

- **Date:** 2026-12-12
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-003 Phase 3/4; v1.2 release

### Context

v1.2 completes the multi-repository model and system map. Model import/export
and relationship contracts are a separate problem: import requires a D4 mapping
layer, and contract fields require a schema decision. Bundling them would delay
the multi-repo release and mix unlike risks.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Add import/export and contracts to v1.2 | One release | Large scope; schema risk |
| 2 | Keep the existing Structurizr export, defer import/contracts | Focused release; no schema change | No new interop capability |
| 3 | Defer all interop to v1.3 | Smallest v1.2 | Ignores existing export value |

### Decision

Choose option 2.

- v1.2 keeps the existing Structurizr DSL export as the interop baseline; the
  pinned Structurizr CLI validation remains in the gate.
- No D4 model import, LikeC4 adapter, or relationship contract fields in v1.2.
- D5 (interop direction) and D6 (contract fields) move to v1.3.
- The sidecar schema stays `1.0`.

### Consequences

- Positive: v1.2 ships multi-repo identity, annotations, system map, and audit
  without a schema change.
- Negative: import and contracts remain future work; v1.2 is export-only for
  interop.
- Follow-ups: v1.3 interop spike; decide D5/D6 there.

---

## DEC-D4-037 — v1.3 scope and roadmap shift

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-004; `agent-comms/from-data-platform/034-drawio-layout-unusable-at-scale.md`

### Context

The data-platform agent upgraded to v1.1.0 and found the Draw.io views unusable
at real density: a 25-container/117-edge L2 is 3255×1893 with labels over
2700 px, and a 14-node L3 already has overlapping labels. The compiler uses a
fixed 2-column/vertical-stack layout and emits no waypoints, so the
drawio-skill validator reports a misleading clean score.

The planned v1.3 Governed Intent work (EWPs, diff, contracts, evidence) is
important but cannot ship on top of an unusable primary visual.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Keep Governed Intent as v1.3; fix layout later | Preserves strategy sequence | Ships a known-bad primary view; loses trust |
| 2 | Make readability v1.3; shift Governed Intent to v1.4 | Fixes the blocker; focused release | Delays EWP work |
| 3 | Split v1.3 into layout + Governed Intent | Both in one cycle | Too broad; layout is substantial |

### Decision

Choose option 2.

- **v1.3 — Readable diagrams at scale:** layout, view scoping, readability
  diagnostics, Draw.io waypoints, data-platform acceptance.
- **v1.4 — Governed Intent:** EWPs, semantic diff, generic contract references,
  evidence schema, registry verify.
- **v1.5 — Verified Implementation:** annotation-aware scan, contract adapters,
  `d4 assure`, basic IaC linkage.
- **v1.6 — Governed Agent Execution.**
- **v1.7/v2.0 — Continuous Assurance.**

The 2026-12-13 strategy documents remain direction; their v1.3 prospect is
renumbered to v1.4.

### Consequences

- Positive: fixes the human-facing view before adding governance features.
- Negative: EWP/diff work moves out by one release.
- Follow-ups: PLAN-D4-004; T-1.1–T-5.2; data-platform acceptance.

---

## DEC-D4-038 — Deterministic built-in layout engine

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-004 T-3.1–T-3.4

### Context

Draw.io output currently uses a fixed grid. The feedback asks for ELK, Graphviz,
or Draw.io layout. The data-platform host has no Graphviz, and D4’s core promise
is a vendored Python toolchain with no package-manager dependency. An
external-only layout engine would not fix the reported environment.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Graphviz/ELK required | Mature layout | External dependency; absent on pilot host; version drift |
| 2 | Built-in deterministic layered layout | Portable; no new dependency; deterministic | More code to maintain |
| 3 | Draw.io layout engine | Native routing | Requires desktop binary; not deterministic across versions |

### Decision

Choose option 2.

- Implement a built-in layered layout: graph construction, SCC handling, layer
  assignment, barycenter ordering, coordinate assignment.
- Add orthogonal routing with waypoints and ports.
- Optional Graphviz/ELK adapters may be added later behind a capability flag;
  they must not be required for default output.
- Layout tokens remain themeable where safe; topology semantics are not.

### Consequences

- Positive: portable, deterministic, works on the pilot host.
- Negative: layout quality must be earned through tests and iteration.
- Follow-ups: T-3.1–T-3.4; high-density fixtures; data-platform acceptance.

---

## DEC-D4-039 — Separate view configuration

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-004 T-2.1–T-2.3

### Context

A single L2 view with 117 relationships is not useful. Teams need named views
filtered by relationship, protocol, classification, status, or tag. Adding
filters to `render_targets` would expand the sidecar schema and require a
migration; duplicating the sidecar is worse.

### Options

| # | Option | Pros | Cons |
| :--- | :--- | :--- | :--- |
| 1 | Extend `render_targets` in the sidecar | One file | Schema change; migration; model/presentation coupling |
| 2 | Separate `d4.views.yaml` | No schema change; reusable; explicit | One more artifact |
| 3 | CLI filters only | No config | Not declarative; hard to reproduce in CI |

### Decision

Choose option 2.

- Add a versioned `d4.views.yaml` with named views.
- Each view references a sidecar, level/focus, format, output, include/exclude
  filters, and optional readability budgets.
- The compiler and `compile-all.py` render views; the linter validates them.
- Existing `render_targets` remain unchanged.

### Consequences

- Positive: split dense views without changing the model; reproducible in CI.
- Negative: view definitions must be maintained alongside render targets.
- Follow-ups: T-2.1–T-2.3; docs; data-platform split views.

---

## DEC-D4-040 — Readability budgets and diagnostics

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-004 T-1.2/T-1.3, T-4.1

### Context

The linter checks IDs and structure but not whether a view is readable. A
25-container/117-edge L2 passes silently. The drawio-skill validator cannot
help because D4 emits no geometry.

### Decision

- Add configurable readability budgets per level/view: node count, edge count,
  viewport size, maximum label width, maximum crossings.
- Add diagnostics:
  - `D4-L057` density budget exceeded.
  - `D4-L058` label too wide or overlapping a node.
  - `D4-L059` edge through a non-incident node or excessive crossings.
- Defaults: warning at moderate density, error at hard density; per-view
  overrides.
- A dense view must be legible, split into named views, or rejected with an
  actionable message.

### Consequences

- Positive: density failures become visible in CI before publication.
- Negative: budgets need calibration; false positives must be tuned.
- Follow-ups: fixtures, docs, data-platform thresholds.

---

## DEC-D4-041 — Draw.io waypoints and layout hints

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-004 T-3.2/T-3.3

### Context

The drawio-skill validator reports 0 crossings because D4 emits no edge
waypoints; Draw.io invents routes at render time. If auto layout cannot reach a
good result, teams need a reproducible way to curate layout without hand-editing
generated artifacts.

### Decision

- Emit orthogonal waypoints and ports for every Draw.io edge.
- Keep full relationship IDs in machine-readable attributes when visible labels
  are truncated.
- Defer hand-authored layout hints to v1.4 unless v1.3 acceptance fails.
- If hints are added later, they must be a separate file keyed to the model hash
  and validated by the linter; generated artifacts remain deterministic.

### Consequences

- Positive: validator geometry becomes meaningful; routing can be checked.
- Negative: waypoint generation adds complexity.
- Follow-ups: T-3.2/T-3.3/T-4.2; revisit hints after the pilot.

---

## DEC-D4-042 — Edge-label cells and long-ID handling

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-004 T-3.3/T-4.1/T-4.3

### Context

The v1.3 geometry checks need to know where an edge label is rendered. Putting
the label on the edge cell leaves placement to Draw.io and makes overlap checks
approximate. The data-platform also has IDs up to 47 characters
(`SYS-DATA-PLATFORM.CNT-TELEMETRY.CMP-COLLECTOR`), which exceed a 240 px node at
the default font size.

### Decision

- Emit each edge label as an `edgeLabel` child cell of the edge with a relative
  `x` position. The compiler picks a position whose label box clears every node.
- Keep relationship IDs visible and never split them with `<br>`; wrap only at
  spaces. Node IDs remain in `[...]` badges.
- Do not wrap or split ID badges. If an ID overflows, raise `layout.node_width`
  in the project theme; do not change the ID or the sidecar.
- Calibrate label-width checks at 6.5 px per character for the default 12 px
  font; treat the result as a warning, not a hard error.
- Split a dense L2 by classification into named views rather than raising the
  global density budget.

### Consequences

- Positive: label placement is deterministic and geometry checks match Draw.io.
- Positive: long IDs are handled by presentation tokens, not model changes.
- Negative: projects with long IDs must set a wider `node_width`.
- Follow-ups: `docs/views.md`, `docs/theming.md`, pilot evidence EVD-04/EVD-05.

---

## DEC-D4-043 — v1.4 scope and roadmap position

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-005; `docs/internal/2026-12-13/V-1.3-prospect.md`

### Context

v1.3 was re-scoped to diagram readability. The original Governed Intent work —
EWPs, semantic diff, contract references, evidence, registry verification — was
deferred to v1.4. v1.3 is now released, so the deferred scope can proceed on a
usable visual foundation.

### Decision

- **v1.4 — Governed Intent:** EWPs, contract references, evidence schema,
  semantic diff, registry verify, and the umbrella CLI.
- **v1.5 — Verified Implementation:** annotation-aware evidence scan, contract
  adapters/compatibility, `d4 assure`, basic IaC linkage.
- **v1.6 — Governed Agent Execution.**
- **v1.7/v2.0 — Continuous Assurance.**

v1.4 is specification and deterministic validation, not an agent execution
engine or a general-purpose scanner.

### Consequences

- Positive: the assurance chain gets its artifact model before scanning.
- Negative: implementation evidence remains declared/annotated-only in v1.4.
- Follow-ups: PLAN-D4-005; T-1.1–T-6.5.

---

## DEC-D4-044 — Engineering Work Packages are a separate artifact

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-005 T-2.1–T-2.4

### Context

An EWP needs to reference architecture, contracts, acceptance criteria, evidence
requirements, and declarative permissions. Adding these fields to `.arch.yaml`
would expand the frozen sidecar schema and mix the model with work management.

### Decision

- EWPs live in a separate versioned `*.ewp.yaml` file.
- An EWP references stable D4 identities (`SYS-*`, `CNT-*`, `CMP-*`, `REL-*`)
  and contract IDs.
- The lifecycle is `draft` → `approved` → `in-progress` → `completed` or
  `rejected`.
- Permissions are declarative only; v1.4 does not enforce them.
- The sidecar schema remains `1.0`.

### Consequences

- Positive: no schema migration; EWPs can evolve independently.
- Negative: a project has one more artifact to maintain.
- Follow-ups: T-2.1–T-2.4; v1.6 lifecycle enforcement.

---

## DEC-D4-045 — Standard-neutral contract references

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-005 T-3.1–T-3.3

### Context

Architecture elements need to point at OpenAPI, AsyncAPI, JSON Schema, ODCS,
and future contract standards without D4 reimplementing those standards or
becoming a contract registry.

### Decision

- Add a separate `d4.contracts.yaml` with generic contract references.
- Each reference has an ID, kind, local path or external URI, version, owner,
  description, and optional `applies_to` architecture IDs.
- v1.4 validates existence, identity, ownership, and architecture references.
- v1.4 does not parse contract contents or assess compatibility; adapters are
  v1.5.

### Consequences

- Positive: one integration model for every contract standard.
- Negative: compatibility checks wait for v1.5.
- Follow-ups: T-3.1–T-3.3; v1.5 adapters.

---

## DEC-D4-046 — Evidence records and provenance

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-005 T-4.1–T-4.3

### Context

Validation results are currently ephemeral. Later assurance needs a common
record of what was checked, against which model or EWP, by which tool, with what
result and artifacts.

### Decision

- Add a separate `*.evidence.yaml` with versioned evidence records.
- A record carries an ID, type, status, subject references, command, result,
  provenance (`tool`, `tool_version`, optional hashes, `generated_at`), and
  artifacts (local path or external URI, optional SHA-256).
- v1.4 validates the records and local artifact hashes; it does not scan source
  or generate evidence.
- External URIs are accepted without fetching.

### Consequences

- Positive: every validator can emit a provenance-carrying record.
- Negative: evidence authoring is still manual in v1.4.
- Follow-ups: T-4.1–T-4.3; v1.5 scan and `d4 assure`.

---

## DEC-D4-047 — Semantic diff semantics and exit codes

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-005 T-5.1–T-5.2

### Context

Architecture changes need a deterministic, CI-friendly comparison that is
semantic rather than a textual YAML diff.

### Decision

- `d4 diff` compares two validated sidecars by stable ID.
- It reports added, removed, and changed entities, plus changed fields and
  render targets.
- Output is sorted by kind, ID, and field; JSON is stable.
- Exit codes: `0` no diff, `1` diff, `2` validation/usage error.
- A textual YAML diff is not part of the contract.

### Consequences

- Positive: CI can gate on architectural change without parsing prose.
- Negative: comments and formatting changes are intentionally invisible.
- Follow-ups: T-5.1–T-5.2; registry diff later if needed.

---

## DEC-D4-048 — Umbrella CLI delegates to first-class tools

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-005 T-1.2

### Context

D4 now has a compiler, linter, doctor, system map, views, and several new
validators. A single command surface improves adoption, but replacing the
existing tools would break scripts and CI.

### Decision

- Add `tools/d4.py` as a thin umbrella CLI.
- It delegates to `d4_compile.py`, `d4_linter.py`, and the new validators.
- Existing tools remain directly usable with unchanged contracts.
- The umbrella contains no validation logic of its own.

### Consequences

- Positive: one documented entry point without a rewrite.
- Negative: two ways to invoke the same command.
- Follow-ups: T-1.2–T-1.3; docs and skill updates.

---

## DEC-D4-049 — `D4-G*` diagnostic codes

- **Date:** 2026-12-13
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-005 T-1.1

### Context

`D4-E*` is the compiler namespace and `D4-L*` is the linter namespace. The new
governed-intent validators need stable codes without colliding with either.

### Decision

- Governed-intent validators use `D4-G*`.
- Initial ranges:
  - `D4-G001`–`D4-G009`: EWP structure and lifecycle.
  - `D4-G010`–`D4-G019`: architecture and contract references.
  - `D4-G020`–`D4-G029`: evidence records.
  - `D4-G030`–`D4-G039`: diff.
  - `D4-G040`–`D4-G049`: registry verification.
- Codes are documented in the relevant guide and in `docs/specification.md`.

### Consequences

- Positive: namespaces remain unambiguous.
- Negative: another prefix to learn.
- Follow-ups: T-1.1; docs.

---

## DEC-D4-050 — v1.5 scope and roadmap position

- **Date:** 2026-12-14
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-006

### Context

v1.4 delivered Governed Intent: EWPs, contract references, evidence records,
diff, and registry verification. The next step is independent verification of
the implementation trail, not agent execution.

### Decision

- **v1.5 — Verified Implementation:** annotation-aware evidence scan,
  declared-vs-annotated reporting, basic IaC linkage, contract content adapters
  and structural compatibility, `d4 assure`, and evidence index/exceptions.
- **v1.6 — Governed Agent Execution.**
- **v1.7/v2.0 — Continuous Assurance.**

v1.5 does not attempt full AST analysis, runtime drift, SBOM, or agent runtime
enforcement.

### Consequences

- Positive: CI can compare declared architecture with the annotation/IaC trail.
- Negative: coverage is only as good as the annotations; deep discovery remains
  later work.
- Follow-ups: PLAN-D4-006; T-1.1–T-6.4.

---

## DEC-D4-051 — Annotation scan reuses linter discovery

- **Date:** 2026-12-14
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-006 T-1.1–T-1.4

### Context

The linter already discovers `@arch-id`, `@arch-rel`, `ArchID` tags, and test
names. A second scanner would drift from the linter and produce different
findings for the same repository.

### Decision

- `tools/d4_scan.py` reuses the linter's discovery functions and regexes.
- The scan is read-only: it never edits the sidecar, source, or IaC.
- Missing/ghost findings are reported with the same ID semantics as the linter.
- The scan adds code-ref and IaC-linkage reporting, which the linter does not
  own.

### Consequences

- Positive: one discovery model; consistent findings.
- Negative: the scan depends on the linter module; refactors must keep both in
  sync.
- Follow-ups: T-1.1–T-1.4; shared tests.

---

## DEC-D4-052 — Contract compatibility is structural and basic

- **Date:** 2026-12-14
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-006 T-3.1–T-3.4

### Context

Full semantic compatibility for OpenAPI, AsyncAPI, JSON Schema, and ODCS is a
specialist problem. D4 should catch obvious breaking changes without pretending
to be a complete contract linter.

### Decision

- Add standard-specific adapters that parse the supported documents.
- `d4 contracts compat` reports structural breaking changes:
  removed paths/channels/properties, new required properties, type changes, and
  enum narrowing.
- Adapters do not resolve external `$ref` graphs or validate every standard
  keyword.
- `other` contracts remain reference-only.
- Findings are labelled as basic compatibility, not full semantic equivalence.

### Consequences

- Positive: useful CI gate without reimplementing contract standards.
- Negative: some breaking changes will be missed; specialist tools remain in
  the pipeline.
- Follow-ups: T-3.1–T-3.4; document limitations.

---

## DEC-D4-053 — `d4 assure` is an orchestrator with a stable report

- **Date:** 2026-12-14
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-006 T-4.1–T-4.4

### Context

Teams run scan, contracts, EWP, evidence, diff, and registry checks separately.
A single report with provenance is needed for CI and review, but duplicating
validator logic would create drift.

### Decision

- `tools/d4_assure.py` calls the shared loaders/validators and collects their
  findings.
- The report uses `assurance_version: "1.0"` with `status`, `generated_at`,
  `tool`, `tool_version`, `sections`, `summary`, and `provenance`.
- Exit codes: `0` pass, `1` findings, `2` usage/load error.
- The report is deterministic; only `generated_at` and external command outputs
  vary.
- `d4 assure` remains a thin orchestrator; individual tools stay first-class.

### Consequences

- Positive: one CI gate and one report.
- Negative: the report schema must evolve carefully.
- Follow-ups: T-4.1–T-4.4; docs.

---

## DEC-D4-054 — Exceptions are a separate, expiring artifact

- **Date:** 2026-12-14
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-006 T-5.1–T-5.3

### Context

Some findings are accepted deviations. Silently suppressing them loses the
audit trail; embedding exceptions in the sidecar expands the frozen schema.

### Decision

- Add a separate `*.exceptions.yaml` with ID, finding code, subject, owner,
  reason, created, expires, and approver.
- `d4 assure --exceptions` moves matching findings to an `exceptions` section.
- Expired exceptions do not suppress findings and are reported as errors.
- Exceptions never modify the architecture model or evidence records.

### Consequences

- Positive: explicit, time-bounded deviations with an audit trail.
- Negative: another artifact to maintain.
- Follow-ups: T-5.1–T-5.3; docs.

---

## DEC-D4-055 — Edge-aware label placement is v1.5.1

- **Date:** 2026-12-14
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** data-platform feedback 040; PLAN-D4-006

### Context

The data-platform requested label placement that avoids other edges' segments,
so removing portal navigation from a dense L2 view does not create a label
collision. This is a layout refinement, not part of the Verified Implementation
theme.

### Decision

- Keep the current node/label obstacle model in v1.5.0.
- Implement edge-segment obstacles in a v1.5.1 patch if the data-platform needs
  it for the L2-control split.
- `D4-L061` remains the gate in the meantime.

### Consequences

- Positive: v1.5 stays focused on assurance.
- Negative: dense-view label placement remains limited until v1.5.1.
- Follow-ups: v1.5.1; data-platform L2-control split.

---

## DEC-D4-056 — v1.6 scope is governed execution, not a runtime

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-007

### Context

v1.5 verifies the implementation trail. The next governance step is to define
what an agent may do with an approved EWP, without D4 becoming an agent runtime,
sandbox, or model manager.

### Decision

- **v1.6 — Governed Agent Execution:** agent profiles, execution requests,
  pre-flight checks, approvals, EWP lifecycle transitions, and action
  provenance.
- D4 does not run commands or agents, manage models/prompts, inject secrets, or
  enforce a runtime sandbox.
- Runtime evidence and continuous assurance remain v1.7+.

### Consequences

- Positive: explicit, auditable boundaries before an agent acts.
- Negative: enforcement depends on the execution wrapper honoring the check.
- Follow-ups: PLAN-D4-007; T-1.1–T-6.4.

---

## DEC-D4-057 — Agent profiles are a separate artifact

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-007 T-1.1–T-1.4

### Context

Agent capabilities, paths, actions, and approvers are not architecture model
data. Adding them to `.arch.yaml` would expand the frozen sidecar schema and
couple the model to a specific agent.

### Decision

- Add a separate `d4.agents.yaml` with `agents_version: "1.0"`.
- Each agent carries `id`, `name`, `owner`, `capabilities`, `repositories`,
  `paths`, `actions`, `approvals`, and an optional informational `model`.
- Agent profiles are declarative and do not grant runtime access.
- The sidecar schema remains `1.0`.

### Consequences

- Positive: no model migration; one profile can be reused across EWPs.
- Negative: another versioned artifact.
- Follow-ups: T-1.1–T-1.4; examples/docs.

---

## DEC-D4-058 — Execution requests carry embedded approvals

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-007 T-2.1–T-2.4

### Context

An execution request needs to bind an agent, EWP, actions, paths, approvals, and
outcomes. A separate approval file adds indirection; embedding approvals in the
request keeps the decision and its scope together.

### Decision

- Add a separate `*.execution.yaml` with `execution_version: "1.0"`.
- A request references an EWP and an agent, lists actions and paths, and carries
  approvals with `id`, `approver`, `status`, `scope`, `created`, `expires`, and
  `note`.
- Only approved, unexpired, scoped approvals are valid.
- The execution request records action status/result and evidence references;
  it does not execute commands.

### Consequences

- Positive: one auditable request per unit of agent work.
- Negative: approvals are self-asserted records, not an identity system.
- Follow-ups: T-2.1–T-2.4; approval expiry/scope checks.

---

## DEC-D4-059 — Pre-flight checks never execute commands

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-007 T-3.1–T-3.4

### Context

D4 should govern whether an action is allowed, not perform the action. Running
commands would require sandboxing, secrets, and runtime policy that belong to
the execution environment.

### Decision

- `d4 execute check` validates the request against the EWP and agent boundaries
  and approvals.
- It reports allowed/denied actions and findings; it never executes the
  `command` field.
- The execution wrapper is responsible for enforcing the check and recording the
  outcome.
- Evidence remains the proof of what actually happened.

### Consequences

- Positive: portable, safe, deterministic pre-flight.
- Negative: enforcement is only as good as the wrapper.
- Follow-ups: T-3.1–T-3.4; docs must state the boundary.

---

## DEC-D4-060 — EWP transitions are validated and audited

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-007 T-4.1–T-4.4

### Context

The EWP status was a free field. Governed execution needs an explicit lifecycle
and an audit trail of who moved a package between states.

### Decision

- Add an optional `transitions` list to the EWP schema.
- `d4 ewp transition` updates the EWP status and appends a transition record
  with `from`, `to`, `actor`, `at`, `reason`, and optional `approval`.
- Allowed transitions:
  - `draft` → `approved` / `rejected`
  - `approved` → `in-progress` / `rejected`
  - `in-progress` → `completed` / `rejected`
- `rejected` requires a reason; `completed` requires passing evidence when
  supplied.
- `d4 ewp validate` checks the latest transition matches the status.
- The command rewrites YAML and does not preserve comments; document it.

### Consequences

- Positive: explicit lifecycle and audit trail.
- Negative: YAML rewrite loses comments.
- Follow-ups: T-4.1–T-4.4; examples.

---

## DEC-D4-061 — Effective permission is the intersection

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-007 T-3.1

### Context

Both the agent profile and the EWP declare permissions. If either is treated as
sufficient, an agent could exceed the work package or the work package could
grant more than the agent is allowed.

### Decision

- An action and path must be allowed by **both** the agent profile and the EWP.
- A deny in either boundary wins.
- The check reports which boundary denied the action.
- Effective permissions are never broader than either boundary.

### Consequences

- Positive: least privilege; no silent escalation.
- Negative: authors must keep two permission blocks aligned.
- Follow-ups: T-3.1; docs/examples.

---

## DEC-D4-062 — High-impact actions require scoped, expiring approvals

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-007 T-2.3/T-3.2

### Context

Some actions (deploy, delete, network) are too risky to authorize with a generic
write permission. Approvals need scope and expiry so they cannot be reused
indefinitely.

### Decision

- `deploy`, `delete`, and `network` require an approved approval scoped to the
  action.
- Agent/EWP `approvals.required_for` can add more actions.
- Approvals have an expiry; expired approvals do not authorize.
- Approval identity is an approver string; D4 does not provide an identity
  provider.
- The assurance report distinguishes accepted approvals from missing/expired
  ones.

### Consequences

- Positive: explicit high-impact gates with an audit trail.
- Negative: approvals are declarative, not cryptographically verified.
- Follow-ups: T-2.3/T-3.2; docs and tests.

---

## DEC-D4-063 — v1.7 scope is continuous assurance from snapshots

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-008

### Context

v1.6 governs pre-flight execution. The remaining gap is detecting whether the
running system still matches the declared architecture and contracts. D4 should
not become an observability collector or runtime daemon.

### Decision

- **v1.7 — Continuous Assurance:** ingest runtime snapshots from external tools,
  detect drift against the declared model and contract index, and roll systems
  into a portfolio view.
- D4 does not collect live runtime data, run daemons, or remediate drift.
- Runtime evidence is a versioned artifact, like EWP/evidence/execution.

### Consequences

- Positive: drift becomes deterministic and reviewable without owning
  observability.
- Negative: freshness depends on external collection and snapshot cadence.
- Follow-ups: PLAN-D4-008; T-1.1–T-5.4.

---

## DEC-D4-064 — Runtime snapshots are a separate versioned artifact

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-008 T-1.1–T-1.4

### Context

Runtime observations are point-in-time data from external tools, not
architecture model fields. Mixing them into `.arch.yaml` would corrupt the
source-of-truth model and the frozen schema.

### Decision

- Add `*.runtime.yaml` with `runtime_version: "1.0"`.
- A snapshot carries `environment`, `collected_at`, `source`, `components`,
  `dependencies`, and `contracts`.
- Components reference declared IDs; dependencies reference node ID pairs;
  contracts reference contract IDs and observed versions.
- Snapshots are never edited by D4; the source tool owns collection.

### Consequences

- Positive: declared model and observed snapshot stay separate.
- Negative: another artifact and reference-mapping step.
- Follow-ups: T-1.1–T-1.4; docs/templates.

---

## DEC-D4-065 — Drift compares active declared elements and contracts

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-008 T-2.1–T-2.4

### Context

A drift report must distinguish a missing runtime component from an undeclared
one, and a version/status mismatch from a stale snapshot.

### Decision

- Compare active declared CNT/CMP with observed components:
  missing, undeclared, status drift (`planned`/`deprecated` observed running),
  technology drift.
- Compare declared active relationships with observed dependencies:
  missing and undeclared dependencies.
- Compare declared contract versions with observed contract versions.
- Report stale snapshots using `--max-age-hours` (default 24).
- Inactive/planned elements are not treated as required runtime components, but
  a runtime observation of a planned/deprecated element is status drift.

### Consequences

- Positive: actionable, non-destructive drift categories.
- Negative: partial snapshots may report false missing components unless scoped
  by environment or filtered inputs.
- Follow-ups: T-2.1–T-2.4; document environment scope.

---

## DEC-D4-066 — D4 ingests snapshots; it does not collect runtime data

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-008 T-2.3

### Context

Collecting runtime state directly would require cloud/Kubernetes credentials,
provider SDKs, long-running agents, and operational ownership. D4 should remain
portable and deterministic.

### Decision

- D4 validates and compares snapshots only.
- Snapshot freshness is checked from `collected_at`; stale snapshots are
  findings, not a reason to query live systems.
- External collectors are responsible for scheduling and authentication.

### Consequences

- Positive: no credentials or live dependencies in D4.
- Negative: drift detection is only as fresh as the snapshot.
- Follow-ups: T-2.3; docs must state the ingestion boundary.

---

## DEC-D4-067 — Portfolio is a rollup, not a new validator

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-008 T-4.1–T-4.4

### Context

Multiple systems need one attention view across assurance reports and drift
snapshots. Re-running validators in the portfolio would duplicate logic and
make reports inconsistent.

### Decision

- `d4 portfolio` loads a registry, assurance reports, and runtime snapshots.
- It maps reports/snapshots to systems and rolls up existing status/findings.
- Drift for a supplied snapshot is computed with the shared `d4 drift`
  comparator against that system's registered sidecar.
- Per-system attention is `ok`, `warning`, `critical`, or `unassured`.
- It does not re-run the scan/contracts/EWP/evidence/execution assurance
  validators or invent new severity rules beyond the inputs.

### Consequences

- Positive: consistent, fast portfolio rollup.
- Negative: inputs must be generated by the individual commands first.
- Follow-ups: T-4.1–T-4.4; CI artifact wiring docs.

---

## DEC-D4-068 — Drift is an additive `d4 assure` section

- **Date:** 2026-12-15
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-008 T-3.1–T-3.3

### Context

Teams already use `d4 assure` as the single CI report. Runtime drift should be
visible there without breaking the report contract.

### Decision

- Add `--snapshot` to `d4 assure`.
- Add a `drift` section with the snapshot path, counts, and findings.
- Keep `assurance_version: "1.0"`; the section is additive.
- Existing sections and exit-code semantics are unchanged.

### Consequences

- Positive: one report covers declared, implementation, execution, and runtime.
- Negative: the report schema grows by one optional section.
- Follow-ups: T-3.1–T-3.3; docs.

---

## DEC-D4-069 — v2.0 scope is operational conformance from a declared risk policy

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-009

### Context

v1.4–v1.7 delivered governed intent, verification, execution governance, and
continuous assurance. Teams can produce assurance and portfolio reports, but
there is no declarative way to say which controls a system needs for its risk
level or to evaluate a report against those expectations.

### Decision

- **v2.0 — Consolidation:** add an operational conformance and risk-based
  governance model over existing assurance and portfolio reports.
- An organization declares risk tiers and system assignments in a separate
  versioned governance policy.
- D4 evaluates existing assurance reports against the policy; it does not
  re-run validation or become a remediation/workflow engine.
- Sidecar schema remains `1.0`.

### Consequences

- Positive: risk-based expectations become explicit, versioned, and
  deterministically checkable.
- Negative: policies add another artifact that must be maintained and reviewed.
- Follow-ups: PLAN-D4-009; T-1.1–T-4.4.

---

## DEC-D4-070 — Policy is a separate artifact with four closed risk tiers

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-009 T-1.1–T-1.4

### Context

Risk classification and control budgets are organizational policy, not
architecture model fields. Mixing them into `.arch.yaml` would change the
frozen sidecar schema and separate system concerns poorly.

### Decision

- Add `d4.policy.yaml` with `policy_version: "1.0"`.
- Require `default_tier`, closed tier definitions `low`, `medium`, `high`, and
  `critical`, and optional `systems` assignments (`id`, `tier`, optional
  `owner`, `rationale`, `notes`).
- Unlisted systems use `default_tier`; duplicate system assignments and
  unknown keys fail with `D4-G120`.
- Risk classification is system-level in v2.0; component-level classification
  is deferred.

### Consequences

- Positive: policy is explicit, versioned, and independent of architecture
  models and registries.
- Negative: system-level tiers are coarse; teams needing granularity must wait
  for component-level risk decisions.
- Follow-ups: T-1.1–T-1.4; policy template/example.

---

## DEC-D4-071 — Tier requirements are sections, budgets, and freshness

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-009 T-1.1, T-2.1

### Context

A risk policy must be enforceable from existing D4 reports without duplicating
validator logic or growing into a general workflow language.

### Decision

- Each tier declares optional:
  - `required_sections` from the closed assurance section set (`scan`,
    `contracts`, `ewp`, `evidence`, `execution`, `drift`, `diff`, `registry`);
  - `max_errors` (default `0`);
  - `max_warnings` (non-negative integer or null for unlimited; default null);
  - `max_snapshot_age_hours` (non-negative number or null; default null).
- Required sections must be present and must not have status `error`
  (`D4-G121`).
- Report status/errors beyond `max_errors` violate the policy (`D4-G122`);
  warnings beyond `max_warnings` violate the policy (`D4-G123`).
- When `max_snapshot_age_hours` is set, the report's drift `collected_at` must
  be present, valid, and within the threshold relative to `--now` (`D4-G124`).
- Policy violations are conformance findings; they never hide the underlying
  assurance warnings/findings.

### Consequences

- Positive: enforcement is closed, deterministic, and built from existing
  report structure.
- Negative: policy can only express section coverage, budgets, and snapshot
  freshness; richer control semantics need future decisions.
- Follow-ups: T-1.1, T-2.1; docs/conformance.

---

## DEC-D4-072 — Conformance is deterministic and report-driven

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-009 T-2.1–T-2.3

### Context

Teams already generate an assurance JSON report. Conformance should be a
reviewable, reproducible evaluation of that evidence without rerunning
validators.

### Decision

- `d4 conformance --policy <file> --assurance <report.json>` emits a report with
  `conformance_version: "1.0"`, `status` (`conformant`/`non-conformant`),
  policy, resolved system/tier/source, assurance summary, requirements,
  findings, and summary.
- The system resolves from `--system` or a single sidecar in
  `provenance.sidecars`; ambiguity/missing provenance is `D4-G125`.
- `--now` fixes snapshot freshness evaluation; JSON output is stable.
- Exit codes: `0` conformant, `1` non-conformant, `2` usage/load error.
- Policy load/validation errors use `D4-G120`; conformance input/usage errors
  use `D4-G125`.

### Consequences

- Positive: conformance is deterministic and independently runnable in CI.
- Negative: callers must keep the assurance report and sidecar provenance
  available.
- Follow-ups: T-2.1–T-2.3; CI guide.

---

## DEC-D4-073 — Portfolio policy integration is additive

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-009 T-3.1–T-3.2

### Context

Portfolio already rolls up assurance and drift attention. Risk tier and
conformance should be visible there without breaking existing consumers.

### Decision

- Add optional `--policy` to `d4 portfolio`.
- Without `--policy`, existing output and behavior are unchanged.
- With `--policy`, add top-level `policy` (`path`, `default_tier`), per-system
  `risk` (`tier`, `source`) and `conformance` (`status`, `summary`, `findings`),
  and summary counts `conformant`/`non_conformant`.
- A `non-conformant` system becomes attention `critical`; a system with no
  assurance report remains `unassured`.
- Keep `portfolio_version: "1.0"`; policy fields are additive.

### Consequences

- Positive: leadership gets one risk-aware attention view without losing
  existing report semantics.
- Negative: portfolio JSON gains optional fields; consumers should ignore
  unknown keys they don't need.
- Follow-ups: T-3.1–T-3.2; docs/portfolio.

---

## DEC-D4-074 — Consolidation documents the governance chain and boundaries

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-009 T-4.1–T-4.4

### Context

The governance artifacts and commands have accumulated across v1.4–v1.7.
v2.0 should consolidate the operating model without turning into a runtime
platform or collecting new data.

### Decision

- Add a consolidated [governance overview](../governance.md) linking the chain:
  architecture model → EWP/contracts → execution → evidence → assurance →
  runtime snapshot/drift → portfolio → policy/conformance.
- Add dedicated policy and conformance guides and spec §9.8; reserve
  `D4-G120`–`D4-G139` for policy/conformance.
- Risk tiers remain system-level; D4 does not provide live collection,
  dashboards, remediation, agent runtime, workflow execution, security/SBOM
  scanning, or automatic exception approval.
- Record a data-platform policy/conformance pilot and release `v2.0.0`.

### Consequences

- Positive: one coherent governance model for humans and agents, with clear
  boundaries and traceable diagnostics.
- Negative: more docs to maintain; index/link checks keep navigation honest.
- Follow-ups: T-4.1–T-4.4; pilot evidence and release.

---

## DEC-D4-075 — v2.1 modernizes the default visual style only

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-010

### Context

The built-in default theme was functional but visually dated. Diagrams are the
primary human-facing interface for D4, so a modern default look improves
adoption without changing traceability.

### Decision

- Update the **default** theme palette, typography stack, rounded component and
  external shapes, and light canvas.
- Keep every semantic visual invariant (ID badge, anatomy, status suffixes,
  async dashes, cross-boundary lock, deprecated muting, deterministic
  ordering) unchanged.
- Do not change the sidecar schema, model, linter diagnostics, or custom-theme
  compatibility.

### Consequences

- Positive: diagrams look modern and readable without hand-styling.
- Negative: existing default-theme artifacts must be regenerated.
- Follow-ups: PLAN-D4-010 T-1.1–T-2.3.

---

## DEC-D4-076 — Default typography/canvas tokens are applied by adapters

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-010 T-1.2

### Context

Typography and canvas were applied only when a non-default theme was active, so
the built-in default could not reliably use a modern font stack or canvas tone.

### Decision

- Mermaid applies `typography.font_family`.
- Draw.io applies `typography.font_family`, `typography.body_size`, and
  `canvas.background`.
- PlantUML applies `typography.font_family`, `typography.body_size`, and
  `canvas.background`.
- Structurizr remains palette/style-only and does not silently apply unsupported
  typography.
- Warnings for unsupported tokens remain unchanged.

### Consequences

- Positive: default and custom themes render consistently.
- Negative: default artifacts change and must be regenerated.
- Follow-ups: PLAN-D4-010 T-1.2; docs/spec update.

---

## DEC-D4-077 — Draw.io actor glyphs render at a fixed size with a companion label cell

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-010 (v2.1.1 patch); data-platform adoption feedback

### Context

Draw.io's `umlActor` shape paints across its entire cell, so person nodes on
full layout boxes (e.g. 340×100) render as stretched, wide figures. Data-platform
v2.1 adoption feedback reported actors as "very wide and stretched".

### Decision

- Person nodes using the `actor` shape emit a fixed draw.io-native glyph cell
  (`n-<id>`, `value=""`, 40×80, clamped to the layout box, horizontally
  centered, top-aligned).
- The full four-part label moves to a companion text cell (`l-<id>`) that
  spans the layout-box width directly below the glyph, so label wrapping is
  unchanged.
- Actor edge ports use compensating glyph-relative `exitX/exitY`/`entryX/entryY`
  fractions, not clamped to `[0, 1]`; with `exitPerimeter=0`/`entryPerimeter=0`
  every port resolves to the original layout-box port point, so waypoints,
  orthogonality, and geometry diagnostics are unchanged.
- Non-actor `shapes.person` themes keep the single labeled node cell; Mermaid,
  PlantUML, and Structurizr are unaffected.

### Consequences

- Positive: actors keep human proportions at any node size; labels and edge
  behavior are unchanged.
- Negative: default-theme drawio artifacts change and must be regenerated;
  contract §7.1/§7.2 gains the glyph and label-cell rules.
- Follow-ups: compiler contract §7.1/§7.2; spec §4.1 renderer row;
  `tests/test_drawio_actors.py`.

---

## DEC-D4-078 — Scoped warning budgets are per-code and per-section, additive to the total budget

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-011; data-platform v2.0 adoption feedback (045)

### Context

The v2.0 total `max_warnings` counts all assurance warnings together. The
data-platform pilot reported a masking risk: IaC-linkage warnings
(`D4-G054`) and reference-only contract warnings (`D4-G077`) share one total,
so a new contract warning can hide under known linkage debt. The pilot asked
for section-specific or warning-code budgets (or severity classes).

### Decision

- Add optional tier fields to `d4.policy.yaml` (`policy_version` stays
  `1.0`; existing policies validate unchanged):
  - `max_warnings_by_code` — `D4-Gxxx` code to a maximum count of warning
    findings with that code across the whole report;
  - `max_section_warnings` — assurance section name to a maximum count of
    warning findings in that section.
- `d4 conformance` counts warning findings from `sections[*].findings`
  (`severity == "warning"`), reports observed per-code/per-section counts in
  the conformance report, and emits `D4-G126` (per code) / `D4-G127` (per
  section) when a scoped budget is exceeded.
- Scoped budgets never relax the total `max_warnings` budget; all budgets
  must hold. Errors stay total-only (`max_errors` unchanged).
- `d4 portfolio --policy` surfaces the findings through its existing
  per-system conformance payload; no new portfolio shape.

### Consequences

- Positive: known debt cannot mask new warnings; budgets can be tightened
  per category as findings close.
- Negative: policies gain two more fields to reason about; conformance
  reports gain observed-count keys.
- Follow-ups: spec §9.8, `policy.md`, `conformance.md`, `portfolio.md`,
  `governance.md`, `tests/test_policy.py`, `tests/test_conformance.py`,
  `tests/test_portfolio.py`; payment policy fixture demonstrates the fields.

---

---

## DEC-D4-079 — Stronger default external fill and adapter-complete cross-boundary width

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-012; data-platform v2.1 adoption feedback (046)

### Context

Feedback 046 accepted the v2.1 default style but noted: external
(`#F1F5F9`) and component (`#F8FAFC`) fills are close and boundary/component
share a fill, so a slightly stronger external fill would help
monochrome/print; mono printing finds pale fills and 1.5px red cross-boundary
edges faint, so a heavier cross-boundary width (1.75–2) would be a useful
option. The width token was already applied by Mermaid, Draw.io, and
Structurizr but not PlantUML.

### Decision

- Default `palette.external.fill` changes `#F1F5F9` → `#E2E8F0` (contrast
  8.40:1 with external text `#334155`; distinct from component and boundary
  fills). Deprecated and cross-boundary colors are unchanged — both sit near
  the WCAG AA threshold and must not be lightened.
- PlantUML's cross-boundary rel tag emits
  `$lineThickness={palette.cross_boundary.width}` (supported since
  C4-PlantUML 2.10.0; no minimum bump), completing the theme-driven
  cross-boundary width across Mermaid, Draw.io, PlantUML, and Structurizr.
- The print recipe is documented: raise `palette.cross_boundary.width` (and
  optionally element border widths) in a project theme rather than
  lightening colors.

### Consequences

- Positive: external systems read as distinct in monochrome/print; the
  cross-boundary weight is controllable everywhere.
- Negative: default-theme artifacts change and must be regenerated; the
  default theme hash changes.
- Follow-ups: spec §4.1/§9; `theming.md`; compiler contract §7.3/§8;
  `tests/test_classic_theme.py`.

---

## DEC-D4-080 — The pre-v2.1 look ships as a vendored classic theme

- **Date:** 2026-12-18
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-012; v2.1 adoption request (032 deferred item)

### Context

The v2.1 modernization replaced the default look; projects wanting the
historical appearance had to reconstruct it by hand. The v2.1 adoption
request offered a named `classic.yaml` theme on request.

### Decision

- Ship `themes/classic.yaml` at the repository root reproducing the
  pre-v2.1 default: the v1.x palette, element `border_width: 2`,
  cross-boundary width `2`, rectangle component/external shapes, `#FFFFFF`
  canvas, and no custom font stack (`font_family: []` keeps renderer default
  fonts).
- Layout tokens are identical to the modern default, so geometry and edge
  routing match exactly.
- The classic theme is a normal theme file (`theme_version: "1.0"`,
  `extends: default` semantics via the loader merge); it is selected with
  `--theme themes/classic.yaml` or copied into a project's `themes/`
  directory. Renderer token warnings behave as for any custom theme.

### Consequences

- Positive: the historical look is one file away and cannot drift silently
  from the documented values; new projects keep the modern default.
- Negative: the file must be maintained if the theme schema changes;
  Mermaid/PlantUML emit expected token warnings for shapes/border widths.
- Follow-ups: `docs/theming.md` classic-theme and print sections;
  `tests/test_classic_theme.py`.

---

## DEC-D4-081 — Actor slots reserve label height; row/channel math is height-aware

- **Date:** 2026-12-19
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-013; data-platform v2.1.1 adoption feedback (047)

### Context

The v2.1.1 two-cell actor design left only `node_height − 80` (20 px at the
default) for the label cell, while three 12 px label lines need ≈ 43 px. The
text overflowed ≈ 23 px below the slot, and bottom edge ports — which resolve
to the original layout-box bottom — started inside the actor's label text in
9 of 12 actor-bearing views; edge labels also overlaid actor labels because
the modeled label box did not contain the overflowed text.

### Decision

- Person nodes rendered with the `actor` shape get slot height
  `max(node_height, ACTOR_GLYPH_HEIGHT + lines × 16)` (one 16 px line per
  label part; 128 at the default `node_height: 100`).
- The label cell fills the slot below the glyph (top-aligned), so the label
  never overflows and bottom ports at the slot bottom sit below the text;
  edge-label obstacle placement now models the real text area.
- `_place_layers` sizes layers by the tallest node and keeps per-node box
  heights; outer columns use a per-side pitch and a side-wide row grid
  (cumulative row tops aligned across columns); `_row_gap` reads the row's
  actual top/height and returns identical channels when all heights are
  uniform — views without actors keep byte-identical geometry.
- Port sides/waypoint topology are unchanged; ports stay on the slot
  perimeter with compensating glyph fractions.

### Consequences

- Positive: labels, ports, and edge labels no longer collide; the glyph keeps
  its 40×80 draw.io-native proportions.
- Negative: actor-bearing views grow one 28 px band per actor slot; layout
  internals (row grid, row gap) are height-aware — geometry goldens for
  actor views change and must be regenerated.
- Follow-ups: compiler contract §7.1; `tests/test_drawio_actors.py`;
  `tests/test_layout.py`; data-platform adoption (comms 037).

---

## DEC-D4-082 — External layout engines (ELK/Dagre/GraphViz) are deferred, with explicit reconsideration triggers

- **Date:** 2026-12-19
- **Status:** accepted (deferred)
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-001 (v1.3 deterministic layout); data-platform feedback 034/047

### Context

D4's Draw.io geometry comes from the custom deterministic Sugiyama pipeline in
`tools/d4_layout.py` (SCC collapse, longest-path layering, barycenter sweeps
with ID tie-breaks, layer wrapping, outer columns by connectivity, orthogonal
port routing, label obstacle placement). The question was raised whether
ELK, Dagre, or GraphViz should replace or augment it.

Assessment: the custom pipeline governs only the Draw.io target (Mermaid,
PlantUML, and Structurizr lay themselves out), the committed geometry is part
of the assurance gate (provenance hashes, drift, linter checks
`D4-L058`–`D4-L061`), and the v1.3 rewrite exists because auto-layout was
"unusable at scale" (feedback 034). External engines add runtime
dependencies (Node/JVM or a native binary) against a pure-Python vendored
toolchain, are deterministic per-version rather than per-environment, and
still require a new adapter to satisfy the orthogonal/port/label contract.
Pilot views top out at 27 nodes, which the current pipeline handles.

### Decision

- Keep the custom deterministic pipeline as the default and contract of
  record. Do not adopt an external layout engine now.
- Record explicit triggers for reconsideration:
  1. Pilot views routinely exceed ~40–50 nodes and crossing/label complaints
     survive in-pipeline tuning.
  2. A concrete defect class the pipeline cannot fix appears in pilot
     feedback (channel congestion, many parallel same-pair edges, mixed
     directions). Sharpened per pilot feedback 053: "label placement cannot
     find a clear slot at the theme's declared display width" — measurable
     as the `D4-L061` count under a reader profile.
  3. The ecosystem standardizes a deterministic path — e.g., draw.io's
     bundled ELK becomes CLI-exposed and version-stable — making an
     externally pinned engine cheaper to adopt.
- If a trigger fires, adopt ELK (via pinned `elkjs` container) as an
  **optional** layout backend: engine name/version stamped into the
  provenance header, output required to satisfy the same §7.1 contract
  (ports, orthogonal waypoints, channels), the linter geometry checks as the
  acceptance gate, and the custom pipeline retained as default. Dev-time
  comparison tooling (crossing counts, label collisions) never enters the
  gate.
- Cheaper in-pipeline improvements (barycenter sweeps, channel congestion,
  label placement) remain the first response to layout-quality feedback.

### Consequences

- Positive: determinism, vendoring, and the geometry gate stay intact; the
  reconsideration bar is explicit instead of ad-hoc.
- Negative: dense-view layout quality depends on continued in-pipeline
  investment; the triggers require pilot feedback to detect.
- Follow-ups: ask the data-platform pilot whether any trigger is active
  (comms 038); revisit at the next roadmap planning round.

---

## DEC-D4-083 — All adapters share one label anatomy, palette tagging, and truncation budget

- **Date:** 2026-12-19
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-014; data-platform reviews 049/050 (§C, P1 item 2)

### Context

Reviews 049/050 audited all committed SVGs across the four renderers and
found adapter drift: PlantUML rendered the L1 system in the C4 default blue,
leaked tag ids as stereotypes (`«d4_ext»`) and raw type enums as technology
lines, and drew relationship labels in a serif face wrapped at ~20
characters; Structurizr rendered sidecar description prose inside every
element; Mermaid ignored the D4 boundary style on clusters (classDef is not
honoured on subgraphs); and only Draw.io applied the label truncation
budget.

### Decision

- PlantUML: tag the L1 `System` and the L2/L3 boundary macros with
  `d4_system` (boundary palette; `d4_deprecated` when deprecated), emit
  `hide stereotype`, build element labels from `node_parts` with creole
  (`[ID]` / `**title**` / `//stereotype//` / standards), leave the C4
  technology/description parameters empty, wrap relationship labels with the
  shared truncation budget, and set `skinparam ArrowFontName` from the theme
  stack.
- Structurizr: element declarations carry an empty description positional
  (sidecar prose stays in the markdown node notes); relationship labels use
  the shared truncation budget.
- Mermaid: emit an explicit `style <boundary-alias>` line with the
  `sysBoundary`/deprecated palette for L2/L3 clusters; edge labels use the
  shared truncation budget joined with `<br/>`.
- `d4_model.edge_label_lines` is the one truncation builder; Draw.io output
  is unchanged (it already truncated).
- The reader profile, anatomy redesign, per-adapter legends, font strategy,
  and the generated-page template are explicitly deferred to the next round
  with the pilot's re-review loop.

### Consequences

- Positive: one model renders with one anatomy, one palette, and one label
  budget in all four renderers; PlantUML/Structurizr/Mermaid artifacts
  shrink (no leaks, no prose, truncated labels).
- Negative: PlantUML/Mermaid/Structurizr artifacts change and must be
  regenerated; relationship-label text is truncated outside Draw.io (full
  text remains in the generated page's relationships table).
- Follow-ups: compiler contract §6/§8/§9; docker render spikes; pilot
  re-review of regenerated artifacts.

---

## DEC-D4-084 — Reader-first sizing is a declared display width, a shipped profile, and a linter budget

- **Date:** 2026-12-19
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-015; data-platform review 049 (§B, P1)

### Context

Review 049 measured the core problem: at a 688 px docs column the generated
diagrams render at a median 0.34 scale (Draw.io), so a 12 px body lands at
≈ 4 px — and the readability budget in the linter is computed from Draw.io
geometry only, so every render passes. P1 asked for a reader profile with a
larger type scale and tighter wrap as the default for published
documentation, a lint rule for effective font size at the declared display
width, and display-width/min-scale in the provenance header.

### Decision

- New optional theme token `layout.display_width` (default absent): the
  width the diagram is displayed at (for example the docs content column).
- When declared, the provenance header records ` display-width=<n>` on every
  artifact; the linter verifies it against the theme (D4-L020 on mismatch).
- New linter diagnostic `D4-L062` (warning): for Draw.io artifacts, when
  `body_size × display_width / natural canvas width < 9` — the review's
  reader-first bar. Geometry label metrics (D4-L058/L061) scale with the
  theme body size instead of assuming 12 px.
- Ship `themes/reader.yaml` (body 14 / title 18, wrap 1100,
  display_width 688) as the recommended publishing profile. The modern
  default remains the full-size profile; publishers opt in per theme, which
  makes the reader profile the default for published documentation without
  changing inspection-size output for existing projects.
- Non-Draw.io artifacts have no compiler-known natural size: the declared
  width still travels in their header, and per-renderer measurement stays
  with publisher capture scripts. Extending the budget by parsing committed
  rendered SVGs is recorded as a follow-up.
- Dense views can still warn below 9 px at a column; splitting the view
  (D4-L057) remains the fix — the standard does not shrink text further.

### Consequences

- Positive: the reader problem is measurable and enforceable at the
  standard level; publishers get the numbers in provenance.
- Negative: another theme token and header field to document; adopting the
  reader profile changes an adopting project's artifacts.
- Follow-ups: pilot adoption and re-measurement (their capture scripts);
  v2.7 page-template and anatomy work (PLAN-D4-016 to follow).

---

## DEC-D4-085 — Budget-aware sizing: type-scale-aware placement metrics, outer width cap, and scaled viewport budget

- **Date:** 2026-12-19
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-016; data-platform review 052 (items 1–5)

### Context

Pilot review 052 verified the v2.6 reader profile end to end but found it
not adoptable on dense models: label placement did not scale its obstacle
model with the 14 px type scale (120/111 `D4-L061` overlaps), narrow nodes
could not hold the text (187 `D4-L058`), taller rows breached the hard
viewport, `max_layer_width` did not constrain outer columns (L3-spark stayed
2393 px wide), and `D4-L062` used geometry canvas bounds rather than
published bounds (+34 % on L1).

### Decision

- Placement label metrics (width 6.5 px/char, height 16 px/line) scale with
  the theme body size, matching the v2.6 geometry-check scaling.
- New optional theme token `layout.outer_max_width` (default 0 = unlimited):
  outer columns wrap by width as well as height — when more columns would be
  needed than the cap allows, columns stack more nodes and grow taller (the
  height cap yields to the width cap).
- The D4-L057 hard viewport budget scales with the theme body size
  (2400×1600 × body/12), so a reader profile's taller rows are not penalized
  for the type scale itself.
- `canvas_size` includes edge-label boxes (published-bounds estimate) and
  the `D4-L062` message states it is a geometry-based estimate.
- The reader profile ships `node_width: 280` (fits the 14 px scale) and
  `outer_max_width: 800`; long-ID models keep their own `node_width`
  override.

### Consequences

- Positive: the reader profile narrows views with many outer nodes, fits its
  own type scale, and the viewport budget stops penalizing the type scale;
  geometry-based bounds track published bounds more closely.
- Negative: artifacts compiled under themes using the new tokens change;
  dense models may still warn until placement is fully label-aware.
- Follow-ups: pilot three-theme re-verification; page-template items (050)
  remain staged in PLAN-D4-016 Phase 2.

---

## DEC-D4-086 — Generated pages use a Name-first template with HTML table hooks, flat relationship rows, and a class legend

- **Date:** 2026-12-19
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-016 Phase 2; data-platform review 050 (D4 items 1–7)

### Context

Review 050 audited the generated Markdown pages: four filtered views shared
one ID-first H1, the metadata line carried `Focus: —` and `Raw Mermaid`
jargon, the Nodes table duplicated Kind/Type enums and shipped always-empty
Standards columns, the Relationships table overflowed the content column
with stacked ID chips (rows up to 509 px), node notes buried the owner, and
no legend explained the visual classes.

### Decision

- Titles are `Name — L<level> <View>`, appending the named-view name for
  filtered views so no two pages share an H1; the traceability ID moves to
  the metadata line as a code chip.
- The metadata line omits `Focus` when absent and labels the Mermaid link
  `Mermaid source`.
- Nodes and Relationships render as HTML tables with `d4-*` class hooks
  (`d4-table`, `d4-id`, `d4-status`, `d4-std`, `d4-muted`); the Kind column
  shows human kind/type labels (never the raw enum); columns empty in every
  row are omitted; relationships expand to one row per relationship with
  the endpoint's human name and a muted ID beneath.
- Node notes render name-first with the ID chip and `owner:` meta before the
  description.
- A `## Legend` section renders one theme-styled chip per visual class in
  the view, plus cross-boundary and async notes (closes 049 P3.16).
- The styling ships as `templates/publishing/d4-docs.css`, documented in
  `docs/publishing.md` §7.

### Consequences

- Positive: pages read as documentation rather than a database dump; tables
  fit the content column; the legend closes the 049 item; filtered pages
  are distinguishable.
- Negative: Markdown artifacts change wholesale (regeneration required);
  HTML tables are heavier than Markdown pipes; the pilot's Zensical
  verification (tabbed pages, MCP tests) must be re-run after adoption.
- Follow-ups: pilot adoption + their local fixes (050 items 7–11); contact
  sheets for the P2 anatomy redesign remain staged.

---

## DEC-D4-087 — Budget-aware label placement ladder: full → compact ID-only → warn

- **Date:** 2026-12-19
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-016 (open item from review 052); v2.9.0

### Context

The v2.7.0 scaled placement metrics and v2.6.1 shared-anchor safeguards were
interim. The pilot's reader-profile verification (052) reported 120/111
D4-L061 overlaps at node_width 340/240; reproducing on the pilot's 21-view
model at 14 px (L2-access) confirmed 16 placement errors even after v2.7.0
— the last-resort falls crossed nodes or co-located labels.

### Decision

- Extract `find_label_slot` (returns a slot clearing every node and placed
  label, preferring edge-segment clearance) and `place_edge_label` — a
  six-rung ladder per edge:
  1. full label, standard offsets (±8 label heights);
  2. compact ID-only label, standard offsets;
  3. full label, ±16;  4. compact, ±16;
  5. full, ±24;  6. compact, ±24.
  Every rung guarantees clearance of nodes and placed labels. Compact
  keeps every relationship ID visible and the `🔒` marker for
  cross-boundary edges; the full label stays in the Draw.io tooltip and the
  generated page's Relationships table (contract §7.3).
- If all rungs fail, fall back to the v2.6.1 cleared-placed/anchor-sharing
  last resort and emit a compile warning (the view is too dense for the
  theme's label budget).
- Interleaving compact at each offset range keeps labels local: wide full
  labels are not pushed far before a compact one gets its chance.

### Consequences

- Positive: 0 D4-L061 errors across the pilot's 21 views under both reader
  variants (340 and 240) at 14 px; only 3–4 of 344 labels degrade to
  compact; max offset drops 646 → 544 px vs the full-at-24-first order.
- Negative: dense views can show ID-only labels (action text only in the
  tooltip/page table); labels may sit a few label-heights from their edge.
- Follow-ups: contract §7.3; `tests/test_labels.py` ladder tests; pilot
  three-theme re-verification and contact-sheet review.

---

## DEC-D4-088 — Endpoint text bands are label obstacles and a D4-L061 class

- **Date:** 2026-12-19
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-016; data-platform verification 054

### Context

Pilot verification 054 confirmed v2.6.1 fixed the 051 regression but found
the relocated label in L2-access landed on the edge's **own target node**
(`e-rel-portal-ontology-01` covered `n-SYS_DATA_PLATFORM_CNT_ONTOLOGY` text).
D4-L061 deliberately skips an edge's own endpoints (a label may touch the
border next to its port), so the linter stayed green over a label/own-node
overlap — an invisible class. The pilot asked for the endpoint text band to
be an obstacle in the last-resort pass and for D4-L061 to test own-endpoint
text bands.

### Decision

- `D4-L061` (v2.9.1) additionally fails when an edge label overlaps its own
  endpoint's **text band** — the estimated node-label area (lines × line
  height, scaled by body size, centred in the box, inset 4 px). Whole-endpoint
  box overlap stays permitted (port-adjacent labels).
- The last-resort placement pass treats the edge's endpoint node boxes as
  preferred obstacles (`avoid`): a degraded slot clears placed labels plus
  the endpoints when any such slot exists, before falling back to
  placed-label-only clearance and finally the shared anchor warning.
- The v2.9.0 ladder already keeps every rung clear of all nodes including
  endpoints, so the reported L2-access label now sits clear of its target
  node.

### Consequences

- Positive: the trade-off from v2.6.1 (label/label overlap → label/own-node
  overlap) is no longer invisible; the fallback prefers keeping endpoints
  readable; degenerate cases warn at compile time.
- Negative: D4-L061 can now flag degraded placements that were previously
  accepted; the fallback direction may share an anchor slightly sooner when
  avoiding endpoints is impossible.
- Follow-ups: contract §7.3, `linter.md`; tests
  `test_labels.py::test_l061_flags_label_over_own_endpoint_text`,
  `test_l061_ignores_label_clear_of_endpoint_text`,
  `test_last_resort_avoids_endpoint_boxes_when_possible`; re-verified all 21
  pilot views: 0 errors in all three variants (reader 340, reader 240,
  current theme).

---

## DEC-D4-089 — Reader-profile consistency fixes and published-bounds measurement (v2.10.0)

- **Date:** 2026-12-19
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** PLAN-D4-016 Phase 2 follow-up; data-platform verification 055

### Context

Review 055 confirmed v2.9.1 (0 D4-L061 in five variants; page template
complete) and listed follow-ups: the outer width cap could stack columns past
the scaled viewport (L3-telemetry 2025 px vs 1866), wide-offset rungs placed
6–8 labels 300–500 px from their edge, D4-L058 ignored vertical overflow,
`canvas_size` ignored negative extents (+9–25 % under-report), and page
template gaps (empty-column rule only for Standards, aggregated
label/protocol repeated per row, table 730–788 px in a 688 px column).

### Decision

- **Layout:** the outer width cap is height-aware — when the width cap would
  stack outer columns past the scaled hard-viewport height (D4-L057 budget),
  columns are added back instead of exceeding the height budget.
- **Placement (v2.10):** offsets are expressed in label heights with fine
  granularity (4 px or h/8) and a retuned ladder: standard ±2 label heights
  (full then compact), wide ±4, escape ±8/±16/±24 only when no rung within
  the wide cap is clear. Labels are placed largest-first in a pre-pass. Each
  rung prefers slots inside the union of node boxes (in-bounds) so labels do
  not expand the published canvas when an inside slot exists.
- **D4-L058:** also warns when the estimated wrapped label lines are taller
  than the box (lines × line height at the theme body size).
- **canvas_size:** spans min..max coordinates (negative extents included) and
  includes edge-label boxes, so D4-L057/D4-L062 track published bounds.
- **Page template:** empty-column rule applies to every column (Technology
  included); relationship rows use each relationship's own label, protocol,
  sync and status (never aggregated edge values); the Relationships table
  omits Sync/Status when constant in the view; tables are wrapped in
  `div.d4-table-wrap` for column-width scrolling; `.d4-muted code` is
  nowrap in the CSS recipe.

### Consequences

- Positive: pilot snapshot lints 0 geometry + 0 density errors in current and
  both reader variants; compact degradation 11–21 of 344; labels stay close
  (over-2-height placements down from 262 to 27); page tables fit the column
  by scrolling inside it, with IDs unbroken.
- Negative: artifacts change (goldens regenerated); the more accurate
  canvas bounds surface previously hidden slightly-over-budget widths, which
  the in-bounds placement preference mostly removes.
- Follow-ups: P2 anatomy candidates and P4 font strategy remain staged.

---

## DEC-D4-090 — Anatomy candidate tokens and theme for the P2 review

- **Date:** 2026-12-19
- **Status:** accepted (candidate only; default unchanged)
- **Deciders:** Architecture
- **Traceability:** data-platform review 049 P2; v2.11.0

### Context

Review 049 §A/P2 found the 2010-era UML look: one blue hue for every class,
the machine ID the loudest text in each node, bare white edge-label boxes,
black 1 px connectors, and no way for a theme to express a reader-first
anatomy. The pilot asked for candidate themes to review on contact sheets
before anything becomes the default.

### Decision

- Add additive, optional theme tokens (schema-validated, default absent):
  - `typography.id_size`, `palette.id_text`, `layout.label_align`
    (`center`/`left`), `layout.node_padding`;
  - `edges.stroke`, `edges.width`, `edges.label_background`,
    `edges.label_border`.
- Draw.io applies them when any anatomy token is set: node labels become
  styled spans keeping the same four-part anatomy (small muted monospace ID,
  title at `title_size`/`title_weight`, muted stereotype/standards); left
  alignment adds `align=left;spacingLeft/Right=<pad>`; connectors get the
  theme stroke/width (cross-boundary still overrides); edge labels get the
  background and a hairline `labelBorderColor` (`labelBorderWidth=1`).
- `palette.id_text` is validated for ≥ 3:1 contrast against `canvas.background`;
  the candidate's class fills pass the existing text-vs-fill contrast check.
- Ship `themes/anatomy-candidate.yaml`: white cards on a `#F1F5F9` canvas, one
  accent hue per class, muted ID/title anatomy, chip edge labels, muted slate
  connectors. **Opt-in candidate only — the default theme is unchanged.**
- Mermaid/PlantUML/Structurizr emit unsupported-token warnings for anatomy
  and edge presentation tokens.

### Consequences

- Positive: the P2 review can be run against a concrete, versioned candidate
  without changing defaults or existing outputs (themes without anatomy
  tokens render byte-identically).
- Negative: token layer grows; a ΔE/contrast rule forbidding fills equal to
  the canvas is deferred until the default theme itself is decided (the
  modern default intentionally uses the canvas colour for components).
- Follow-ups: pilot contact-sheet review of the candidate; P4 font strategy;
  possible default switch in a later major/minor decision.

---

## DEC-D4-091 — Auto node height, body-scaled actor bands, and monochrome-safe candidate tints

- **Date:** 2026-12-19
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** data-platform verification 056 (items 1–4); v2.12.0

### Context

Verify 056 confirmed the v2.10.0 fixes hold and the pilot adopted v2.11.0
with the anatomy candidate at `node_width: 340`. Four follow-ups: class fills
were all white (identical in greyscale/print), the candidate did not declare
`layout.display_width` so `D4-L062` never ran, raising `node_height` to 120
cleared vertical warnings only by breaching the viewport in `L2-data`, and
long-ID models need `node_width` guidance.

### Decision

- **Auto node height (opt-in):** new layout tokens `auto_node_height`
  (boolean, default false) and `max_node_height` (cap). With it, each
  non-actor node height becomes
  `min(cap, max(node_height, ceil(wrapped lines × 16 × body/12) + 8))`
  using the same greedy wrap estimate as the `D4-L058` vertical check.
- **Body-scaled actor bands:** `actor_label_band` scales with the theme body
  size (`ceil(lines × 16 × body/12)`), fixing `D4-L058` vertical overflow
  for actor label cells at 14 px (e.g. 56 px vs 48 px) without changing
  12 px geometry.
- **Candidate theme:** per-class light tints with ≥1.05:1 contrast against
  the `#F1F5F9` canvas (and text ≥3:1 on fill) so classes survive
  greyscale/print; `layout.display_width: 688` (D4-L062 now runs on it);
  `layout.auto_node_height: true`, `layout.max_node_height: 136`.
- **Docs:** `docs/theming.md` documents `node_width: 340` for long-ID models
  with the candidate (at 240 their IDs wrap mid-token, 056).

### Consequences

- Positive: on the pilot snapshot anatomy-340 with auto height: 0 geometry
  and 0 density errors, 0 L058 warnings, max view height 1516 ≤ 1600;
  body-scaled actor bands remove a reader-scale vertical warning.
- Negative: auto height changes per-node heights only when opted in; with
  `max_node_height` too small the vertical warning can remain by design.
- Follow-ups: pilot re-verification of candidate v2.12.0; P4 font strategy.

---

## DEC-D4-092 — One shared label-wrap estimator, needed-width diagnostics, and small correctness fixes (v2.13.0)

- **Date:** 2026-12-20
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** data-platform verification 057 (items 1–6); v2.13.0

### Context

Independent verification 057 confirmed the v2.12.0 claims on a fresh fixture
and found six follow-ups: auto-height and D4-L058 wrapped different text
(the layout used `node_parts`, the linter the bracketed rendered label);
long-ID guidance was model-specific and D4-L058 did not say how wide the box
needed to be (and used body width for anatomy ID lines); `display_width: 0`
silently disabled D4-L062; D4-L062 still recommended a reader profile when
one was in use; `@arch-rel` in IaC files was not scanned although the
contract table lists `--iac`; and over-long tokens count as one line in the
vertical estimate.

### Decision

- `d4_model.label_text_lines(entity, theme)` renders the same plain text the
  Draw.io adapter emits (bracketed stereotype, emoji standards, per-part
  font sizes on anatomy themes) and `d4_model.estimate_label_height` is the
  single greedy wrap estimator used by both layout `auto_node_height` and
  `D4-L058`'s vertical check (per-line font size from inline `font-size`
  spans, else the theme body size).
- `D4-L058` width check uses each line's rendered font size and reports the
  needed width (`need ≥ N px vs W px`).
- Theme schema: `layout.display_width` minimum is `1`.
- `D4-L062` hint: body size ≥ 14 → "split the view"; smaller → the reader
  profile advice.
- Linter scans `@arch-rel` in IaC roots as well as src (matching the
  contract table); tests cover a Terraform `@arch-rel`.
- `docs/theming.md`: long-ID formula
  `node_width ≥ 6.5 × longest ID + 16 px` (scaled by body/12; `6.5 ×
  id_size/12` per char on anatomy themes) and the over-long-token note.

### Consequences

- Positive: auto height and D4-L058 agree exactly; width warnings are
  actionable; display_width 0 cannot silently skip the reader check; IaC
  relationship annotations count; docs explain the width/vertical
  interaction.
- Negative: per-line size parsing adds mild complexity in geometry; width
  estimates become slightly smaller on anatomy themes (more accurate).
- Follow-ups: pilot re-verification of v2.13.0; P4 font metrics (bundled
  font idea from 057) and the shape-level P2 items remain staged.


---

## DEC-D4-093 — Monospace and padding-aware width estimate (v2.14.0)

- **Date:** 2026-12-20
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** data-platform verification 058 (item 1); v2.14.0

### Context

Verification 058 confirmed all six 057 follow-ups and found that the
needed-width estimate for anatomy themes under-estimated monospace ID lines:
D4-L058 reported `need ≥ 412 px` for a 73-character ID, but a real Draw.io
export still overflowed a 412 px card by ~41 px. Two causes: the width check
used the sans-serif 6.5 px/12 px constant (0.542 em) on lines rendered
`font-family: monospace` at `id_size` (about 0.6 em), and it allowed a fixed
16 px inner width although the anatomy theme uses `node_padding: 12` per side
(24 px). 058 items 2–3 were informational: the 1.333 em vertical estimate is
deliberately conservative against the renderer's 1.2 line-height, and the
"106 px" figure in comms 049 was measured at `node_width: 412` (the same node
is 120 px at 340 because the narrower card wraps the stereotype onto one more
line).

### Decision

- `d4_model` expresses advances in em: sans-serif `6.5 / 12` em, monospace
  `0.6` em (DejaVu Sans Mono / Liberation Mono are ~0.602 em; calibration
  note documented), line height unchanged at 16 px per 12 px.
- `label_text_lines` returns `(text, size_px, monospace)` and mirrors the
  adapter: anatomy boundary/ID lines are monospace at `id_size`; title,
  stereotype and standards lines stay sans-serif (standards at `id_size`).
- `label_padding(theme)` returns the per-side inset the adapter applies
  (`layout.node_padding` with `label_align: left`, default 8; 8 otherwise).
  The width/vertical allowance is `2 × label_padding`.
- `D4-L058` parses `font-family: monospace` and `font-size` from each label
  span and reports `need ≥ ceil(longest line width + 2 × padding) px`. The
  linter passes `label_padding(theme)`. Layout `auto_node_height` uses the
  same padding and advances.
- `docs/theming.md` states the anatomy formula
  `node_width ≥ 0.6 × id_size × longest ID line + 2 × node_padding` (with
  the 0.602 em calibration note), the vertical-estimate constant note, and
  keeps the non-anatomy formula.

### Consequences

- Positive: needed width matches real monospace rendering (73 chars at
  `id_size: 10`, `node_padding: 12` → 462 px); long-ID configuration is
  reproducible; default and reader themes unchanged (no monospace spans,
  padding 16).
- Negative: anatomy width warnings become larger (more accurate);
  standards lines keep the sans-serif advance because the adapter renders
  them sans-serif.
- Follow-ups: pilot re-verification of v2.14.0; P4 bundled font metrics and
  the shape-level P2 items remain staged.


---

## DEC-D4-094 — Shape-level anatomy items: avatar actors, boundary header band, shared radius (v2.15.0)

- **Date:** 2026-12-20
- **Status:** accepted
- **Deciders:** Architecture
- **Traceability:** data-platform reviews 049 item 9 / 057 priority / 058/059; v2.15.0

### Context

Review 049 P2 item 9 asked to replace the actor stick figure with a filled
avatar glyph or person icon, adopt one radius scale and flatten the
datastore cylinder, and give boundaries a tinted band and a padded title chip
that wraps instead of truncating. Verification 057 gave the consumer
priority order: avatar actors, boundary title chip, radius scale; emoji
markers were declined. Verification 059 confirmed v2.14.0 with no defect and
supplied calibration measurements for the width estimate.

### Decision

- All items stay opt-in theme tokens on the candidate theme; default and
  classic renders are unchanged byte-for-byte.
- `shapes.person` gains `avatar`: a fixed 40×48 inline-SVG glyph (class
  fill/stroke badge + class text silhouette) rendered as a Draw.io image
  shape with the existing companion label cell; slot height is
  `max(node_height, 48 + lines × 16)` (default 100, 96 at node_height 64).
- `shapes.system_boundary` gains `header_band`: a native Draw.io swimlane
  (`startSize=36`, matching the layout's reserved title strip so geometry
  does not move) with the header band filled by optional
  `palette.<class>.band_fill` and the body by the class fill. The boundary
  label is an HTML chip (class fill/stroke/text, padding 2px 8px, radius
  from `shapes.corner_radius` or 4) with wrap alignment so long titles wrap.
  `band_fill` is validated for text contrast ≥ 3:1.
- `shapes.corner_radius` (px) applies one absolute radius
  (`rounded=1;absoluteArcSize=1;arcSize=<r>`) to `rounded_rectangle` shapes
  and the boundary/swimlane; `0` disables rounding; `rectangle` stays sharp.
  `rounded_rectangle` is added to the `datastore`/`cache`/`queue` enums so
  the candidate can flatten cylinders into rounded cards sharing the radius.
- Candidate theme sets `person: avatar`, `system_boundary: header_band`,
  `band_fill: "#E2E8F0"`, `datastore`/`cache: rounded_rectangle`, and
  `corner_radius: 10`.
- Docs record the 059 measured render inset (14 px left, inner box width − 26
  px vs the 24 px allowance; add ~4 px for a strict margin) and the new
  tokens; default style table unchanged.

### Consequences

- Positive: candidate covers the deferred shape-level P2 items in the
  consumer's priority order without touching the default; avatar/band/radius
  are deterministic, asset-free, and palette-driven; boundary/children
  geometry is unchanged; 059 calibration is reproducible.
- Negative: inline-SVG avatar data URIs lengthen actor cell styles; swimlane
  and `absoluteArcSize` rendering should be confirmed in the pilot's real
  Draw.io export.
- Follow-ups: pilot contact-sheet review of v2.15.0 candidate; P4 bundled
  font metrics and the candidate-to-default decision remain staged.
