# Upgrading an Existing D4 Project

D4 separates project-owned files from vendored tooling. The source of truth for
that split is [`templates/d4-manifest.yaml`](../templates/d4-manifest.yaml).

## Three categories

| Category | Examples | Upgrade behavior |
| :--- | :--- | :--- |
| **Tooling** | `d4_linter.py`, `tools/d4_compile.py`, `schema/`, `scripts/`, `skills/d4`, harness skill wrappers | Safe to refresh from D4 |
| **Scaffold-once** | `system.arch.yaml`, `AGENTS.md`, `README.md`, `docs/`, `.github/workflows/d4.yml`, `src/`, `tests/`, `iac/`, `templates/documents/` | Never overwritten by `--update` |
| **Repo-internal** | `examples/`, `docs/internal/`, the D4 repo’s own tests/workflows | Never copied into a project |

## Update command

From a D4 checkout, point at the existing project:

```bash
python3 tools/d4_init.py --update /path/to/project
# or
python3 tools/d4_init.py --update --target /path/to/project
```

`--update` refreshes only the manifest’s `tooling` entries and prints:

- the manifest version;
- every tooling path as `UPDATED` or `KEPT`;
- the scaffold-once paths it deliberately left untouched.

It never overwrites `system.arch.yaml`, project docs, `AGENTS.md`, the project
CI workflow, or source/test/IaC roots.

## Recommended workflow

```bash
cd /path/to/project
git status --short          # start clean
python3 /path/to/d4-docs/tools/d4_init.py --update .
python3 scripts/compile-all.py --arch system.arch.yaml
python3 d4_linter.py --arch system.arch.yaml --src src --tests tests --iac iac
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
