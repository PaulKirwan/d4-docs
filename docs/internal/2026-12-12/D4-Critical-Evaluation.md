# Critical Evaluation of D4 (Decomposable Diagram-Driven Documentation)

**Date:** 2026-12-11  
**Subject:** [PaulKirwan/d4-docs](https://github.com/PaulKirwan/d4-docs)

D4 is a rigorous, opinionated documentation-as-code system centered on a YAML `.arch.yaml` sidecar as the single source of truth. Diagrams, Markdown pages, architecture indexes, and planning tickets are deterministic compiled views. It is heavily inspired by the C4 model and aims for strong bidirectional traceability between architecture, code, tests, IaC, and tickets.

The specification is dated **2026-12-05** and marked v1.0.0. As of the evaluation date, the project is essentially brand new.

---

## Strengths

- **Genuine single source of truth**. The sidecar is authoritative; generated artifacts carry `model-sha256` provenance headers. This is stricter and cleaner than most “diagrams as code” approaches.
- **Multi-format compilation** out of the box: Mermaid, uncompressed Draw.io, PlantUML C4, Structurizr DSL, Markdown pages, and architecture-index pages. This is unusually comprehensive.
- **Explicit lifecycle** (`planned` / `active` / `deprecated`) with clear rules about which statuses require code annotations and which generate tickets.
- **Traceability design**. Stable hierarchical IDs (`SYS-*.CNT-*.CMP-*`, `REL-*`) plus `@arch-id` / `@arch-rel` annotations and test naming conventions create a closed loop that the linter can enforce. Few systems attempt this level of architecture ↔ code linkage.
- **AI-agent readiness**. The portable skill + extensive harness rules (Claude Code, Cursor, Copilot, Windsurf, Aider, etc.) show the author understands modern agentic workflows.
- **Vendored tooling**. `d4_init.py` copies the compiler, linter, schema, and skill into the target project. No package manager dependency is a practical plus.
- **Security awareness**. Cross-boundary `EXT-*` relationships trigger review diagnostics.

---

## Weaknesses and Risks

### 1. High ceremony and rigidity
The ID taxonomy is extremely prescriptive. Relationship abbreviations deliberately use the *containing container* name even when the source is a component. This is non-obvious, easy to get wrong, and creates cognitive load. The linter will catch many mistakes, but the rules feel over-constrained for the benefit they provide.

### 2. Cross-sidecar relationships are out of scope in v1.0
This is a significant limitation. Real systems almost always span multiple bounded contexts or repositories. Teams will either (a) force everything into one giant sidecar or (b) invent workarounds that undermine the model.

### 3. Annotation burden
Every `active` container/component and its relationships must be annotated in source, tests, and optionally IaC. In practice this often becomes:
- Incomplete (developers skip or forget)
- Noisy (comments that add little value)
- Fragile (refactoring breaks annotations)

The linter helps, but the cost of maintaining the annotations is non-trivial.

### 4. Process overhead vs. value
The full loop (edit sidecar → compile → generate tickets → update `plan_refs` → annotate code → lint → commit generated files) is heavy. For small-to-medium teams or fast-moving products this can tip into architecture theater. The system rewards disciplined teams and punishes everyone else.

### 5. Maturity and adoption risk
- The project is days old.
- The README notes that the current linter is *not* fully v1.0-conformant.
- There is almost no external usage data, case studies, or battle-testing.
- Schema and compiler contracts are still evolving.

### 6. YAML scalability
Large systems will produce verbose sidecars. Nested containers + components + many relationships + plan_refs + tech_stack + standards can become hard to navigate and review in PRs.

### 7. Relationship ID design
`REL-<SRC>-<TGT>-<NN>` with the abbreviation rules and global uniqueness requirement across all sidecars in a lint run is fragile. Collisions become more likely as the organization grows.

---

## Positioning Relative to Alternatives

| Approach                  | Flexibility | Traceability | Ceremony | Multi-format | Agent Support |
|---------------------------|-------------|--------------|----------|--------------|---------------|
| Pure Structurizr / C4     | High        | Low–Medium   | Low      | Excellent    | Medium        |
| Ad-hoc Mermaid + ADRs     | Very High   | Low          | Very Low | Poor         | High          |
| **D4**                    | Low–Medium  | High         | High     | Excellent    | Very High     |
| arc42 + PlantUML          | Medium      | Medium       | Medium   | Medium       | Medium        |

D4 occupies a niche: teams that want **enforced** architecture–code–ticket linkage and are willing to accept process cost in exchange for reduced drift.

---

## Verdict

D4 is one of the more thoughtful and complete attempts at closing the architecture–implementation loop that has appeared recently. The design is coherent, the multi-renderer support is strong, and the agent skill work is unusually thorough.

However, it is **over-engineered for most teams** and carries real adoption risk because of its rigidity and ceremony. It will likely succeed best in:
- Regulated or high-assurance environments
- Large organizations with dedicated architecture roles
- Teams that already run strict “docs as code + lint in CI” cultures

For the majority of product engineering teams it risks becoming another set of rules that are gradually ignored or worked around. The exclusion of cross-sidecar relationships and the complexity of the ID system are the two design decisions most likely to force future breaking changes or forks.

**Recommendation**: Treat it as an interesting experiment worth watching. Pilot it on a single bounded context before committing a larger codebase. Pay close attention to whether developers actually keep the annotations and `plan_refs` current after the first month.
