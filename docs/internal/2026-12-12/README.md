# Review Inputs: 2026-12-12

**Status:** Non-normative review inputs
**Dispositions:** [DEC-D4-022](../decisions.md#dec-d4-022--review-dispositions-and-v11-priorities)
**Release plan:** [`plan-v1.0-hardening.md`](../plan-v1.0-hardening.md)

These documents were produced after the v1.0 implementation. They are inputs to
the v1.0.0 release-hardening phase and the v1.1 planning discussion. They are
not specification, compiler, or linter contracts, and they do not override the
normative documents:

- [D4 specification](../../specification.md)
- [Compiler contract](../../compiler.md)
- [Linter contract](../../linter.md)

## Documents

| Document | Focus | Disposition |
| :--- | :--- | :--- |
| [Critical Evaluation](D4-Critical-Evaluation.md) | Strengths, ceremony risks, adoption verdict | Pilot recommendation accepted; simplification and cross-sidecar work deferred to v1.1 |
| [Independent Critical Review](D4_Independent_Critical_Review.md) | Technical weaknesses, competitor comparison, improvement priorities | Conformance audit and positioning accepted; discovery, interop, contracts, and tracker work deferred to v1.1 |
| [Repository Structure Proposal](D4-Repo-Structure-Proposal.md) | Root layout and harness-folder cleanup | Accepted with `.opencode/` kept at root (DEC-D4-023) |
| [Versioning and Release Example](D4-Versioning-and-Release-Example.md) | SemVer, tags, GitHub Releases, release notes | Accepted (DEC-D4-024) |

## Disposition summary

- **Accepted now:** prove v1.0 conformance; run a real-world pilot; clean the
  repository layout; publish a tagged release; record the architecture-assurance
  positioning for v1.1.
- **Deferred to v1.1:** cross-sidecar and multi-repository modelling,
  `d4.config.yaml`, automated architecture discovery/reconciliation,
  Structurizr/LikeC4 exchange, API/data contracts, tracker adapters, and
  enterprise registry work.
- **Rejected as stated:** treating D4 only as an experiment; changing the v1.0
  model or ID grammar before the pilot evidence is assessed.
- **Stale claims:** the README no longer says the linter is not
  v1.0-conformant, and the schema/compiler contracts have been frozen since
  2026-12-05. The audit records current evidence rather than repeating these
  observations.

## Evidence that changed the plan

The data-platform pilot (`/home/paul/repos/data-platform`, commit `fa363a9`)
showed that the toolchain works at realistic scale: 21 containers, 51
components, 135 relationships, 56 render targets, 52 tickets, and 155
`plan_refs`. Compile-all reports every artifact fresh; the correct lint
invocation reports 0 errors and 6 boundary warnings. The pilot also exposed the
leading v1.1 friction: roots are implicit, and omitting `apps/` or `compose/`
produces 62 false missing-annotation errors. See
[`pilot-data-platform.md`](../pilot-data-platform.md) when it lands and
[DEC-D4-022](../decisions.md#dec-d4-022--review-dispositions-and-v11-priorities).
