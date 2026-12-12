# Getting Started with D4

This guide is for using D4 to document a **new project**. For the normative
rules, read the [specification](specification.md); for the compact version, use
the [quick reference](quick-reference.md).

## 1. What you get

A D4 project has:

```text
your-project/
├── system.arch.yaml              # source of truth
├── docs/
│   ├── README.md                 # project documentation index
│   ├── architecture/             # compiled Mermaid/Draw.io/PlantUML views
│   └── planning/                 # generated tickets
├── src/                          # annotated implementation
├── tests/                        # relationship/contract tests
├── iac/                          # optional ArchID tags
├── tools/
│   ├── d4_compile.py
│   └── d4_model.py
├── scripts/
│   ├── compile-all.py
│   ├── check-doc-links.py
│   └── check-determinism.py
├── schema/
│   └── d4-arch.schema.json
└── d4_linter.py
```

The sidecar is authoritative. Diagrams and tickets are compiled views and must
never be hand-edited.

## 2. Scaffold a project

From a D4 repository checkout:

```bash
python3 tools/d4_init.py --target /path/to/your-project
```

The initializer copies the toolchain into the project, so no package install is
required.

The command copies the sidecar starter, architecture docs, CI workflow, schema,
compiler, and linter into the target. It refuses to overwrite existing files
unless `--force` is passed.

## 3. Describe the system

Start with the system, its containers, external systems, people, and the most
important relationships. A minimal model:

```yaml
schema_version: "1.0"
system:
  id: SYS-DEMO
  name: "Demo System"
  render_targets:
    - format: mermaid
      output: "{docs}/architecture/L2.mmd"
      zoom_level: 2
  containers:
    - id: SYS-DEMO.CNT-API
      name: "Demo API"
      type: service
      tech_stack: ["Python"]
      components:
        - id: SYS-DEMO.CNT-API.CMP-ROUTER
          name: "Router"
          type: module
  externals:
    - id: EXT-PAYMENTS
      name: "Payments Provider"
      type: external_saas
  relationships:
    - id: REL-API-PAYMENTS-01
      source: SYS-DEMO.CNT-API.CMP-ROUTER
      target: EXT-PAYMENTS
      label: "Send payment"
      protocol: "HTTPS"
      sync: true
```

Rules to remember:

- IDs use the dot-notation hierarchy. Component relationship abbreviations use
  the containing container name.
- `CNT`/`CMP`/`REL` use `planned`, `active`, or `deprecated`.
- `planned` and `deprecated` are exempt from code annotations.
- Structurizr is supported through the `.dsl` target.
- Level 3 render targets require `focus`.

See [sidecar-starter-template.yaml](../templates/documents/sidecar-starter-template.yaml)
for the full starter.

## 4. Compile views

Compile every target declared in the sidecar with one deterministic command:

```bash
python3 scripts/compile-all.py --arch system.arch.yaml
```

For a single view:

```bash
python3 tools/d4_compile.py render \
  --arch system.arch.yaml \
  --target mermaid --level 2 \
  --out docs/architecture/L2.mmd
```

Repeat for Mermaid, Draw.io, PlantUML, Structurizr, and Markdown pages as needed.
For a page that renders in GitHub/GitLab and most docs sites, add a Markdown
target:

```yaml
- format: "markdown"
  output: "{docs}/architecture/L2.md"
  zoom_level: 2
```

The generated page embeds the Mermaid view, carries the provenance header,
adds overview/node/relationship tables and boundary-crossing notes, and links to
the sidecar and raw `.mmd` source.

For an architectural landing page, add one level-1 index target:

```yaml
- format: "architecture-index"
  output: "{docs}/architecture/index.md"
  zoom_level: 1
```

It embeds the L1 system context and links every other declared view.

Each artifact gets a `model-sha256` provenance header. Commit the text artifact
together with the sidecar change.

## 5. Generate the work breakdown

```bash
python3 tools/d4_compile.py tickets \
  --arch system.arch.yaml \
  --out docs/planning/tickets.md
```

Create the tickets in your tracker, then write the ticket IDs back into
`plan_refs` in the sidecar.

## 6. Annotate code, tests, and IaC

Source:

```text
@arch-id: SYS-DEMO.CNT-API.CMP-ROUTER
@arch-rel: REL-API-PAYMENTS-01
```

Terraform/Pulumi:

```hcl
tags = {
  ArchID = "SYS-DEMO.CNT-API"
}
```

Tests:

```text
Test_REL_API_PAYMENTS_01_SendPayment
```

Only `active` entities need annotations.

## 7. Run the gate

The scaffold creates `d4.config.yaml` with the default roots:

```yaml
config_version: "1.0"
docs_dir: docs
src: [src]
tests: [tests]
iac: [iac]
```

`docs_dir` is the root for generated documentation. Use `.d4-docs` to keep D4
output separate from hand-written `docs/`. Sidecar render targets use the
`{docs}` token, for example `output: "{docs}/architecture/L2.md"`, so changing
`docs_dir` does not require editing every target. Paths without `{docs}` remain
relative to the sidecar.

Run the preflight first:

```bash
python3 tools/d4_doctor.py \
  --arch system.arch.yaml \
  --config d4.config.yaml
```

It reports missing roots, missing annotations, and missing artifacts before the
full lint. Then run the linter with the config:

```bash
python3 d4_linter.py \
  --arch system.arch.yaml \
  --config d4.config.yaml
```

The linter also auto-discovers `d4.config.yaml` next to the sidecar. `--src`,
`--tests`, and `--iac` remain available and override the corresponding config
list. Add one entry per source/IaC root; for example, `src: [src, apps]` and
`iac: [iac, compose]`. If a root is omitted, every active entity implemented
there looks unannotated and the linter reports a burst of `D4-L011`/`D4-L012`
errors. Check the roots before editing annotations.

The scaffolded project vendors `d4_linter.py`, so no package install is required.

Common diagnostics:

- `D4-L011`/`L012` — missing annotation.
- `D4-L013`/`L014` — ghost annotation.
- `D4-L021` — stale diagram; recompile.
- `D4-L001` — duplicate ID across sidecars.
- `D4-L030` — cross-boundary change needs security review.

## 8. Add the agent skill

The portable skill lives at [skills/d4/SKILL.md](../skills/d4/SKILL.md). The
scaffold installs it into the harness locations the major tools expect:

- OpenCode: `.opencode/skills/d4/SKILL.md`
- Claude Code: `.claude/skills/d4/SKILL.md`
- Antigravity / AGENTS-compatible: `.agents/skills/d4/SKILL.md`

The generated `AGENTS.md` references the installed skill. Use
`tools/d4_init.py --all-harnesses` to add the optional Windsurf, Cline, Roo,
Continue, Junie, Amazon Q, and Kilo Code rules.

## 9. Upgrading later

Use the [upgrade guide](upgrading.md) and `tools/d4_init.py --update <target>`
to refresh vendored tooling without touching project-owned files.

## 10. Keep the project honest

- Edit `system.arch.yaml`, then recompile.
- Do not hand-edit generated `.mmd`, `.drawio`, or `.puml` files.
- Update `plan_refs` when tickets are created.
- Review cross-boundary `EXT-*` relationships with security.
- Use the [templates](../templates/documents/README.md) for specs, plans, tasks,
  evidence, decisions, progress logs, and pull requests.
