# Pilot Evidence: data-platform

**Date:** 2026-12-12
**Pilot repository:** `/home/paul/repos/data-platform`
**Pilot commit:** `fa363a9` (2026-12-06)
**D4 tooling:** matches the 2026-12-12 `d4-docs` working tree for
`d4_linter.py`, `tools/d4_compile.py`, `tools/d4_model.py`,
`schema/d4-arch.schema.json`, and `scripts/`
**Mode:** read-only inspection and verification; the pilot repository was not
modified
**Result:** **GO** for `v1.0.0`, subject to the conformance audit
([`audit-v1.md`](audit-v1.md))

---

## 1. Model and usage

| Metric | Value |
| :--- | ---: |
| Containers | 21 |
| Components | 51 |
| Relationships | 135 |
| Externals | 4 |
| Persons | 3 |
| Render targets | 56 |
| Planned entities | 52 |
| Generated tickets | 52 |
| `plan_refs` entries | 155 |
| `@arch-id` annotations in `apps/` | 60 |
| `@arch-rel` annotations in `apps/` | 50 |
| `Test_REL_*` annotations | 96 |
| IaC tags | 9 |
| L3 views | 9 |

The model is a single system with many containers, not a multi-sidecar
repository. It exercises all five diagram targets, the architecture index, L1/L2
and nine L3 focus views, planned and active lifecycle states, externals,
persons, sync and async relationships, and generated tickets.

## 2. Compile evidence

Command:

```bash
cd /home/paul/repos/data-platform
python3 scripts/compile-all.py --arch system.arch.yaml --check
```

Result: **exit 0**, 56 render targets checked.

```
56 FRESH
56 OK
```

Every committed artifact matched a fresh compile; there was no stale or missing
artifact. This is the largest artifact set exercised by the project so far.

## 3. Lint evidence

### Correct invocation

```bash
cd /home/paul/repos/data-platform
python3 d4_linter.py \
  --arch system.arch.yaml \
  --src src --src apps \
  --tests tests \
  --iac iac --iac compose \
  --json
```

Result: **exit 0**, `{"errors": 0, "warnings": 6}`.

All six warnings are `D4-L031` advisories listing declared cross-boundary flows
for review:

- `REL-TLC-INGEST-01`
- `REL-BI-SPARK-01`
- `REL-BI-SEMANTIC-01`
- `REL-AGENT-SEMANTIC-01`
- `REL-BI-KYUUBI-01`
- `REL-AGENTS-MODELGW-01`

No schema, orphan, ghost, diagram, drift, or boundary failure occurred.

### Incomplete invocation

```bash
python3 d4_linter.py \
  --arch system.arch.yaml \
  --src src --tests tests --iac iac --json
```

Result: **exit 1**, `{"errors": 62, "warnings": 6}`.

All 62 errors are `D4-L011` missing-annotation findings for active
containers/components. The implementation and annotations live in `apps/` and
`compose/`; the invocation omitted those roots. This is not a linter defect.
It is a configuration and documentation gap: the defaults (`src/`, `iac/`) are
silently incomplete for a project with a different layout, and the resulting
diagnostics look like missing annotations rather than a missing root.

## 4. Friction log

| Finding | Severity | Disposition |
| :--- | :--- | :--- |
| Roots are implicit; omitting `apps/` or `compose/` produces 62 false `D4-L011` errors | High | v1.1 `d4.config.yaml` priority; document repeatable roots in T-6.3 |
| `--src` and `--iac` are repeatable but the quick start shows one root | Medium | T-6.3 documentation fix |
| `D4-L031` message says the flow “changed” even without a diff input | Low | Record as a wording defect; fix when the boundary-audit wording is next touched |
| 56 render targets compile and check in reasonable time | None | Positive scale evidence |
| Generated tickets and `plan_refs` are stable and widely used | None | Positive adoption evidence |
| Single system, single sidecar | None | Cross-sidecar/multi-repo is untested; v1.1 scope |

## 5. Go/no-go

**GO** for `v1.0.0`, provided the conformance audit closes its P0 gaps and the
repeatable-root guidance lands before the tag. The pilot found no blocking tool
defect. The 62-error case is invocation friction, not a validation failure.

## 6. Follow-ups

- T-6.3: document repeatable `--src` / `--iac` roots and the false
  missing-annotation failure mode.
- T-6.8: make per-sidecar/per-project roots the first v1.1 priority
  (`d4.config.yaml`); see [`plan-v1.1.md`](plan-v1.1.md).
- v1.1: evaluate cross-sidecar modelling; this pilot does not exercise it.
- Optional: improve `D4-L031` wording when no diff input is supplied.
