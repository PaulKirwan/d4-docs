# D4 Diagramming Skills and Tooling Reference

**Status:** Definitive — v2.13.0
**Date:** 2026-12-05
**Owner:** Architecture
**Last audited:** 2026-12-05
**Normative spec:** [specification.md](specification.md)
**Related:** [Documentation index](README.md) · [Compiler contract](compiler.md) · [Linter contract](linter.md) · [Implementation plan](internal/plan-v1.md) · [Decision log](internal/decisions.md)

This catalog covers skills and tools that support D4 v1.1. The
[compiler](compiler.md) and [linter](linter.md) are implemented in this
repository; external skills are optional accelerators, not substitutes for the
D4 contracts.

## 1. Canonical role → skill mapping

| Role | Canonical skill | Repository | Why canonical |
| :--- | :--- | :--- | :--- |
| D4 core compiler | `d4-architect-compiler` (internal) | this repository | Owns the deterministic model → diagram/ticket contract |
| Mermaid authoring and Markdown syntax | `mermaid-diagrams` (`softaworks/agent-toolkit`) | `https://github.com/softaworks/agent-toolkit` | Pure-text Mermaid, no runtime, best PR-diff fit |
| Mermaid local rendering | `pretty-mermaid` (`imxv/Pretty-mermaid-skills`) | `https://github.com/imxv/Pretty-mermaid-skills` | Browser-free SVG/PNG/ASCII rendering for CI |
| Draw.io generation and visual inspection | `Agents365-ai/drawio-skill` | `https://github.com/Agents365-ai/drawio-skill` | Native `.drawio`, layout inspection, MIT |
| PlantUML/C4 generation and rendering | `jovd83/plantuml-skill` | `https://github.com/jovd83/plantuml-skill` | C4-PlantUML and local rendering; high risk, vendor it |
| Brownfield bootstrap | `c4-codebase-architecture-skill` (`lmammino`) | `https://github.com/lmammino/c4-codebase-architecture-skill` | Evidence-based C4 bootstrap from an existing repo |

### 1.1 Duplicate-name resolution

`softaworks/agent-toolkit` and `hoodini/ai-agents-skills` both publish a skill
named `mermaid-diagrams`. They are not interchangeable:

- **Canonical:** `softaworks/agent-toolkit` — MIT, pure-text Mermaid, no installer.
- **Not approved:** `hoodini/ai-agents-skills` — no declared license, broad
  creative-skill bundle, `curl | bash` installer pattern, duplicate skill name.
  Do not install it in a D4 repository.

The two canonical Mermaid skills are complementary, not duplicates:
`softaworks` authors text; `imxv` renders it. Use `softaworks` for diagram source
and `imxv` only when a rendered asset is required.

## 2. Audited catalog

All metadata below was verified against the GitHub API on **2026-12-05**. Pins are
the latest commit on the default branch at that time; a pin is a starting point
for review, not an automatic approval.

### 2.1 `Agents365-ai/drawio-skill`

| Field | Value |
| :--- | :--- |
| Role | Draw.io `.drawio` generation, visual inspection |
| Repository | `https://github.com/Agents365-ai/drawio-skill` |
| License | MIT |
| Default branch | `main` |
| Audited pin | `6901378` (v3.5.0, security review 2026-12-12) |
| Pushed at audit | 2026-12-05 |
| Runtime | Python 3, Draw.io Desktop CLI, `xvfb` on headless Linux |
| Risk | Medium: invokes a desktop binary and renders untrusted labels |

Use it for stakeholder-facing `.drawio` files and source imports. The D4
compiler remains the source of truth; do not let the skill hand-edit a generated
artifact outside the compiler’s layout contract. Its `validate.py --score` is a
useful optional second opinion for overlaps, crossings, and routing; D4-L050–L052
remain the required structural gate.

### 2.2 `imxv/Pretty-mermaid-skills` (`pretty-mermaid`)

| Field | Value |
| :--- | :--- |
| Role | Mermaid rendering to SVG/PNG/ASCII |
| Repository | `https://github.com/imxv/Pretty-mermaid-skills` |
| License | MIT |
| Default branch | `main` |
| Audited pin | `e234ab73c2992f03c36db04fd55ebb90abca9c45` |
| Pushed at audit | 2026-08-22 |
| Runtime | Local JS/SVG renderer; no Chromium required |
| Risk | Low–medium: renders untrusted diagram text |

Use it only for local previews or binary assets in a documentation site. D4
commits text `.mmd` sources, not binary exports.

### 2.3 `softaworks/agent-toolkit` (`mermaid-diagrams`)

| Field | Value |
| :--- | :--- |
| Role | Mermaid syntax authoring, Markdown/PR diagrams |
| Repository | `https://github.com/softaworks/agent-toolkit` |
| License | MIT |
| Default branch | `main` |
| Audited pin | `3027f20f3181758385a1bb8c022d4041dfb4de84` |
| Pushed at audit | 2026-03-05 |
| Runtime | None; pure text/Markdown |
| Risk | Low: no execution path for rendering |

This is the default Mermaid authoring skill. The D4 compiler still owns the
palette, anatomy, edge aggregation, and provenance header.

### 2.4 `jovd83/plantuml-skill`

| Field | Value |
| :--- | :--- |
| Role | PlantUML/C4 generation and rendering |
| Repository | `https://github.com/jovd83/plantuml-skill` |
| License | MIT |
| Default branch | `master` |
| Audited pin | `a143378b189f5b3042a9dab7319e0f332bde309a` |
| Pushed at audit | 2026-09-28 |
| Runtime | Python 3, Java JRE, Graphviz |
| Risk | **High:** zero stars at audit; low community validation |

Use it only after vendoring the reviewed skill folder and pinning the commit.
Prefer the D4 compiler’s own PlantUML adapter for generation; use this skill
for local rendering/validation. Do not run its installer blindly.

### 2.5 `lmammino/c4-codebase-architecture-skill`

| Field | Value |
| :--- | :--- |
| Role | Brownfield C4 bootstrap and codebase evidence gathering |
| Repository | `https://github.com/lmammino/c4-codebase-architecture-skill` |
| License | MIT |
| Default branch | `main` |
| Audited pin | `41b9e00f33d71a0a60ac5fb79ea83bc69e6dbe61` |
| Pushed at audit | 2026-04-09 |
| Runtime | None for DSL generation; optional PlantUML/Structurizr CLI |
| Risk | Low–medium: reads the repository and may infer topology |

Use it to draft an initial sidecar. Every inferred node and relationship must be
reviewed by a human and converted to the D4 schema before it is committed.
Structurizr output is supported by the built-in adapter.

### 2.6 Internal `d4-architect-compiler`

| Field | Value |
| :--- | :--- |
| Role | Deterministic `.arch.yaml` → Mermaid/Draw.io/PlantUML/Structurizr/Markdown/tickets |
| Repository | this repository |
| License | repository license |
| Pin | repository release tag `v2.13.0` |
| Runtime | Python 3.11+, PyYAML, jsonschema |
| Risk | Internal; reviewed with the spec and tests |

This is the only component allowed to generate committed diagrams.

## 3. Not approved

| Skill | Reason |
| :--- | :--- |
| `hoodini/ai-agents-skills` (`mermaid-diagrams`) | No declared license; duplicate name; broad installer pattern; not needed |
| `Agents365-ai/plantuml-skill` | Candidate only; not audited for this catalog |
| Any unpinned `main`/`master` install | Violates the immutable-pin rule |

## 4. Supply-chain rules

External skills execute with the agent’s filesystem and shell privileges. Before
adopting one:

1. **Pin to an immutable commit SHA.** Never install a moving branch.
2. **Vendor the reviewed folder** under `.agents/skills/` or equivalent.
3. **Record the license** and the audit date in this table.
4. **Inspect helper scripts** for network calls, unpinned downloads, broad writes,
   and `curl | bash` installers.
5. **Run in a sandbox** for untrusted diagrams or repositories.
6. **Re-audit on update**; update the pin and the audit date together.
7. **Do not pass secrets or proprietary topology** to an external LLM provider
   without a data-retention review.

Adoption gate:

- [ ] License compatible with the repository.
- [ ] Pin recorded and reproducible.
- [ ] Helper scripts reviewed.
- [ ] Runtime dependencies documented and pinned.
- [ ] Tested against the D4 reference example.
- [ ] Rollback path documented.

## 5. Using the D4 CLI

The individual tools remain first-class. `tools/d4.py` is a thin umbrella that
delegates to them:

```bash
python3 tools/d4.py render --arch system.arch.yaml --target mermaid --level 2 --out docs/architecture/L2.mmd
python3 tools/d4.py tickets --arch system.arch.yaml --out docs/planning/tickets.md
python3 tools/d4.py lint --arch system.arch.yaml --config d4.config.yaml
python3 tools/d4.py diff --before /tmp/base/system.arch.yaml --after system.arch.yaml
python3 tools/d4.py registry verify --registry d4.registry.yaml
python3 tools/d4.py ewp validate --ewp docs/planning/payment.ewp.yaml --arch system.arch.yaml --contracts d4.contracts.yaml
python3 tools/d4.py contracts validate --contracts d4.contracts.yaml --arch system.arch.yaml
python3 tools/d4.py evidence validate --evidence docs/planning/payment.evidence.yaml --arch system.arch.yaml --ewp docs/planning/payment.ewp.yaml --contracts d4.contracts.yaml
```

### 5.1 SVG export for published artifacts

A Draw.io SVG may contain HTML labels inside `<foreignObject>`. Browsers render
those, but Inkscape, librsvg, Office, and cairosvg do not. For a published
artifact, keep the plain-text fallback:

```bash
drawio --no-sandbox --export --format svg --theme light \
  --border 10 --size diagram --embed-svg-fonts false \
  --output docs/architecture/L2.svg docs/architecture/L2.drawio
```

- Do **not** pass `--optimize-svg` for published SVGs; it keeps HTML labels and
  removes the `<text>`/`<tspan>` fallback for non-browser renderers.
- Browser previews may use optimized SVG; publishing paths must not.
- Verify with a non-browser renderer (cairosvg, librsvg, or Inkscape) or check
  that the SVG contains a `<switch>` text fallback.
- The data-platform export path uses `scripts/finalize-architecture-svg.py` to
  remove Draw.io's "Text is not SVG" notice and fail if the fallback is absent.

The direct forms remain available:

```bash
# Validate the reference model
python3 -m json.tool schema/d4-arch.schema.json >/dev/null
python3 - <<'PY'
import json, yaml, jsonschema
schema = json.load(open("schema/d4-arch.schema.json"))
model = yaml.safe_load(open("examples/payment/system.arch.yaml"))
jsonschema.validate(model, schema)
print("schema OK")
PY

# Compile L2 Mermaid
python3 tools/d4_compile.py render \
  --arch examples/payment/system.arch.yaml \
  --target mermaid --level 2 \
  --out examples/payment/expected/L2.mmd

# Generate tickets
python3 tools/d4_compile.py tickets \
  --arch examples/payment/system.arch.yaml \
  --out examples/payment/expected/tickets.md

# Lint the example
python3 d4_linter.py \
  --arch examples/payment/system.arch.yaml \
  --src examples/payment/src \
  --tests examples/payment/tests \
  --iac examples/payment/iac
```

CI runs schema validation, compile-twice determinism, golden comparison, the
positive example, every negative fixture, and the boundary audit.

## 6. Catalog maintenance

- Add new skills only with a role, repository, license, pin, audit date, runtime,
  and risk.
- Remove a skill if its license disappears or its pin cannot be reproduced.
- Keep the canonical role table small; optional skills belong in the detailed
  catalog.
- The D4 compiler and linter are the only tools allowed to enforce the contract;
  external skills are advisory.
