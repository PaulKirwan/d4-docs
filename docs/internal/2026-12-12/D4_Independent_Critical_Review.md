# Independent Critical Review of D4

**Repository:**
[PaulKirwan/d4-docs](https://github.com/PaulKirwan/d4-docs)\
**Review focus:** Technical weaknesses, strategic positioning, and
comparison with existing architecture tools\
**Assessment type:** Qualitative review of the repository documentation
and described design; not a completed execution-based code audit.

------------------------------------------------------------------------

## Executive summary

D4 addresses a genuine software-engineering problem: architecture
documentation gradually becomes inconsistent with the implementation.

Its central design decision is sensible: maintain architecture in
structured YAML files (`.arch.yaml`) and generate diagrams and
documentation from that source. The repository describes a broader
proposition than a diagram generator, including a specification,
compiler, linter, JSON Schema, project initializer, CI workflow, agent
instructions, and reference examples.

That makes D4 an attempt at an **architecture governance and
traceability system**, not simply a documentation tool.

The most important distinction in evaluating it is this:

> Generating consistent documentation is not the same as guaranteeing
> that the documentation accurately represents the running software.

That distinction should guide D4's future development and any adoption
decision.

### Overall assessment

**Conceptual potential: 7.5/10** --- a subjective assessment of the
proposition, not a measured product score.

  Dimension                                     Assessment
  -------------------------------------- -----------------
  Problem being addressed                             9/10
  Architectural approach                              8/10
  Specification design                                8/10
  Differentiation                                     7/10
  Enterprise readiness                                5/10
  AI-agent opportunity                                9/10
  Demonstrated implementation maturity     Not established

The concept is promising, particularly for AI-assisted software
development. However, implementation conformance, cross-repository
support, automated architecture discovery, and interoperability need
further evidence.

------------------------------------------------------------------------

## 1. What D4 gets right

### 1.1 Separation of architecture from presentation

D4 distinguishes the architecture model from its visual representations.
The same model can produce Mermaid, Draw.io, PlantUML, Structurizr, and
Markdown outputs.

This reduces the risk of diagrams becoming competing sources of truth.

### 1.2 Architecture identity

Hierarchical identifiers provide a stable way to refer to architecture
elements. For example:

``` text
SYS-PAY
  SYS-PAY.CNT-API
    SYS-PAY.CNT-API.CMP-ROUTER
```

Relationships also receive their own identifiers.

This matters because architecture components need to remain identifiable
across documentation, source code, implementation plans, and tests.

### 1.3 Multiple levels of abstraction

The three zoom levels are a good idea:

-   **L1:** System context.
-   **L2:** Containers and external dependencies.
-   **L3:** Components within a selected container.

This addresses a common problem with architecture diagrams: they can be
too abstract to be useful or so detailed that nobody can understand
them.

### 1.4 Drift detection

The specification describes content-hash-based provenance rather than
relying solely on file modification times. This is a better foundation
for reproducible builds and CI validation.

### 1.5 Architecture governance

The boundary audit is an interesting addition. It can flag changes to
relationships between internal components and external systems for
additional security review.

These are meaningful capabilities, not merely cosmetic features.

------------------------------------------------------------------------

## 2. Critical technical assessment

### 2.1 The source-of-truth problem

**Severity: Critical**

D4 makes YAML authoritative, but that does not make YAML accurate.

Consider an AI coding agent that changes an API to communicate directly
with a database rather than through a service. The code may work, the
tests may pass, and the architecture YAML may remain unchanged.

The generated diagrams will still be consistent with the YAML, but wrong
about the actual system.

D4 therefore needs stronger mechanisms for comparing declared
architecture with observed implementation.

**Recommendation:** Introduce automated architecture discovery and
reconciliation, with human approval for model changes.

### 2.2 Maintenance overhead

**Severity: Critical**

Requiring developers to maintain architecture IDs in source files and
tests creates additional work. In a large project, this can become a
second documentation burden.

It is particularly problematic when code is frequently refactored.

**Recommendation:** Prefer automated discovery, framework integrations,
and conventions over manually maintained annotations wherever possible.

### 2.3 Limited architectural scope

**Severity: High**

The v1.0 specification focuses on systems, containers, components,
people, externals, and relationships. That is a reasonable starting
point, but modern architectures also need to represent:

-   Cloud infrastructure and deployment topology.
-   Data flows and event schemas.
-   API contracts.
-   Identity and trust boundaries.
-   Runtime dependencies.
-   Data ownership.
-   Resilience and failure domains.
-   Multi-region deployments.
-   Infrastructure-as-code resources.

D4 captures some related metadata, but its current model should not be
assumed to be a complete enterprise architecture metamodel.

**Recommendation:** Introduce optional, extensible domain models without
making the core schema excessively complicated.

### 2.4 Multi-repository architecture

**Severity: Critical**

The specification explicitly excludes cross-sidecar relationships in
v1.0. This is a substantial limitation for microservices and enterprise
systems where services are distributed across repositories.

Global ID uniqueness is useful, but it does not solve distributed
architecture modelling.

**Recommendation:** Support system-level architecture registries,
cross-repository references, and versioned external architecture
contracts.

### 2.5 Ticket generation

**Severity: Medium**

Generating Markdown tickets is helpful, but it is not equivalent to
integration with Jira, GitHub Issues, Azure DevOps, or Linear.

Maintaining ticket references manually also creates another potential
source of drift.

**Recommendation:** Add optional tracker adapters, bidirectional
synchronisation, and reconciliation.

### 2.6 AI-agent reliability

**Severity: High**

Supporting multiple AI coding assistants is a good decision. However,
providing agent instructions does not guarantee that agents will follow
them correctly.

Agents can:

-   Invent architecture components.
-   Incorrectly infer dependencies.
-   Update YAML without updating implementation.
-   Generate misleading diagrams.
-   Ignore architectural constraints.

**Recommendation:** Make the compiler and linter the enforcement
authority, not the AI agent's instructions.

### 2.7 Implementation conformance

The repository's specification distinguishes between the v1.0 normative
contracts and the older pre-v1.0 implementation. It explicitly notes
that the older linter does not satisfy the v1.0 requirements.

The specification identifies shortcomings including:

-   Incomplete external and person registration.
-   Missing relationship checks.
-   Incomplete zoom-level validation.
-   Modification-time-based drift detection.
-   Incomplete annotation scanning.

It also identifies the reference compiler, schema, and v1.0 linter as
contracts to implement.

This matters because there is a difference between:

1.  Having a comprehensive specification.
2.  Having an implementation that conforms to it.
3.  Having an implementation proven reliable in real production
    projects.

D4 should not be treated as production-ready purely on the strength of
its specification.

**Recommendation:** Conduct a conformance audit. Run the reference
example, negative fixtures, determinism tests, and CI gate against the
actual implementation.

------------------------------------------------------------------------

## 3. Comparison with existing tools

D4 is entering an established space. Its value therefore depends on what
it does better, rather than simply what it can generate.

The most relevant comparisons are Structurizr, LikeC4, and Backstage.

### 3.1 Structurizr

[Structurizr](https://structurizr.com/) is a mature architecture-as-code
approach based on the C4 model. It supports multiple diagrams from one
model, architecture documentation, and perspectives.

**Strengths:**

-   Mature architecture-as-code approach.
-   Native C4 modelling.
-   Multiple diagrams generated from one model.
-   Architecture documentation and perspectives.
-   Established ecosystem and DSL.

**Relevance to D4:** Structurizr is the closest competitor for
architecture modelling and diagram generation. D4 needs to differentiate
itself beyond these capabilities.

### 3.2 LikeC4

[LikeC4](https://likec4.dev/) provides an architecture-as-code modelling
language, nested architecture levels, multiple views, IDE support, live
previews, and model navigation.

**Strengths:**

-   Customisable modelling language.
-   Nested architecture levels.
-   Multiple views from one model.
-   IDE integration and live previews.
-   Interactive architecture exploration.

**Relevance to D4:** LikeC4 is a strong competitor for modelling and
visualisation. D4's opportunity is to offer deeper implementation
traceability and governance.

### 3.3 Backstage

[Backstage](https://backstage.io/) is an open-source developer portal
and software catalogue.

**Strengths:**

-   Centralised software catalogue.
-   Component, API, resource, and system relationships.
-   Ownership and service discovery.
-   Extensible developer portal.

**Relevance to D4:** Backstage is complementary rather than a direct
diagramming competitor. It provides an organisational catalogue and
service-discovery context that D4 could integrate with.

### 3.4 Qualitative comparison

  -------------------------------------------------------------------------------
  Capability      D4             Structurizr    LikeC4         Backstage
  --------------- -------------- -------------- -------------- ------------------
  Architecture as Yes            Yes            Yes            Partial
  code                                                         

  Multiple        Yes            Yes            Yes            Via plugins
  diagram views                                                

  C4-style        Yes            Native         Inspired       Partial
  modelling                                                    

  Generated       Yes            Yes            Yes            Yes
  documentation                                                

  Source-code     Yes, as        Limited native Limited native Catalogue metadata
  traceability    described      support        support        

  Architecture CI Yes, as        Available      Yes            Plugin-dependent
  validation      described      through                       
                                 tooling                       

  Ticket          Yes, as        Not core       Not core       Integrations
  generation      described                                    

  Architecture    Yes            Model-based    Model-based    Metadata
  annotations                                                  

  AI-agent        Explicit       AI-friendly    Extensible     Plugin-dependent
  instructions                                                 

  Enterprise      No             No             No             Yes
  software                                                     
  catalogue                                                    
  -------------------------------------------------------------------------------

This is a qualitative comparison of documented capabilities, not a
benchmark of implementation performance. Feature depth, maturity,
integrations, and operational characteristics need separate validation.

### 3.5 What the comparison reveals

D4's strongest differentiator is not diagram generation. Structurizr and
LikeC4 already solve that problem well.

Its potentially distinctive proposition is the combination of:

1.  Architecture modelling.
2.  Traceability to implementation.
3.  Architecture compliance checks.
4.  Generated implementation work items.
5.  AI-agent workflow integration.

That is a more interesting proposition.

**Recommended positioning:** D4 should be positioned as an
**architecture governance and traceability layer**, rather than another
architecture diagramming tool.

### 3.6 Where D4 could win

There is a particularly interesting opportunity with AI-assisted
software development.

The market is already moving towards using AI agents to generate
architecture models from code, update models through pull requests, and
identify architecture drift.

D4 could differentiate itself by providing a repeatable, enforceable
workflow for those activities rather than relying on agent instructions
alone.

### 3.7 Where D4 could lose

There are three major risks:

-   **Reinventing existing functionality:** D4 could spend considerable
    effort reproducing features that Structurizr and LikeC4 already
    provide.
-   **Schema lock-in:** A proprietary architecture format could
    discourage adoption if it cannot exchange models cleanly with
    existing tools.
-   **Operational friction:** If maintaining annotations and YAML
    becomes more work than maintaining diagrams, developers will
    eventually stop doing it.

**Recommendation:** Support importing and exporting architecture models,
particularly through Structurizr DSL and standard C4 concepts.

------------------------------------------------------------------------

## 4. Recommended improvements

The following priorities focus on making D4 useful in real development
environments.

  -----------------------------------------------------------------------
  Priority                Improvement             Reason
  ----------------------- ----------------------- -----------------------
  P0                      Prove v1.0              Establish trust
                          implementation          
                          conformance             

  P0                      Automated architecture  Reduce manual
                          discovery               maintenance

  P0                      Cross-repository        Support real enterprise
                          modelling               systems

  P1                      Structurizr/LikeC4      Avoid reinventing
                          interoperability        existing tools

  P1                      Architecture change     Make the model
                          impact analysis         operationally useful

  P1                      AI architecture         Reduce agent-generated
                          validation              errors

  P1                      API and data contract   Improve architectural
                          modelling               completeness

  P2                      Jira/GitHub/Azure       Improve delivery
                          DevOps integrations     workflow

  P2                      Enterprise architecture Support
                          registry                organisation-wide
                                                  adoption
  -----------------------------------------------------------------------

### 4.1 Architecture discovery and reconciliation

This would be the highest-priority product enhancement.

D4 could inspect:

-   Source-code dependencies.
-   API definitions.
-   Database access.
-   Message broker subscriptions.
-   Infrastructure-as-code.
-   Deployment manifests.

It could then compare the observed architecture with the declared
architecture.

``` text
Declared architecture
        |
        v
     D4 Model
        |
        +------------------+
        |                  |
        v                  v
 Generated diagrams   Code / IaC analysis
                           |
                           v
                    Observed architecture
                           |
                           v
                      Reconciliation
                           |
              +------------+------------+
              |            |            |
              v            v            v
          Consistent   Missing link   Unexpected
                       in model       dependency
```

The critical difference is that D4 would no longer just validate its own
documentation. It would begin validating architecture against
implementation evidence.

### 4.2 Architecture change impact analysis

Suppose an AI agent changes a payment service.

D4 should be able to identify:

-   Which architecture components are affected?
-   Which services depend on them?
-   Which APIs could be affected?
-   Which tests should be run?
-   Which architecture decisions need reviewing?
-   Which security boundaries have changed?

This could make D4 valuable during everyday development, not just
documentation maintenance.

### 4.3 AI architecture governance

Introduce a controlled workflow:

1.  Agent proposes an architecture change.
2.  D4 validates the model.
3.  D4 checks implementation consistency.
4.  D4 identifies affected components and contracts.
5.  A human reviews significant architecture changes.
6.  CI enforces the approved result.

The agent should not be allowed to silently redefine the architecture.

### 4.4 Cross-repository architecture registry

A central architecture registry could contain references to individual
project sidecars.

For example:

``` text
Enterprise Architecture
|
+-- Customer Platform
|   +-- Customer API
|   +-- Customer Database
|
+-- Payment Platform
|   +-- Payment API
|   +-- Payment Processing
|
+-- Identity Platform
    +-- Authentication
    +-- Authorisation
```

Individual repositories would retain ownership of their models, but D4
could assemble them into an organisation-wide view.

### 4.5 Architecture contracts

Architecture relationships should optionally carry machine-verifiable
contracts.

For example:

``` yaml
- id: REL-API-STRIPE-01
  source: SYS-PAY.CNT-API.CMP-ROUTER
  target: EXT-STRIPE
  label: Execute charge
  contract:
    type: openapi
    path: contracts/stripe-adapter.yaml
```

This creates a bridge between architectural intent and actual interface
definitions.

The same principle could be extended to AsyncAPI, event schemas,
database contracts, and infrastructure definitions.

------------------------------------------------------------------------

## 5. The biggest strategic opportunity

D4 could become something considerably more useful than an architecture
documentation generator.

  Traditional architecture tools   Potential future D4
  -------------------------------- ------------------------------------
  Describe architecture            Describe and validate architecture
  Generate diagrams                Generate and reconcile diagrams
  Record dependencies              Discover and verify dependencies
  Document interfaces              Validate interface contracts
  Record implementation plans      Track architectural implementation
  Provide agent instructions       Govern agent-driven changes
  Detect documentation drift       Detect architecture drift

The last distinction is especially important.

A system can have perfectly synchronised documentation and still have a
badly designed architecture.

D4 should ultimately help prevent that.

### Three levels of ambition

-   **Level 1 --- Documentation generator:** Useful, but competes with
    established products.
-   **Level 2 --- Architecture governance framework:** Much more
    compelling. Traceability, linting, and CI capabilities become
    valuable.
-   **Level 3 --- AI-driven architecture assurance:** Potentially the
    most interesting opportunity. D4 could become a meaningful part of
    modern software engineering infrastructure.

**Recommendation:** Concentrate development on levels 2 and 3.

------------------------------------------------------------------------

## 6. Adoption recommendation

  -----------------------------------------------------------------------
  Environment                         Recommendation
  ----------------------------------- -----------------------------------
  Small software project              Pilot

  AI-assisted development project     Strong pilot candidate

  Microservices environment           Pilot after addressing
                                      cross-repository modelling

  Large enterprise                    Wait for implementation conformance
                                      and interoperability evidence

  Existing Structurizr environment    Evaluate D4 as a complementary
                                      governance layer
  -----------------------------------------------------------------------

I would not recommend replacing an established architecture toolchain
with D4 yet.

### What would establish production readiness?

Five things should be demonstrated:

1.  **Reproducibility:** Identical inputs always generate identical
    outputs.
2.  **Conformance:** All normative specification requirements pass
    automated tests.
3.  **Scalability:** A realistic architecture containing hundreds or
    thousands of entities performs acceptably.
4.  **Interoperability:** Models can move between D4 and established
    architecture tools without losing important information.
5.  **Real-world drift detection:** Deliberately introduce architectural
    changes into a working application and demonstrate that D4 detects
    them.

------------------------------------------------------------------------

## 7. Final verdict

**D4 is addressing a real problem, and the approach is worthwhile.**

However, I would distinguish three levels of ambition:

-   As a documentation generator, D4 is useful but competes with
    established products.
-   As an architecture governance framework, it becomes much more
    compelling.
-   As an AI-driven architecture assurance system, it has the potential
    to become a meaningful part of modern software engineering
    infrastructure.

### Would I adopt it?

I would pilot it in an AI-assisted development project, but I would not
yet make it the authoritative architecture platform for a large
enterprise.

The decision should depend on implementation conformance, operational
friction, cross-repository support, and evidence that it detects real
architecture drift.

### Strategic recommendation

If advising the creator of D4, I would make one strategic change:

> Stop positioning D4 primarily as a diagram-driven documentation
> system. Position it as an architecture assurance framework for
> AI-assisted software engineering.

The diagrams are the visual interface. The YAML is the model. The
compiler is the transformation engine. The linter is the enforcement
mechanism.

But the real product value is ensuring that the architecture developers
intend to build is the architecture that actually gets built.

That is a considerably more ambitious and potentially more defensible
proposition.

------------------------------------------------------------------------

## 8. Suggested next step: source-code audit

The next piece of work should be a detailed source-code audit of the
actual repository against its v1.0 specification.

The audit should cover:

-   Compiler implementation and specification conformance.
-   JSON Schema completeness and correctness.
-   Linter rules and negative test cases.
-   Annotation discovery and source-code scanning.
-   Hash-based drift detection.
-   Deterministic output generation.
-   CI workflow behaviour and failure handling.
-   Test coverage and edge cases.
-   Performance on larger architecture models.
-   Security and dependency risks.
-   AI-agent workflow reliability.

The outcome should be a traceable assessment that identifies each
requirement, its implementation location, the tests proving it, and any
gaps.

**This would establish whether the implementation lives up to the
architectural ambition, rather than just whether the design looks good
on paper.**

------------------------------------------------------------------------

## Sources and further reading

-   [D4 repository and README](https://github.com/PaulKirwan/d4-docs)
-   [Structurizr](https://structurizr.com/)
-   [Structurizr DSL documentation](https://docs.structurizr.com/dsl)
-   [LikeC4](https://likec4.dev/)
-   [LikeC4 GitHub repository](https://github.com/likec4/likec4)
-   [Backstage](https://backstage.io/)
-   [Backstage software
    catalog](https://backstage.io/docs/features/software-catalog/)

## Review limitations

This review is based on the repository documentation and described
specification, compiler, linter contracts, agent skill, and reference
example. The complete repository test suite has not been executed, and
every implementation path has not been independently verified.

The scores are qualitative judgements, not measured benchmarks.
Competitor capabilities and feature depth should also be checked against
the versions in use when making an adoption decision.
