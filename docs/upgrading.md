# Upgrading an Existing D4 Project

D4 separates project-owned files from vendored tooling. The source of truth for
that split is [`templates/d4-manifest.yaml`](../templates/d4-manifest.yaml).

## Four categories

| Category | Examples | Upgrade behavior |
| :--- | :--- | :--- |
| **Tooling** | `d4_linter.py`, `tools/d4_compile.py`, `schema/`, `scripts/`, `skills/d4` | Safe to refresh from D4 |
| **Harness wrappers** | `.agents/skills/d4`, `.agents/rules/d4.md`, `.cursor/rules/d4.mdc`; optional Windsurf, Cline, Roo, Continue, Junie, Amazon Q, and Kilo Code rules | Safe to refresh; optional rules require `--all-harnesses` |
| **Scaffold-once** | `system.arch.yaml`, `d4.config.yaml`, `themes/`, `AGENTS.md`, `README.md`, `docs/`, `.github/workflows/d4.yml`, `src/`, `tests/`, `iac/`, `templates/documents/` | Never overwritten by `--update` |
| **Repo-internal** | `examples/`, `docs/internal/`, the D4 repo’s own tests/workflows | Never copied into a project |

The harness mappings live in the manifest. Reference copies are kept under
`integrations/agent-harnesses/` in the D4 repository.

## Update command

From a D4 checkout, point at the existing project:

```bash
python3 tools/d4_init.py --update /path/to/project
# or
python3 tools/d4_init.py --update --target /path/to/project
```

`--update` refreshes the manifest’s `tooling` entries and the default harness
wrappers, and prints:

- the manifest version;
- every refreshed path as `UPDATED` or `KEPT`;
- the scaffold-once paths it deliberately left untouched.

It never overwrites `system.arch.yaml`, project docs, `AGENTS.md`, the project
CI workflow, or source/test/IaC roots.

Add `--all-harnesses` to install or refresh the optional long-tail rules
(Windsurf, Cline, Roo Code, Continue, Junie, Amazon Q, Kilo Code). Add
`--no-skill` to skip the skill directories.

## Root configuration

Existing projects can add a `d4.config.yaml` beside the sidecar to stop repeating
roots:

```yaml
config_version: "1.0"
docs_dir: docs          # or .d4-docs
theme: ./themes/acme.yaml
src: [src, apps]
tests: [tests]
iac: [iac, compose]
```

`docs_dir` controls generated documentation. Sidecar outputs can use the
`{docs}` token (`output: "{docs}/architecture/L2.md"`); existing explicit
`docs/...` paths keep working. To migrate, replace the leading `docs/` in each
render target with `{docs}/`, move the generated files, and set `docs_dir`.

The linter auto-discovers the file next to the sidecar, or accepts
`--config path/to/d4.config.yaml`. CLI roots override the config. See
[the linter contract](linter.md#31-v11-configuration) and
[diagram themes](theming.md).

## Multi-system annotations (v1.2)

When linting more than one system, `EXT-*` and `PER-*` IDs are scoped to their
system. The same external name can appear in both systems.

- Map each sidecar's roots in `d4.config.yaml` so short annotations resolve in
  the right system.
- If roots are shared, qualify ambiguous annotations:
  `@arch-id: SYS-PAY/EXT-STRIPE`, `@arch-rel: SYS-PAY/REL-API-LEDGER-01`.
- Test names resolve through the mapped `--tests` root.
- An ambiguous short annotation is `D4-L054`; add the system prefix.

Single-system projects need no changes.

## Recommended workflow

```bash
cd /path/to/project
git status --short          # start clean
python3 /path/to/d4-docs/tools/d4_init.py --update .
python3 scripts/compile-all.py --arch system.arch.yaml
python3 d4_linter.py --arch system.arch.yaml --config d4.config.yaml
git diff                    # review tooling + regenerated artifacts
```

Use `--no-skill` if the project does not want the agent skill refreshed.

## Manual fallback

If the project cannot run the updater, copy only the manifest’s `tooling` paths
from the D4 repository. Do **not** copy the D4 repository’s root `README.md`,
`.github/workflows/d4.yml`, `examples/`, `docs/internal/`, or `tests/` into a
project; those are repo-internal.

## Version checks

`d4_init.py --update` prints the manifest version. Record that version in the
project’s changelog or upgrade notes. The manifest is updated in the same commit
as tooling changes in D4.
