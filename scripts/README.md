# D4 Deterministic Scripts

These scripts are the canonical entry points for repeatable D4 tasks. They use
the repository root relative to their own location, sort work deterministically,
and never embed timestamps or host-specific values.

| Script | Purpose |
| :--- | :--- |
| [`check.sh`](check.sh) | Full gate: syntax, links, tests, artifact freshness, determinism, linter, Structurizr |
| [`check-doc-links.py`](check-doc-links.py) | Verify all local Markdown/MDC links; sorted output |
| [`check-docs-nav.py`](check-docs-nav.py) | Validate Zensical `docs_dir` and `nav` coverage against D4 render targets |
| [`compile-all.py`](compile-all.py) | Compile every declared render target; `--check` compares against committed artifacts |
| [`check-determinism.py`](check-determinism.py) | Compile every target twice and byte-compare |
| [`check-structurizr.sh`](check-structurizr.sh) | Validate `.dsl` artifacts with the official CLI in Docker |

## Usage

```bash
# Full gate
./scripts/check.sh

# Skip Structurizr CLI validation (Docker optional)
D4_SKIP_STRUCTURIZR=1 ./scripts/check.sh

# Compile every declared view for a sidecar
python3 scripts/compile-all.py --arch system.arch.yaml

# Check committed artifacts without writing
python3 scripts/compile-all.py --arch system.arch.yaml --check

# Link check
python3 scripts/check-doc-links.py

# Zensical docs_dir and nav coverage
python3 scripts/check-docs-nav.py \
  --arch system.arch.yaml \
  --config d4.config.yaml \
  --zensical zensical.toml

# Determinism check
python3 scripts/check-determinism.py --arch system.arch.yaml

# Structurizr validation (defaults to examples/**/*.dsl)
./scripts/check-structurizr.sh
```

`compile-all.py` and `check-determinism.py` are also copied into new projects by
`tools/d4_init.py`, alongside the compiler and linter.
