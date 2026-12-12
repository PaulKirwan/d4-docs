# D4 Versioning Strategy & v1.0.0 Release Example

**Project:** [PaulKirwan/d4-docs](https://github.com/PaulKirwan/d4-docs)  
**Recommendation date:** 2026-12-12

---

## Recommended Strategy

For D4 (specification + schema + compiler/linter + templates + agent skills + scripts), use:

- **Tags on `main`** + **GitHub Releases**
- Avoid long-lived version branches unless you later need to support multiple major versions in parallel

### Semantic Versioning Rules for D4

| Change type | Version bump | Example |
|-------------|--------------|---------|
| Breaking change to schema, ID rules, compiler contract, or linter behaviour | **Major** | `v2.0.0` |
| New features, new render targets, new fields (backward compatible) | **Minor** | `v1.1.0` |
| Bug fixes, documentation, templates, skill improvements | **Patch** | `v1.0.1` |

Keep the JSON Schema `schema_version` aligned with the major.minor of the D4 release.

---

## How to Publish a Version

```bash
# 1. Make sure main is clean and up to date
git checkout main
git pull

# 2. Create an annotated tag
git tag -a v1.0.0 -m "D4 v1.0.0 – Initial stable release"

# 3. Push the tag
git push origin v1.0.0

# 4. Create a GitHub Release from the tag (via UI or gh CLI)
gh release create v1.0.0 --title "D4 v1.0.0" --notes-file RELEASE_NOTES.md
```

---

## Concrete Example: v1.0.0 Release Notes

Copy the content below into the GitHub Release body (or a `RELEASE_NOTES.md` file).

```markdown
# D4 v1.0.0 – Initial Stable Release

**Release date:** 2026-12-XX  
**Specification status:** Definitive

This is the first stable release of **Decomposable Diagram-Driven Documentation (D4)**.

D4 provides a tool-agnostic, documentation-as-code method where a YAML `.arch.yaml` sidecar is the single source of truth. Diagrams, architecture indexes, Markdown pages, and planning tickets are deterministic compiled views.

---

### What's Included

- **D4 Specification v1.0** – Full normative specification
- **JSON Schema** (`schema/d4-arch.schema.json`)
- **Reference Compiler** (`tools/d4_compile.py`)
- **Linter** (`d4_linter.py`) with traceability and drift checks
- **Project Initializer** (`tools/d4_init.py`)
- **Document & Project Templates**
- **Portable Agent Skill** (`skills/d4/SKILL.md`) + harness rules for major AI coding tools
- **Reference Example** (Payment system)
- **CI Workflow** and deterministic scripts

### Supported Render Targets

| Format              | Status     | Artifact          |
|---------------------|------------|-------------------|
| Mermaid             | Supported  | `.mmd`            |
| Draw.io / mxGraph   | Supported  | uncompressed `.drawio` |
| PlantUML C4         | Supported  | `.puml`           |
| Structurizr DSL     | Supported  | `.dsl`            |
| Markdown page       | Supported  | `.md` + embedded Mermaid |
| Architecture Index  | Supported  | `.md` landing page |

---

### Getting Started

```bash
python3 tools/d4_init.py --target /path/to/your-project
```

Then follow the [Getting Started guide](https://github.com/PaulKirwan/d4-docs/blob/v1.0.0/docs/getting-started.md).

---

### Notable Design Decisions in v1.0

- Hierarchical IDs: `SYS-*` → `CNT-*` → `CMP-*`
- Relationship IDs use container-level abbreviations for readability
- Explicit lifecycle statuses: `planned` | `active` | `deprecated`
- Cross-sidecar relationships are **out of scope** in v1.0
- Strong traceability between architecture model, source annotations, tests, and tickets

---

### Upgrade / Migration Notes

This is the initial release. Projects using any pre-v1.0 drafts should:

1. Re-run `tools/d4_init.py --update <target>` (or start fresh)
2. Align their `.arch.yaml` with the v1.0 schema
3. Recompile all diagrams
4. Update code annotations to the final ID taxonomy

See [docs/upgrading.md](https://github.com/PaulKirwan/d4-docs/blob/v1.0.0/docs/upgrading.md) for details.

---

### Breaking Changes

None (first stable release).

---

### Known Limitations

- Cross-sidecar / cross-repository relationships are not yet supported
- The linter is still being brought to full v1.0 conformance in some edge cases
- Large multi-context systems may require careful ID abbreviation planning

---

### Feedback & Contributions

Issues and pull requests are welcome.  
See [CONTRIBUTING.md](https://github.com/PaulKirwan/d4-docs/blob/v1.0.0/CONTRIBUTING.md).

**License:** MIT
```

---

## Optional: Assets to Attach to the Release

When creating the GitHub Release you can optionally attach:

- A zip of the project starter (the files that `d4_init.py` copies)
- The JSON Schema file
- A rendered PDF of the specification (if you generate one)

Most users will simply clone or checkout the tag, so assets are optional but nice.

---

## Future Releases

For subsequent releases just repeat the process:

```bash
git tag -a v1.0.1 -m "D4 v1.0.1 – Bug fixes and documentation improvements"
git push origin v1.0.1
```

Keep release notes focused on:
- What changed
- Migration / upgrade steps (especially for minor/major versions)
- Any deprecations
```
