#!/usr/bin/env bash
# Full deterministic D4 repository gate.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

echo "==> Python syntax"
python3 -m py_compile \
  d4_linter.py \
  tools/d4_compile.py \
  tools/d4_model.py \
  tools/d4_config.py \
  tools/d4_registry.py \
  tools/d4_theme.py \
  tools/d4_doctor.py \
  tools/d4_system_map.py \
  tools/d4_readability.py \
  tools/d4_views.py \
  tools/d4_layout.py \
  tools/d4_geometry.py \
  tools/d4_init.py \
  scripts/check-doc-links.py \
  scripts/check-docs-nav.py \
  scripts/compile-all.py \
  scripts/check-determinism.py

echo "==> Documentation links"
python3 scripts/check-doc-links.py

echo "==> Test suite"
python3 -m pytest tests/ -q

echo "==> Committed artifact freshness"
python3 scripts/compile-all.py --arch examples/payment/system.arch.yaml --check

echo "==> Compiler determinism"
python3 scripts/check-determinism.py --arch examples/payment/system.arch.yaml

echo "==> Positive linter example"
python3 d4_linter.py \
  --arch examples/payment/system.arch.yaml \
  --src examples/payment/src \
  --tests examples/payment/tests \
  --iac examples/payment/iac \
  --json >/dev/null

if [[ "${D4_SKIP_STRUCTURIZR:-0}" != "1" ]]; then
  echo "==> Structurizr CLI validation"
  scripts/check-structurizr.sh
fi

echo "All D4 checks passed."
