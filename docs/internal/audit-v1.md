# v1.0 Conformance Audit

**Date:** 2026-12-12
**Audit type:** Desk and execution audit against the normative contracts; not an
independent external audit
**Scope:** D4 v1.0 specification, JSON Schema, compiler, linter, scripts, and CI
**Plan:** [`plan-v1.0-hardening.md`](plan-v1.0-hardening.md) · T-6.2
**Result:** **Pass with documented partials** — no P0 blockers remain.
Version consistency, large-model evidence, tag-triggered CI, and Structurizr CLI
validation were closed on 2026-12-12. Draw.io/PlantUML visual validation and
full CI enforcement of the §8 checklist remain documented follow-ups.

Status definitions:

| Status | Meaning |
| :--- | :--- |
| `covered` | Implementation exists and an automated test or executed evidence proves the requirement |
| `partial` | Implementation exists, but evidence is indirect, incomplete, or tool-level validation is missing |
| `gap` | No implementation or no evidence; release impact is recorded in §5 |

## 1. Method and baseline

Executed on 2026-12-12 from a clean working tree except for the Phase 6
documentation changes:

```bash
python3 -m pytest tests/ -q
# 107 passed

./scripts/check.sh
# All D4 checks passed.
# Includes link check, tests, artifact freshness, determinism, positive lint,
# and Structurizr CLI validation (Docker, 2026-12-12).
```

The audit maps contract sections to implementation and tests. It does not claim
that every sentence has a dedicated test; `partial` marks rows where the
evidence is a golden, a fixture, or an indirect check rather than a direct
assertion.

Reference inputs:

- [D4 specification](../specification.md)
- [Compiler contract](../compiler.md)
- [Linter contract](../linter.md)
- [JSON Schema](../../schema/d4-arch.schema.json)
- [Compiler tests](../../tests/test_compiler.py)
- [Linter tests](../../tests/test_linter.py)
- [Schema tests](../../tests/test_schema.py)
- [Script tests](../../tests/test_scripts.py)
- [Initializer tests](../../tests/test_init.py)

## 2. Specification

| Requirement | Source | Implementation | Tests / evidence | Status |
| :--- | :--- | :--- | :--- | :--- |
| Sidecar authority and multi-sidecar cardinality | §2.1 | `tools/d4_model.py`, `d4_linter.py` | `test_schema.py::test_positive_example_validates`, `test_linter.py::test_duplicate_id_across_sidecars` | covered |
| Entity kinds and locations | §2.2 | `schema/d4-arch.schema.json`, `tools/d4_model.py` | `test_schema.py`, compiler goldens | covered |
| Node and relationship ID taxonomy | §2.3 | schema patterns, `tools/d4_model.py` | `test_schema.py::test_negative_fixtures_fail_schema`, `test_linter.py::test_unresolved_endpoint_and_self_edge` | covered |
| Global uniqueness and no reuse | §2.3.3 | `d4_linter.py` registry | `test_linter.py::test_duplicate_id_across_sidecars` | covered |
| Lifecycle status and defaults | §2.4 | schema, model, linter, adapters | `test_linter.py::test_planned_and_deprecated_are_exempt`, ticket tests | covered |
| Type system and visual class | §2.5 | schema, adapters | schema negative fixtures, goldens | covered |
| Relationships and self-edge rejection | §2.6 | schema, model | `test_schema.py::test_unresolved_endpoint_and_self_edge_are_model_errors`, `test_linter.py::test_unresolved_endpoint_and_self_edge` | covered |
| Render targets and focus rules | §2.7 | schema, model, compiler, linter | `test_compiler.py::test_focus_required_for_l3_and_rejected_for_l1_l2`, `test_schema.py` | covered |
| Field reference | §2.8 | schema | schema positive/negative fixtures | covered |
| Reference sidecar | §2.9 | `examples/payment/system.arch.yaml` | schema and golden tests | covered |
| Schema and validation rules | §2.10 | schema, model | `test_schema.py::test_schema_major_mismatch_fails_minor_warns` | covered |
| L1/L2/L3 zoom semantics | §3 | `tools/d4_model.py`, adapters | `test_compiler.py::test_expected_sets_match_spec_37`, `test_l1_has_no_cnt_or_cmp_ids_and_l2_has_no_cmp_ids`, `test_l3_focus_container_not_rendered_twice`; linter diagram tests | covered |
| Aggregated edge labels and status | §3.1 | model, adapters | `test_compiler.py::test_aggregated_edge_label_contains_all_constituents` | covered |
| Actor visibility | §3.5 | model, adapters | goldens | covered |
| Palette and node anatomy | §4.1–§4.2 | adapters | golden byte comparison | covered |
| Edge styling and cross-boundary rules | §4.3 | adapters | goldens, linter diagram tests | covered |
| Status styling | §4.4 | adapters | goldens | covered |
| Determinism | §4.5 | compiler | `test_compile_twice_is_byte_identical`, `scripts/check-determinism.py` | covered |
| Provenance header and hashes | §4.6 | compiler, `d4_model.py`, linter | `test_provenance_header_fields`, drift tests | covered |
| Compiler ownership | §5.1 | `tools/d4_compile.py` | compiler contract tests | covered |
| Ticket generation | §5.2 | `tools/d4_compile.py` | `test_ticket_mode_golden`, `test_ticket_mode_exclusions`, `test_ticket_ids_are_stable_and_unique` | covered |
| Annotation formats | §5.3 | `d4_linter.py` | orphan/ghost/IaC/test-name tests | covered |
| Enforcement matrix | §5.4 | linter | `test_planned_and_deprecated_are_exempt`, orphan tests | covered |
| Diagram validation in both directions | §5.5 | linter | diagram, markdown, index, duplicate tests | covered |
| Content-hash drift | §5.6 | linter | stale/malformed/missing/mtime tests | covered |
| Boundary audit | §5.7 | linter | `test_boundary_audit_changed_files`, `test_boundary_audit_base_ref`, `test_no_diff_input_lists_flows_but_passes` | covered |
| CI gate | §5.8 | `.github/workflows/d4.yml`, `scripts/check.sh` | workflow review; local gate | partial — Structurizr is skipped in CI; tags do not trigger |
| Security and supply chain | §6 | `docs/tooling.md` | manual catalog review | partial — no automated pin/license check |
| Versioning and migration | §7 | schema changelog, release docs | no version-consistency test | partial |
| Conformance checklist | §8 | this audit | audit matrix | partial — first executable mapping, not yet enforced in CI |
| Tool contracts | §9 | compiler/linter contracts and tools | contract tests | covered |

## 3. Compiler contract

| Requirement | Source | Implementation | Tests / evidence | Status |
| :--- | :--- | :--- | :--- | :--- |
| CLI modes, flags, exit codes, JSON | §2 | `tools/d4_compile.py` | `test_compiler.py` focus/exit-code cases; `--version`/`--help` only indirectly | partial |
| Input validation and defaults | §3 | `tools/d4_model.py`, compiler | duplicate-key, schema, unresolved, focus tests | covered |
| Filtering, aggregation, sorting | §4 | `tools/d4_model.py` | expected-set, aggregate-label, determinism tests | covered |
| Provenance header | §5 | compiler, `d4_model.py` | header and hash tests | covered |
| Adapter A — Mermaid | §6 | compiler | three golden levels, hostile labels | covered |
| Adapter B — Draw.io | §7 | compiler | three golden levels, XML parsed by linter | partial — no visual open in Draw.io |
| Adapter C — PlantUML C4 | §8 | compiler | three golden levels | partial — no pinned C4-PlantUML render |
| Adapter D — Structurizr DSL | §9 | compiler | three golden levels | partial — CI skips the Structurizr CLI |
| Adapter E — Markdown page | §10 | compiler | three golden levels, human-readable sections | covered |
| Adapter F — Architecture index | §11 | compiler | index golden, link and completeness tests | covered |
| Ticket mode | §12 | compiler | ticket golden, exclusions, synthesized description, stable IDs | covered |
| Diagnostics | §13 | compiler | E001/E002/E004/E005/E006/E008 tested; E003/E007 partial | partial |
| Testing requirements | §14 | tests | goldens, determinism, provenance, hostile labels, tickets, scripts | partial — no dedicated ID-parser unit tests |
| Agent workflow | §15 | `skills/d4/SKILL.md` | documentation review | partial — workflow is advisory |

## 4. Linter contract

| Requirement | Source | Implementation | Tests / evidence | Status |
| :--- | :--- | :--- | :--- | :--- |
| CLI, repeatable roots, schema resolution, JSON | §2 | `d4_linter.py` | positive and negative runs; `--json` parsed by tests | partial — glob/`--config` reserved and not exercised |
| Multi-sidecar registry and resolution | §3 | `d4_linter.py` | duplicate-ID and unresolved-endpoint tests | covered |
| Validation order | §4 | `d4_linter.py` | structural error tests | partial — order itself is not asserted |
| Schema and model checks | §5 | `d4_linter.py` | schema negative fixtures, duplicate, unresolved, status tests | covered |
| Diagram/boundary diagnostic codes | §5a | `d4_linter.py` | L030/L031/L040–L047 tests, boundary tests | covered |
| Status and annotation checks | §6 | `d4_linter.py` | orphan, ghost, EXT/PER, planned/deprecated, doc-file tests | covered |
| Diagram validation both directions | §7 | `d4_linter.py` | zoom, hostile labels, markdown, index, duplicate tests | covered |
| Expected sets | §7.1 | `d4_model.py`, linter | same tests | covered |
| Drift verification | §8 | `d4_linter.py` | stale, malformed, missing, fresh-clone mtime tests | covered |
| Boundary audit | §9 | `d4_linter.py` | base-ref, changed-files, label, no-diff tests | covered |
| Output and CI | §10 | `d4_linter.py`, workflow | JSON tests; local gate | partial — CI tag trigger missing |
| Test requirements | §11 | tests | all listed cases present | covered |
| Pre-v1.0 relationship | §12 | documentation | historical note | covered |

## 5. Schema, scripts, and CI

| Area | Implementation | Tests / evidence | Status |
| :--- | :--- | :--- | :--- |
| JSON Schema draft 2020-12 and constraints | `schema/d4-arch.schema.json` | `test_schema.py` positive and negative fixtures | covered |
| Schema version policy | `schema/CHANGELOG.md`, `d4_model.py` | major/minor mismatch test | covered |
| Link checker | `scripts/check-doc-links.py` | `test_scripts.py::test_doc_link_checker_passes` | covered |
| Compile-all freshness | `scripts/compile-all.py` | `test_compile_all_check_passes`, `test_compile_all_dry_run_lists_all_targets` | covered |
| Determinism script | `scripts/check-determinism.py` | `test_scripts.py`; compiler determinism tests | covered |
| Structurizr CLI validation | `scripts/check-structurizr.sh` | local Docker run only; CI sets `D4_SKIP_STRUCTURIZR=1` | gap |
| Initializer scaffold/update | `tools/d4_init.py`, manifest | three tests in `test_init.py` | partial — restructure will add path mapping |
| CI workflow | `.github/workflows/d4.yml` | runs `check.sh`, positive lint, boundary audit | partial — no tag trigger; Structurizr skipped |
| Version consistency | compiler, linter, spec, schema, manifest | no test | gap |

## 6. Gaps and release impact

| ID | Gap | Priority | Disposition |
| :--- | :--- | :--- | :--- |
| G-01 | No test asserts compiler, linter, spec, schema, and manifest versions agree | P0 | **Closed** — `tests/test_versions.py` added 2026-12-12 |
| G-02 | CI does not run on tags, so the release tag is not gated | P0 | **Closed** — `.github/workflows/d4.yml` triggers on `v*` tags (2026-12-12) |
| G-03 | Structurizr CLI validation is skipped in CI | P1 | **Closed** — the CI skip was removed; local Docker validation passed for all three goldens (2026-12-12) |
| G-04 | Draw.io and PlantUML outputs are text-golden tested but not visually opened/rendered | P1 | Draw.io cell references, parents, and duplicate IDs are now checked by D4-L050–L052; visual validation remains manual. Record it in the release notes or add tool-level checks in v1.1. |
| G-05 | No large-model performance or scale fixture | P1 | **Closed** — `tests/test_large_model.py` added 2026-12-12 (100 containers, 1,000 components, 1,000 relationships) |
| G-06 | §8 conformance checklist is prose, not CI-enforced | P1 | This matrix is linked from the spec; full CI enforcement remains v1.1 |
| G-07 | Repeatable `--src`/`--iac` roots are under-documented; an omitted root produces false missing-annotation errors | P1 | **Closed** — getting-started and troubleshooting now document the failure mode and the multi-root command |
| G-08 | Compiler CLI `--version`, `--help`, `--out -`, and success JSON are only indirectly tested | P2 | `--version` is now covered; `--out -` and success JSON remain open |
| G-09 | Linter validation order is not directly asserted | P2 | T-6.3 or v1.1 |
| G-10 | `D4-L031` says a flow “changed” when no diff input was supplied | P2 | Fix with the next boundary-audit wording change |
| G-11 | Tooling catalog pins/licenses are reviewed manually | P2 | Keep manual until the catalog gains automation |
| G-12 | `d4_init.py` tests are thin relative to the planned harness mapping | P1 | **Closed** — `tests/test_init.py` now covers default install, `--all-harnesses`, `--no-skill`, and `--update` |

## 7. Release conclusion

- **P0 blockers:** none.
- **Closed during this audit:** G-01, G-02, G-03, G-05, G-07, and G-12.
- **Open P1 items:** G-04 (manual Draw.io/PlantUML visual validation) and G-06
  (full CI enforcement of the §8 checklist). Record G-04 in the release notes;
  carry G-06 into v1.1.
- **P2 items:** G-08–G-11; carry into v1.1 if not closed.

The implementation is not vaporware: the schema, compiler, linter, goldens,
negative fixtures, and the data-platform pilot all exercise real behaviour. The
audit does not support a claim of exhaustive conformance, and the release notes
must not make one.
