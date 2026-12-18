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
  tools/d4.py \
  tools/d4_governed.py \
  tools/d4_ewp.py \
  tools/d4_contracts.py \
  tools/d4_evidence.py \
  tools/d4_diff.py \
  tools/d4_registry_verify.py \
  tools/d4_scan.py \
  tools/d4_assure.py \
  tools/d4_contract_adapters.py \
  tools/d4_exceptions.py \
  tools/d4_agents.py \
  tools/d4_execute.py \
  tools/d4_runtime.py \
  tools/d4_drift.py \
  tools/d4_portfolio.py \
  tools/d4_policy.py \
  tools/d4_conformance.py \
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

echo "==> Governed intent examples"
python3 tools/d4.py contracts validate \
  --contracts examples/payment/d4.contracts.yaml \
  --arch examples/payment/system.arch.yaml --json >/dev/null
python3 tools/d4.py ewp validate \
  --ewp examples/payment/payment.ewp.yaml \
  --arch examples/payment/system.arch.yaml \
  --contracts examples/payment/d4.contracts.yaml --json >/dev/null
python3 tools/d4.py evidence validate \
  --evidence examples/payment/payment.evidence.yaml \
  --arch examples/payment/system.arch.yaml \
  --ewp examples/payment/payment.ewp.yaml \
  --contracts examples/payment/d4.contracts.yaml --json >/dev/null
python3 tools/d4.py diff \
  --before examples/payment/system.arch.yaml \
  --after examples/payment/system.arch.yaml >/dev/null
python3 tools/d4.py registry verify \
  --registry tests/fixtures/system-map/d4.registry.yaml --json >/dev/null
python3 tools/d4.py contracts validate \
  --contracts examples/payment/d4.contracts.yaml \
  --arch examples/payment/system.arch.yaml --check-content --json >/dev/null
python3 tools/d4.py evidence scan \
  --arch examples/payment/system.arch.yaml \
  --src examples/payment/src --tests examples/payment/tests \
  --iac examples/payment/iac --json >/dev/null
TMP_ASSURANCE="$(mktemp)"
trap 'rm -f "$TMP_ASSURANCE"' EXIT
python3 tools/d4.py assure \
  --arch examples/payment/system.arch.yaml \
  --src examples/payment/src --tests examples/payment/tests \
  --iac examples/payment/iac \
  --contracts examples/payment/d4.contracts.yaml \
  --ewp examples/payment/payment.ewp.yaml \
  --evidence examples/payment/payment.evidence.yaml \
  --agents examples/payment/d4.agents.yaml \
  --execution examples/payment/payment.execution.yaml \
  --snapshot examples/payment/runtime.yaml \
  --snapshot-now 2026-12-15T23:00:00Z --json --out "$TMP_ASSURANCE"
python3 tools/d4.py runtime validate \
  --runtime examples/payment/runtime.yaml \
  --arch examples/payment/system.arch.yaml \
  --contracts examples/payment/d4.contracts.yaml \
  --now 2026-12-15T23:00:00Z --json >/dev/null
python3 tools/d4.py runtime list \
  --runtime examples/payment/runtime.yaml --json >/dev/null
python3 tools/d4.py drift \
  --runtime examples/payment/runtime.yaml \
  --arch examples/payment/system.arch.yaml \
  --contracts examples/payment/d4.contracts.yaml \
  --now 2026-12-15T23:00:00Z --json >/dev/null
python3 tools/d4.py portfolio \
  --registry tests/fixtures/portfolio/d4.registry.yaml \
  --assurance tests/fixtures/portfolio/assurance.json \
  --runtime tests/fixtures/portfolio/runtime.yaml \
  --now 2026-12-15T23:00:00Z --json >/dev/null
python3 tools/d4.py policy validate \
  --policy examples/payment/d4.policy.yaml --json >/dev/null
python3 tools/d4.py policy list \
  --policy examples/payment/d4.policy.yaml --json >/dev/null
python3 tools/d4.py conformance \
  --policy examples/payment/d4.policy.yaml \
  --assurance "$TMP_ASSURANCE" --system SYS-PAY \
  --now 2026-12-15T23:00:00Z --json >/dev/null
python3 tools/d4.py portfolio \
  --registry tests/fixtures/portfolio/d4.registry.yaml \
  --assurance tests/fixtures/portfolio/assurance.json \
  --runtime tests/fixtures/portfolio/runtime.yaml \
  --policy tests/fixtures/portfolio/d4.policy.yaml \
  --now 2026-12-15T23:00:00Z --json >/dev/null
python3 tools/d4.py evidence index \
  --evidence examples/payment/payment.evidence.yaml --json >/dev/null
python3 tools/d4.py exceptions validate \
  --exceptions tests/fixtures/exceptions/payment.exceptions.yaml --json >/dev/null
python3 tools/d4.py agents validate \
  --agents examples/payment/d4.agents.yaml --json >/dev/null
python3 tools/d4.py execute validate \
  --execution examples/payment/payment.execution.yaml \
  --agents examples/payment/d4.agents.yaml \
  --ewp examples/payment/payment.ewp.yaml --json >/dev/null
python3 tools/d4.py execute check \
  --execution examples/payment/payment.execution.yaml \
  --agents examples/payment/d4.agents.yaml \
  --ewp examples/payment/payment.ewp.yaml --today 2026-12-15 --json >/dev/null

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
