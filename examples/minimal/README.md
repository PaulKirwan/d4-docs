# Minimal D4 Example

A single-container system with one external dependency and one person.

## Generate diagrams

```bash
python3 tools/d4_compile.py render --arch examples/minimal/system.arch.yaml --target mermaid --level 1 --out examples/minimal/diagrams/L1.mmd
python3 tools/d4_compile.py render --arch examples/minimal/system.arch.yaml --target mermaid --level 2 --out examples/minimal/diagrams/L2.mmd
python3 tools/d4_compile.py render --arch examples/minimal/system.arch.yaml --target mermaid --level 3 --focus SYS-DEMO.CNT-API --out examples/minimal/diagrams/L3-api.mmd
```

## Lint

```bash
python3 d4_linter.py \
  --arch examples/minimal/system.arch.yaml \
  --src examples/minimal/src \
  --tests examples/minimal/tests \
  --iac examples/minimal/iac
```

The expected result is a pass with no orphan or ghost diagnostics.
