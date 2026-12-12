# Discovery Spike: What Can Be Inferred Safely?

**Date:** 2026-12-12
**Status:** Report — no production discovery in v1.1
**Decision:** [DEC-D4-031](decisions.md#dec-d4-031--discovery-scope-preflight-before-inference)
**Related:** [`plan-v1.1.md`](plan-v1.1.md) Phase 3 · [Data-platform pilot](pilot-data-platform.md)

---

## 1. Question

The independent review recommends automated architecture discovery. The critical
evaluation warns that inferred models can be wrong and add maintenance. This
spike asks a narrower question:

> Which facts can a tool infer from code, IaC, and API definitions with enough
> confidence to draft a D4 sidecar, and which facts require human intent?

## 2. Inputs examined

- The vendored `drawio-skill` importers (Terraform, Kubernetes, compose, SQL,
  OpenAPI, AsyncAPI, Protocol Buffers, GraphQL) and its Diagram IR.
- The D4 sidecar model and the data-platform pilot.
- The v1.1 `d4 doctor` preflight, which already diagnoses root/annotation gaps.

## 3. Findings

### Reliable enough for a draft

| Fact | Typical source | Caveat |
| :--- | :--- | :--- |
| Container/service existence | Compose services, Kubernetes workloads, Terraform resources | Resource type must be mapped to a D4 container type |
| Direct runtime dependency | Compose `depends_on`, Terraform references, Kubernetes service selectors | Direction and protocol may still be ambiguous |
| External system participation | API clients, outbound URLs, external hostnames | Cannot distinguish a governed D4 system from `EXT-*` |
| Technology hint | Image names, resource types, runtime metadata | May be noisy; belongs in `tech_stack` only after review |
| API surface | OpenAPI/AsyncAPI documents, SQL schemas | Contracts, not architecture intent |

### Not reliable without human intent

- **System and container boundaries** — a repository may contain one system, many
  systems, or a deployable that is not a D4 container.
- **Component decomposition** — modules and packages do not map cleanly to D4
  components.
- **Ownership** — teams, on-call ownership, and cost ownership are organisational
  facts, not code facts.
- **Lifecycle status** — whether something is planned, active, or deprecated
  cannot be inferred from code presence alone.
- **Trust and data boundaries** — classification, resilience, and security
  review are intent and policy.
- **Cross-system relationships** — a dependency may be a runtime call, a shared
  database, a build-time dependency, or a copy-paste; the source sidecar should
  declare it deliberately.
- **Traceability IDs and `plan_refs`** — these are the human contract.

## 4. Recommendation

1. **Keep discovery out of v1.1 enforcement.** `d4 doctor` diagnoses
   configuration and annotation gaps; it does not invent entities.
2. **A future discovery tool must produce a draft, not a merge.** Draft
   entities should be `status: planned`, carry no annotations, and include a
   review checklist for names, boundaries, owners, and relationships.
3. **Never auto-annotate source code.** Annotation placement is a human/agent
   decision tied to implementation, not a property of an import.
4. **Start with the highest-confidence input.** Compose/Kubernetes service
   graphs are safer than source import analysis; OpenAPI/AsyncAPI is better for
   contracts than for architecture topology.
5. **Measure false positives before enabling a gate.** The v1.2 spike should
   report precision/recall on the data-platform model and at least one
   brownfield repository.

## 5. Proposed v1.2 spike

- Build a read-only importer that emits `draft.arch.yaml` plus a review report.
- Compare the draft with the human-maintained data-platform sidecar.
- Record which relationships were missed, invented, or misdirected.
- Do not add draft output to `render_targets` or the linter gate until the
  review report is accepted.

## 6. Outcome

- v1.1 ships the preflight doctor only.
- Production discovery remains a v1.2 research item.
- The existing annotation and registry model stays authoritative.
