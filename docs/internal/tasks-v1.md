# Tasks: PLAN-D4-001

**Status:** in-progress
**Last updated:** 2026-12-12
**Plan:** [`plan-v1.md`](plan-v1.md) · [Phase 6 sub-plan](plan-v1.0-hardening.md)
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
| 4 — Fixtures and CI | 5 | 5 |
| 5 — Catalog and rollout | 3 | 3 |
| 6 — v1.0.0 release hardening | 8 | 7 |
| **Total** | **38** | **37** |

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

- **Status:** done
- **Note:** local full gate green; CI run
  [48990773462](https://github.com/PaulKirwan/d4-docs/actions/runs/48990773462)
  passed on 2026-12-12.
- **Depends on:** T-4.4
- **Acceptance:**
  - [x] `python3 -m pytest tests/ -q` passes.
  - [x] Evidence entry records the CI run URL and command output.
  - [x] No stale/generated drift.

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

- **Status:** done
- **Depends on:** T-5.1, T-5.2
- **Acceptance:**
  - [x] One real repository completes sidecar → compile → lint → tickets
        ([data-platform pilot](pilot-data-platform.md)).
  - [x] Feedback and follow-ups recorded in DEC-D4-022 and
        [`plan-v1.1.md`](plan-v1.1.md).
  - [x] `v1.0.0` tag and changelog entry exist.
  - [x] v1.1 backlog opened as the [`plan-v1.1.md`](plan-v1.1.md) draft.

---

## Phase 6 — v1.0.0 release hardening

### T-6.1 — Review intake and decision triage

- **Status:** done
- **Traceability:** none
- **Depends on:** none
- **Acceptance:**
  - [x] The four review documents in `docs/internal/2026-12-12/` are indexed and
        marked non-normative.
  - [x] DEC-D4-022–025 record the disposition of every recommendation.
  - [x] Stale review claims are recorded as stale rather than repeated.
  - [x] `docs/README.md` links the review index and hardening plan.

### T-6.2 — Conformance matrix and audit

- **Status:** done
- **Traceability:** none
- **Depends on:** T-6.1
- **Acceptance:**
  - [x] `docs/internal/audit-v1.md` maps spec §§2–9, compiler §§2–14, linter
        §§2–11, schema, scripts, and CI to implementation and tests.
  - [x] Every row has a status (`covered`, `partial`, or `gap`) and evidence.
  - [x] Gaps are ranked P0/P1/P2 and mapped to T-6.3 or v1.1.
  - [x] Audit commands run against the working tree and results are recorded
        (`107 passed`; full `check.sh` passed with Structurizr CLI validation).

### T-6.3 — Close v1.0 conformance gaps

- **Status:** done
- **Traceability:** none
- **Depends on:** T-6.2
- **Acceptance:**
  - [x] Version strings agree across compiler, linter, spec, schema, and
        manifest, enforced by `tests/test_versions.py`.
  - [x] `tests/test_large_model.py` proves deterministic compile and lint
        behaviour on 100 containers / 1,000 components / 1,000 relationships.
  - [x] Adversarial cases cover duplicate keys, hostile labels, unicode, and
        malformed artifact headers.
  - [x] Repeatable `--src` / `--iac` roots are documented with the
        missing-annotation failure mode.
  - [x] Each gap has a failing-then-passing test or a documented deferral in
        `audit-v1.md`.
  - [x] `./scripts/check.sh` passes.

### T-6.4 — Repository layout restructure

- **Status:** done
- **Traceability:** none
- **Depends on:** T-6.1
- **Acceptance:**
  - [x] `integrations/agent-harnesses/` contains the moved harness folders and
        a README explaining their role.
  - [x] Root keeps `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `CONVENTIONS.md`,
        `.aider.conf.yml`, `.claude/`, `.cursor/`, `.github/`, `.opencode/`, and
        `skills/d4/`.
  - [x] `templates/d4-manifest.yaml` supports source → destination mapping.
  - [x] `tools/d4_init.py` installs, updates, and skips harness copies
        correctly (`--all-harnesses`, `--no-skill`).
  - [x] All moved wrapper links resolve; wrappers use project-root paths.
  - [x] Scaffold, `--update`, `--no-skill`, and link checks pass.

### T-6.5 — Data-platform pilot evidence

- **Status:** done
- **Traceability:** none
- **Depends on:** T-6.3, T-6.4
- **Acceptance:**
  - [x] `docs/internal/pilot-data-platform.md` records the commit, model
        metrics, commands, and summarized output.
  - [x] The friction log distinguishes tool defects from invocation or
        documentation gaps.
  - [x] Compile and lint results are reproducible.
  - [x] A go/no-go recommendation for `v1.0.0` is recorded.
  - [x] Findings feed DEC-D4-022 and the v1.1 plan.

### T-6.6 — Release preparation

- **Status:** done
- **Traceability:** none
- **Depends on:** T-6.5
- **Acceptance:**
  - [x] Root `CHANGELOG.md` contains an accurate `v1.0.0` release-candidate
        section.
  - [x] A release checklist is documented in `CONTRIBUTING.md`.
  - [x] CI runs on `v*` tags and manual dispatch.
  - [x] The Structurizr validation gap is closed; the CI skip was removed.
  - [x] Version-consistency test passes.
  - [x] A full `./scripts/check.sh` run passes, including Structurizr CLI
        validation.

### T-6.7 — Tag and publish `v1.0.0`

- **Status:** done
- **Traceability:** none
- **Depends on:** T-6.6
- **Acceptance:**
  - [x] Annotated tag `v1.0.0` exists.
  - [x] GitHub Release published with notes from `CHANGELOG.md`:
        <https://github.com/PaulKirwan/d4-docs/releases/tag/v1.0.0>.
  - [x] The tag-triggered CI run passed:
        <https://github.com/PaulKirwan/d4-docs/actions/runs/48990960251>.
  - [x] The tag and release URL are recorded in the progress log.

### T-6.8 — v1.1 scope and plan

- **Status:** in-progress
- **Traceability:** none
- **Depends on:** T-6.5
- **Acceptance:**
  - [x] `docs/internal/plan-v1.1.md` has scoped phases, tasks, and non-goals.
  - [ ] Decisions cover cross-sidecar modelling, `d4.config.yaml`,
        annotation/discovery, interop/contracts, and positioning.
  - [x] No v1.1 implementation is merged before `v1.0.0` is released.

---

## Done definition

- [ ] All tasks `done` with acceptance criteria checked.
- [ ] Schema, compiler, and linter agree on the model and hash contract.
- [ ] All sixteen goldens and every negative fixture pass/fail as intended.
- [ ] The positive reference example passes the full gate.
- [ ] Catalog metadata and migration notes are complete.
- [ ] No root document is presented as canonical.
