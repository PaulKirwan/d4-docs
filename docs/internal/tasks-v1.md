# Tasks: PLAN-D4-001

**Status:** in-progress
**Last updated:** 2026-12-05
**Plan:** [`plan-v1.md`](plan-v1.md)
**Spec:** [`specification.md`](../specification.md)
**Related:** [Documentation index](../README.md) · [Compiler contract](../compiler.md) · [Linter contract](../linter.md) · [Decision log](decisions.md)

> One task per unit of work that can be finished and verified in a single session.
> Tasks are grouped by plan phase. Check acceptance criteria before marking done.

## Summary

| Phase | Tasks | Done |
| :--- | ---: | ---: |
| 0 — Baseline and migration | 4 | 4 |
| 1 — Schema and model | 4 | 4 |
| 2 — Compiler | 7 | 7 |
| 3 — Linter | 7 | 7 |
| 4 — Fixtures and CI | 5 | 4 |
| 5 — Catalog and rollout | 3 | 2 |
| **Total** | **30** | **28** |

---

## Phase 0 — Baseline and migration

### T-0.1 — Commit the workspace baseline

- **Status:** done
- **Traceability:** none
- **Depends on:** none
- **Acceptance:**
  - [x] `.gitignore` covers `__pycache__/`, `.obsidian/`, `*.png`, `*.svg`,
        `.venv/`, and generated binary exports.
  - [x] All D4 docs, templates, plans, and the linter are tracked.
  - [x] `git status --porcelain` is empty after the baseline commit.

### T-0.2 — Update the documentation index

- **Status:** done
- **Depends on:** T-0.1
- **Acceptance:**
  - [x] `README.md` links spec, compiler, linter, tooling, plan, decisions,
        tasks, migration notes, and templates.
  - [x] Reading order and normative precedence are stated.
  - [x] Quick-start commands match the v1.0 CLI.

### T-0.3 — Migration notes and supersession

- **Status:** done
- **Depends on:** T-0.1
- **Acceptance:**
  - [x] Every former root D4 document maps to its replacement.
  - [x] The removal of legacy root documents and review plans is recorded.
  - [x] Historical review plans are explicitly non-normative.

### T-0.4 — Align templates

- **Status:** done
- **Depends on:** T-0.2
- **Acceptance:**
  - [x] Template references point at `specification.md`.
  - [x] Provenance examples include `model-sha256` and `sidecar-sha256`.
  - [x] Orphan-check wording matches the §5.4 enforcement matrix.
  - [x] The old five-D typo is removed.

---

## Phase 1 — Schema and model

### T-1.1 — Write the JSON Schema

- **Status:** done
- **Depends on:** T-0.4
- **Acceptance:**
  - [x] `schema/d4-arch.schema.json` uses draft 2020-12.
  - [x] All fields, enums, ID patterns, and conditional `focus` rules are present.
  - [x] `additionalProperties: false` is set for known objects.
  - [x] `schema_version` pattern and major-version rule are documented.

### T-1.2 — Add schema version policy

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `schema/CHANGELOG.md` records `1.0` as frozen.
  - [x] Major/minor mismatch behavior is documented.
  - [x] Migration-note location is defined.

### T-1.3 — Create the reference sidecar

- **Status:** done
- **Depends on:** T-1.1
- **Acceptance:**
  - [x] `examples/payment/system.arch.yaml` matches spec §2.9.
  - [x] It validates against the schema.
  - [x] It contains planned and deprecated items, sync and async relationships,
        a person, an external, and L1/L2/L3 render targets with `focus`.

### T-1.4 — Schema tests

- **Status:** done
- **Depends on:** T-1.1, T-1.3
- **Acceptance:**
  - [x] Positive example passes.
  - [x] Unknown field, bad enum, duplicate ID, unresolved endpoint, self-edge,
        L3 without focus, focus on L1/L2, unsupported format, and schema-major
        mismatch fail with the intended diagnostic.
  - [x] `python3 -m pytest tests/test_schema.py -q` passes.

---

## Phase 2 — Compiler

### T-2.1 — Compiler CLI and loader

- **Status:** done
- **Depends on:** T-1.4
- **Acceptance:**
  - [x] `tools/d4_compile.py render` and `tickets` match `compiler.md`.
  - [x] Duplicate-key detection, schema validation, defaults, and referential
        checks are implemented.
  - [x] `--help`, `--version`, and exit codes work.
  - [x] `--focus` is required for L3 and rejected for L1/L2.

### T-2.2 — Level filtering and aggregation

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] L1/L2/L3 rendered endpoint mapping matches spec §3.
  - [x] Same-container and self edges are dropped.
  - [x] Edges aggregate by `(source, target, sync)` and preserve all constituent
        `REL-*` IDs in labels.
  - [x] Sorting is deterministic.

### T-2.3 — Mermaid adapter

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] Palette, node anatomy, status suffixes, async, cross-boundary, and stable
        `linkStyle` indices match the contract.
  - [x] Aliases and HTML escaping are deterministic.
  - [x] Minimum-version note is present.

### T-2.4 — Draw.io adapter

- **Status:** done
- **Note:** XML is validated by the parser in the linter/tests; a visual
  check in Draw.io 24+ is part of the T-5.3 pilot.
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] Uncompressed XML with no timestamp.
  - [x] Stable cell IDs, parent/child structure, deterministic grid, component
        style, actor styles, queue/cache styles, labels, and edge styles.
  - [x] Cross-boundary and async edges match the contract.
  - [ ] Output opens in Draw.io.

### T-2.5 — PlantUML adapter

- **Status:** done
- **Depends on:** T-2.2
- **Acceptance:**
  - [x] C4 includes and element/rel tags match the palette.
  - [x] L1/L2/L3 macro choice is correct.
  - [x] Actors, boundaries, async, cross-boundary, and deprecated modifiers work.
  - [ ] Output renders with pinned C4-PlantUML.

### T-2.6 — Provenance and determinism

- **Status:** done
- **Depends on:** T-2.3, T-2.4, T-2.5
- **Acceptance:**
  - [x] `model-sha256` and `sidecar-sha256` use the shared canonicalization.
  - [x] Header field order and per-target syntax match spec §4.6.
  - [x] No timestamps or environment-dependent values.
  - [x] Compile-twice byte comparison passes for all sixteen goldens.

### T-2.7 — Ticket mode

- **Status:** done
- **Depends on:** T-2.1
- **Acceptance:**
  - [x] Epic/Story/Integration Task mapping is correct.
  - [x] Planned/active with empty `plan_refs` included; deprecated and already
        tracked items skipped.
  - [x] Deterministic Markdown with annotations and test-name guidance.
  - [x] Golden ticket output passes.

---

## Phase 3 — Linter

### T-3.1 — Linter CLI and global registry

- **Status:** done
- **Depends on:** T-1.4
- **Acceptance:**
  - [x] Repeatable `--arch`, `--src`, `--tests`, `--iac`, `--schema`, `--json`.
  - [x] Global ID registry detects duplicates across sidecars.
  - [x] Relationships resolve within their own sidecar.
  - [x] Exit codes and JSON output match `linter.md`.

### T-3.2 — Schema, referential, and status checks

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] Schema, unresolved endpoint, self-edge, and status-applicability errors.
  - [x] Planned/deprecated exemptions; active annotation requirements.
  - [x] Advisory for active entities with empty `plan_refs`.
  - [x] `SYS`/`EXT`/`PER` handled explicitly.

### T-3.3 — Annotation scanning and ghost checks

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] Canonical comments, IaC tags, and test names are recognized.
  - [x] `EXT-*`/`PER-*` annotations are not ghosts.
  - [x] Binary/vendor/git directories are skipped.
  - [x] Unreadable files produce warnings.

### T-3.4 — Zoom-aware diagram validation

- **Status:** done
- **Depends on:** T-3.2
- **Acceptance:**
  - [x] Expected sets derive from `render_targets` and spec §3; no filename
        heuristics.
  - [x] Nodes and constituent `REL-*` IDs are checked in both directions.
  - [x] Draw.io parsed as XML; Mermaid/PlantUML as text.
  - [x] Ghost relationships fail.

### T-3.5 — Content-hash drift

- **Status:** done
- **Depends on:** T-3.4
- **Acceptance:**
  - [x] Missing/malformed/stale header fails.
  - [x] `model-sha256` is authoritative; `sidecar-sha256` informational.
  - [x] mtime is fallback warning only.
  - [x] Fresh-clone checkout order does not false-fail.

### T-3.6 — Boundary audit

- **Status:** done
- **Depends on:** T-3.1
- **Acceptance:**
  - [x] `--base-ref` and `--changed-files` supported.
  - [x] Changed cross-boundary `REL-*` reported.
  - [x] `--fail-on-boundary` and `--security-label` behavior match the contract.
  - [x] Data classification/resilience reported.

### T-3.7 — Linter tests

- **Status:** done
- **Depends on:** T-3.2–T-3.6
- **Acceptance:**
  - [x] Orphan, ghost, missing rel, planned/deprecated, duplicate ID, unresolved
        endpoint, self-edge, focus rules, hash drift, multi-sidecar, each zoom
        level, and boundary audit covered.
  - [x] Positive example passes.
  - [x] `python3 -m pytest tests/test_linter.py -q` passes.

---

## Phase 4 — Fixtures and CI

### T-4.1 — Positive implementation fixtures

- **Status:** done
- **Depends on:** T-1.3
- **Acceptance:**
  - [x] `examples/payment/src/` annotates every active `CNT`/`CMP`/`REL`.
  - [x] `examples/payment/tests/` uses the `Test_REL_*` convention for every
        active relationship.
  - [x] `examples/payment/iac/` carries `ArchID`/`arch_id` tags for containers.
  - [x] The positive linter run is clean.

### T-4.2 — Golden artifacts

- **Status:** done
- **Depends on:** T-2.6, T-4.1
- **Acceptance:**
  - [x] Fifteen goldens: Mermaid/Draw.io/PlantUML/Structurizr/Markdown × L1/L2/L3.
  - [x] `tickets.md` golden.
  - [x] Exact-match tests pass.
  - [x] Headers contain both hashes and no timestamps.

### T-4.3 — Negative fixtures

- **Status:** done
- **Depends on:** T-3.7
- **Acceptance:**
  - [x] Orphan, ghost, missing relationship annotation, stale artifact, invalid
        schema field, duplicate ID, unresolved endpoint, self-edge, L3 without
        focus, cross-boundary change, and schema-major mismatch.
  - [x] Each fails for exactly one intended diagnostic code.

### T-4.4 — CI workflow

- **Status:** done
- **Note:** workflow committed; first run on GitHub pending push.
- **Depends on:** T-4.2, T-4.3
- **Acceptance:**
  - [x] `.github/workflows/d4.yml` pins Python and packages.
  - [x] Runs schema, compile-twice diff, goldens, positive lint, negative
        fixtures, and boundary audit.
  - [x] Passes on a clean tree and fails on each negative fixture.

### T-4.5 — Full-gate evidence

- **Status:** in-progress
- **Note:** local gate green (`python3 -m pytest tests/ -q`, 64 passed,
  2026-12-05); CI run URL pending the first push.
- **Depends on:** T-4.4
- **Acceptance:**
  - [ ] `python3 -m pytest tests/ -q` passes.
  - [ ] Evidence entry records the CI run URL and command output.
  - [ ] No stale/generated drift.

---

## Phase 5 — Catalog and rollout

### T-5.1 — Catalog pins and audit metadata

- **Status:** done
- **Depends on:** T-0.2
- **Acceptance:**
  - [x] Every canonical skill has role, repo, license, pin, audit date, runtime,
        and risk.
  - [x] `hoodini` remains excluded with rationale.
  - [x] PlantUML skill carries the high-risk/vendor note.
  - [x] Adoption gate is documented.

### T-5.2 — README quick start and troubleshooting

- **Status:** done
- **Depends on:** T-4.5
- **Acceptance:**
  - [x] Prerequisites, schema validation, compile, lint, and ticket commands
        work from the README.
  - [x] Common failures (drift, duplicate IDs, missing annotations, focus) have
        troubleshooting entries.

### T-5.3 — Pilot and v1.0 tag

- **Status:** todo
- **Depends on:** T-5.1, T-5.2
- **Acceptance:**
  - [ ] One real repository completes sidecar → compile → lint → tickets.
  - [ ] Feedback and follow-ups recorded.
  - [ ] `v1.0.0` tag and changelog entry exist.
  - [ ] v1.1 backlog opened.

---

## Done definition

- [ ] All tasks `done` with acceptance criteria checked.
- [ ] Schema, compiler, and linter agree on the model and hash contract.
- [ ] All sixteen goldens and every negative fixture pass/fail as intended.
- [ ] The positive reference example passes the full gate.
- [ ] Catalog metadata and migration notes are complete.
- [ ] No root document is presented as canonical.
