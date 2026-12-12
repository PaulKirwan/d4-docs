# Plan: D4 v1.0 — Definitive Documentation and Executable Toolchain

**Plan ID:** PLAN-D4-001
**Status:** Implemented — Phase 6 release hardening in progress
**Author:** Architecture
**Date:** 2026-12-05
**Spec:** SPEC-D4-001 ([`specification.md`](../specification.md))
**Traceability:** program-level; the reference example uses `SYS-PAY` and its `CNT`/`CMP`/`REL` IDs
**Decisions:** [`decisions.md`](decisions.md) (DEC-D4-001…014)
**Tasks:** [`tasks-v1.md`](tasks-v1.md)
**Related:** [Documentation index](../README.md) · [Compiler contract](../compiler.md) · [Linter contract](../linter.md) · [Tooling reference](../tooling.md) · [Migration notes](migration.md)

---

## 1. Objective

Make the D4 v1.0 specification, compiler contract, linter contract, and tooling
catalog the single canonical documentation set, and implement the schema,
compiler, linter, reference example, fixtures, and CI that make the contracts
executable.

## 2. Scope

### In scope

- The definitive document set in `docs/`.
- A JSON Schema shared by the compiler and linter.
- `tools/d4_compile.py` with deterministic Mermaid, Draw.io, and PlantUML
  adapters plus timestamp-free provenance headers and ticket mode.
- A v1.0 linter with schema validation, global ID registry, status/annotation
  enforcement, zoom-aware diagram checks, content-hash drift, and boundary audit.
- A reference payment example with annotated source, tests, IaC, goldens, and
  negative fixtures; a CI workflow.
- Catalog pins, licenses, audit dates, and migration notes.

### Out of scope

- Cross-sidecar relationships and system-namespaced `REL-*` IDs (v1.1).
- `d4.config.yaml` and per-sidecar source-root mapping (v1.1).
- A web UI, hosted service, or diagram editor.
- Replacing human architecture/security review.

## 3. Prerequisites and dependencies

| Dependency | Type | Status | Blocker? |
| :--- | :--- | :--- | :--- |
| DEC-D4-001…014 accepted | decision | open | **yes** |
| Baseline commit of the current workspace | git | open | **yes** |
| Python 3.11+ | runtime | available | no |
| PyYAML, jsonschema, pytest | Python packages | to pin | yes for CI |
| Reference example `examples/payment/` | fixture | to create | no |
| Approval of the v1.0 spec | review | open | **yes** |

The decision checkpoint is the gate. Do not start Phase 1 until DEC-D4-001…014
are accepted or amended.

## 4. Phases

### Phase 0 — Baseline, index, and migration (High)

**Problem:** The canonical docs are new, the root D4 files are untracked, and
the existing templates point at the old root spec. Without a baseline, a careless
move can lose the work.

**Changes:**

- `git add` and commit the current D4 documents, templates, plans, linter, and
  `.gitignore` before editing. Add `.gitignore` entries for `__pycache__/`,
  `.obsidian/`, `*.png`, `*.svg`, `.venv/`, and generated binary exports.
- Update `README.md` to index the definitive docs, templates, plan, decisions,
  tasks, and migration notes.
- Update `migration.md` to map every former root document to its replacement
  and record that the legacy root documents were removed.
- Update template references from the root spec to `specification.md`; align
  the provenance and orphan-check wording with the spec.
- Fix the old five-D typo in the template README.

**Verification:**

```bash
git status --porcelain          # empty after the baseline commit
grep -rn "decomposable_diagram_driven" \
  --include='*.md' docs \
  | grep -v migration.md  # 0 hits
grep -rn "specification.md" docs
```

### Phase 1 — Schema and reference model (High)

**Problem:** The model contract exists in prose; it must become a machine-readable
schema and a valid reference sidecar before the compiler and linter can share it.

**Changes:**

- `schema/d4-arch.schema.json` — draft 2020-12, all fields, enums, ID patterns,
  conditional `focus`, `additionalProperties: false`.
- `schema/CHANGELOG.md` — schema version policy and migration notes.
- `examples/payment/system.arch.yaml` — the §2.9 reference sidecar.
- `tests/test_schema.py` — positive example; unknown field, bad enum, duplicate
  ID, L3 without focus, focus on L1/L2, schema-major mismatch, unsupported format.
- Update the spec if schema review finds a contract gap.

**Verification:**

```bash
python3 -m json.tool schema/d4-arch.schema.json >/dev/null
python3 -m pytest tests/test_schema.py -q
```

### Phase 2 — Deterministic compiler (High)

**Problem:** The current “compiler” is prose. v1.0 needs a byte-deterministic CLI
that owns filtering, adapter syntax, escaping, provenance, and tickets.

**Changes:**

- `tools/d4_compile.py` — `render` and `tickets` subcommands from
  `compiler.md`.
- Model loader with duplicate-key detection; schema validation; defaults;
  referential checks; focus/level validation.
- Level filters, endpoint promotion, edge aggregation, constituent-ID labels,
  deterministic sorting.
- Mermaid, Draw.io, PlantUML, Structurizr, and Markdown adapters with the exact
  palette, anatomy, async, cross-boundary, deprecated, and provenance rules.
- SHA-256 canonicalization for `model-sha256` and `sidecar-sha256`.
- Ticket mode: planned/active with empty `plan_refs`; skip deprecated and
  already-tracked items.
- `tests/test_compiler.py` plus golden fixtures for all five targets × all three
  levels (fifteen diagram artifacts plus the architecture index), hostile labels, and compile-twice determinism.

**Verification:**

```bash
python3 tools/d4_compile.py --version
python3 tools/d4_compile.py render --arch examples/payment/system.arch.yaml \
  --target mermaid --level 2 --out /tmp/l2-a.mmd
python3 tools/d4_compile.py render --arch examples/payment/system.arch.yaml \
  --target mermaid --level 2 --out /tmp/l2-b.mmd
diff /tmp/l2-a.mmd /tmp/l2-b.mmd
python3 -m pytest tests/test_compiler.py -q
```

### Phase 3 — Linter v1.0 (High)

**Problem:** The current linter has the defects catalogued in `linter.md`:
hardcoded paths, no externals/persons, filename heuristics, node-only diagram
checks, mtime drift, and no boundary gate.

**Changes:**

- CLI from `linter.md`: repeatable `--arch`, `--src`, `--tests`, `--iac`,
  `--schema`, `--base-ref`, `--changed-files`, `--fail-on-boundary`,
  `--security-label`, `--json`.
- Global ID registry across sidecars; duplicate-ID failure.
- Schema validation; referential integrity; self-edge rejection; status
  applicability.
- Annotation scanner for `@arch-id`, `@arch-rel`, IaC tags, and test names.
- Status matrix: planned/deprecated exemptions; active requirements; EXT/PER known
  IDs; advisory for active entities with empty `plan_refs`.
- Zoom-aware diagram validation driven by `render_targets`; node and relationship
  checks in both directions; no filename heuristics; Draw.io XML parsing.
- Content-hash drift; mtime fallback warning only.
- Diff-aware boundary audit with security-label support.
- `tests/test_linter.py` covering every diagnostic and the positive example.

**Verification:**

```bash
python3 d4_linter.py \
  --arch examples/payment/system.arch.yaml \
  --src examples/payment/src --tests examples/payment/tests \
  --iac examples/payment/iac
python3 -m pytest tests/test_linter.py -q
```

### Phase 4 — Fixtures and CI (High)

**Problem:** The reference example currently has no annotated source, test, or IaC
files, so the advertised gate cannot pass. Goldens and negative fixtures are also
missing.

**Changes:**

- `examples/payment/src/` — annotated implementation files for every active
  `CNT`/`CMP`/`REL` in the example.
- `examples/payment/tests/` — test-name annotations for active relationships.
- `examples/payment/iac/` — `ArchID`/`arch_id` tags for container deployment.
- `examples/payment/expected/` — nine golden artifacts (3 targets × 3 levels) and
  `tickets.md`.
- `tests/fixtures/negative/` — orphan, ghost, missing relationship annotation,
  stale artifact, invalid schema field, duplicate ID, unresolved endpoint,
  self-edge, L3 without focus, cross-boundary change, schema-major mismatch.
- `.github/workflows/d4.yml` — schema, compile-twice diff, goldens, positive
  lint, negative fixtures, boundary audit; pin Python and packages.

**Verification:**

```bash
python3 -m pytest tests/ -q
git diff --exit-code -- examples/payment/expected
```

The last command only proves committed goldens are not dirty; the real stale check
is the compile-to-temp diff inside `tests/test_compiler.py`.

### Phase 5 — Catalog, rollout, and v1.0 (Medium)

**Problem:** The catalog must carry its own supply-chain metadata, and the
methodology needs a pilot before v1.0 is tagged.

**Changes:**

- Vendor/pin the approved skills in `tooling.md`; record license,
  SHA, audit date, runtime, and risk.
- Add README quick start, prerequisites, and troubleshooting.
- Run one pilot repository through sidecar → compile → lint → tickets → review;
  record feedback in the evidence log.
- Tag spec/schema/compiler `v1.0.0`; open the v1.1 backlog (multi-system RELs,
  `d4.config.yaml`, doc split).

**Verification:**

- Catalog adoption gate checked for every entry.
- Pilot report accepted by the owning team.
- `v1.0.0` tag and changelog entry exist.

### Phase 6 — v1.0.0 release hardening (High)

**Problem:** The v1.0 contracts are implemented, but release readiness is not
yet proven. The repository has no tag, the review inputs have not been triaged,
the harness-folder layout is cluttered, and the real-world pilot evidence lives
outside this repository. Tagging without a conformance audit and recorded pilot
would overstate maturity.

**Changes:** See the detailed sub-plan,
[`plan-v1.0-hardening.md`](plan-v1.0-hardening.md). It covers review intake and
decisions, a requirement→code→test conformance matrix, gap closure, the
`integrations/agent-harnesses/` restructure, data-platform pilot evidence,
release preparation, the `v1.0.0` tag, and v1.1 framing.

**Verification:**

- [`audit-v1.md`](audit-v1.md) has no open P0 gaps.
- [`pilot-data-platform.md`](pilot-data-platform.md) records reproducible
  compile/lint evidence.
- `./scripts/check.sh` passes on a clean checkout after the restructure.
- `v1.0.0` tag and GitHub Release exist.

## 5. Work breakdown

Executed via `tasks-v1.md`. Each task maps to one phase and has an objective
acceptance criterion.

## 6. Rollout and verification

Run after all phases:

```bash
# Schema and example
python3 -m json.tool schema/d4-arch.schema.json >/dev/null
python3 - <<'PY'
import json, yaml, jsonschema
schema = json.load(open("schema/d4-arch.schema.json"))
model = yaml.safe_load(open("examples/payment/system.arch.yaml"))
jsonschema.validate(model, schema)
print("schema OK")
PY

# Determinism: all sixteen goldens
python3 -m pytest tests/test_compiler.py -q

# Linter: positive example and all negative fixtures
python3 -m pytest tests/test_linter.py -q

# Full gate
python3 -m pytest tests/ -q

# No stale goldens
git diff --exit-code -- examples/payment/expected
```

Manual checks:

- Every `status` mention resolves to spec §2.4.
- Every skill in the canonical table carries license, pin, and audit date.
- Every supported target has an adapter and three-level golden coverage.
- Every linter check has a positive and a negative test.
- Structurizr is consistently marked Supported and has a golden fixture.
- No root document is still presented as canonical.

## 7. Risks

| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Compiler and linter disagree on `model-sha256` canonicalization | M | H | One shared helper module and a contract test with fixed vectors |
| Cross-sidecar `REL-*` collisions block multi-sidecar adoption | M | M | Global duplicate check with actionable rename guidance; v1.1 system prefix |
| Deterministic Draw.io layout is hard to keep stable | M | M | Fixed grid constants; golden tests; no manual-layout support in v1.0 |
| Reference example cannot pass because annotations are missing | H | H | Phase 4 creates positive source/test/IaC fixtures before the gate is enabled |
| Scope creep into v1.1 features | M | H | Decisions and out-of-scope list; separate PRs per milestone |
| Docs drift after the rewrite | M | M | Link check, schema check, last-reviewed metadata, CI |
| External skill supply-chain risk | M | H | Immutable pins, vendoring, license/audit gate; exclude unlicensed skills |

## 8. Progress log

Maintained in [`progress-v1.md`](progress-v1.md); updated at the end
of every session with completed tasks, blockers, decisions, and evidence.
Phases 0–4 are complete as of 2026-12-05 — see the progress log.
