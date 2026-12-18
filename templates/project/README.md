# {{Project Name}}

This project uses **D4 — Decomposable Diagram-Driven Documentation**.

- Source of truth: `system.arch.yaml`
- Architecture docs: `docs/architecture/`
- Diagram theme: `themes/default.yaml` (copy and override for an in-house style)
- Agent instructions: `AGENTS.md` and `skills/d4/SKILL.md`
- Runtime snapshot example: `runtime.yaml` (replace IDs and populate from a collector)
- Governance policy example: `d4.policy.yaml` (tune risk tiers and assign your system)

## First steps

1. Replace the `{{placeholders}}` in `system.arch.yaml`.
2. Compile the diagrams: `python3 scripts/compile-all.py --arch system.arch.yaml`.
3. Add `@arch-id` / `@arch-rel` annotations to code and tests.
4. Run `python3 tools/d4_doctor.py --arch system.arch.yaml --config d4.config.yaml`
   before the full lint, then
   `python3 d4_linter.py --arch system.arch.yaml --config d4.config.yaml`.
   Add one entry per source and infrastructure root in `d4.config.yaml` (for
   example `src: [src, apps]` and `iac: [iac, compose]`).
