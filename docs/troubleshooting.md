# Troubleshooting

## Start with the doctor

Before a full lint, run the preflight:

```bash
python3 tools/d4_doctor.py --arch system.arch.yaml --config d4.config.yaml
```

It reports config discovery, `docs_dir`, theme loading, roots, active entities,
missing annotations, and missing render artifacts. Exit `0` means no issues,
`1` means actionable issues, and `2` means a usage/config error. It never edits
the model or source.

The most common output is a root problem: active entities have no annotations
because the source lives in a directory that was not passed. Add it to
`d4.config.yaml` under `src`/`tests`/`iac`, or pass another `--src`/`--iac`.

## `D4-E008` / `D4-L008` unfilled placeholders

A fresh `d4_init.py` scaffold still has `{{...}}` template values. Replace them in
`system.arch.yaml` before compiling or validating. This is a single friendly
error; it suppresses the cascade of ID-regex failures.

## `D4-L046` structurally isolated node

A component has no relationship touching it, or a container has no incident
relationship and none of its components do either. Add the missing flow or
confirm the node is intentionally standalone. This is a warning, not a gate
failure.

## `D4-L047` duplicate node in an artifact

A non-Markdown artifact renders the same node ID twice — usually an adapter
bug. Recompile; if it persists, report the model and target.

## `D4-L044` / `D4-L045` Markdown link/index failures

- `D4-L044`: a generated Markdown page links to a missing local file; recompile
  the referenced target.
- `D4-L045`: the architecture index omits a declared render target; recompile
  the index.

## `D4-L009` duplicate Structurizr identifier

The Structurizr adapter emitted the same identifier twice (usually a dedupe bug).
Recompile; if it persists, report it with the sidecar and `.dsl` artifact.

## `D4-E007` cannot load schema

The tool cannot find `schema/d4-arch.schema.json`.

- Run commands from the project root.
- Confirm the scaffold copied `schema/d4-arch.schema.json`.
- Pass `--schema /path/to/d4-arch.schema.json` explicitly if needed.

The compiler resolves the schema relative to the repository root and then the
current working directory. The linter resolves it from its script location and
the current working directory.

## `D4-L021` stale artifact

The artifact’s `model-sha256` no longer matches the sidecar. Re-run the compiler
for that target/level/focus. Do not edit the header by hand.

## `D4-L011` / `D4-L012` missing annotation

An `active` container, component, or relationship has no annotation.

- Code: add `@arch-id` / `@arch-rel`.
- IaC: add `ArchID = "<ID>"` or `arch_id = "<ID>"` and run with `--iac`.
- Tests: rename to `Test_REL_<SRC>_<TGT>_<NN>_<Behaviour>` and run with
  `--tests`.

`planned` and `deprecated` entities are exempt.

**Many `D4-L011` errors at once?** Check the linter roots before editing
annotations. An omitted root makes every active entity implemented there look
unannotated. Put the roots in `d4.config.yaml`:

```yaml
config_version: "1.0"
src: [src, apps]
tests: [tests]
iac: [iac, compose]
```

```bash
python3 d4_linter.py \
  --arch system.arch.yaml \
  --config d4.config.yaml
```

`--src` and `--iac` remain repeatable and override the corresponding config
list. The data-platform pilot produced 62 false `D4-L011` errors when only
`src/` and `iac/` were passed; the same model passed with 0 errors once `apps/`
and `compose/` were included.

## `D4-L013` / `D4-L014` ghost annotation

An annotation points at an ID that is not in any sidecar. Fix the annotation or
add the entity to the sidecar. `EXT-*` and `PER-*` are valid known IDs.

## `D4-L001` duplicate ID

IDs must be unique across every sidecar linted in one run. Rename the colliding
relationship abbreviation or the node ID.

## `D4-E005` / `D4-L006` focus/level mismatch

- Level 3 requires `focus: <CNT-ID>`.
- Levels 1 and 2 must not declare `focus`.
- The focus must name a container in the same sidecar.

## `D4-L030` boundary audit failure

A cross-boundary `EXT-*` flow changed. Request security review and add the
configured PR label (default `security-reviewed`), or update the flow if the
change is intentional.

## Diagram appears stale but hash matches

mtime warnings are not authoritative. The content hash is. If the hash matches,
the artifact is current; the warning is only a fallback signal.
