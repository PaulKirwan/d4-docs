# Decomposable Diagram-Driven Documentation (D4) Specification

**Status:** Definitive — v2.15.0
**Date:** 2026-12-05
**Owner:** Architecture
**Last reviewed:** 2026-12-13
**Supersedes:** former root-level project documents and historical review plans (see §7)
**Changelog:** see §10

**Related documents:**
[Documentation index](README.md) ·
[Compiler contract](compiler.md) ·
[Linter contract](linter.md) ·
[Tooling reference](tooling.md) ·
[Implementation plan](internal/plan-v1.md) ·
[Tasks](internal/tasks-v1.md) ·
[Decision log](internal/decisions.md) ·
[Migration notes](internal/migration.md)

---

## 1. Purpose and Scope

Decomposable Diagram-Driven Documentation (D4) is a tool-agnostic,
documentation-as-code method. A YAML **sidecar** is the single source of truth for
system topology, boundaries, lifecycle, and traceability. Diagrams and work
breakdowns are **compiled views** of that model. Every rendered node and
relationship carries a deterministic traceability ID that links architecture,
planning tickets, and source code.

### 1.1 v1.0 support statement

| Target | Status | Artifact |
| :--- | :--- | :--- |
| Mermaid.js | **Supported** | `.mmd` |
| Draw.io / mxGraph | **Supported** | uncompressed `.drawio` XML |
| PlantUML C4 | **Supported** | `.puml` |
| Structurizr DSL | **Supported** | `.dsl` |
| Markdown page | **Supported** | `.md` with embedded Mermaid |
| Architecture index | **Supported** | `.md` landing page |

Structurizr is supported through the built-in Adapter D; Markdown pages and
architecture indexes are supported through Adapters E/F. The accepted
`render_targets.format` values are `structurizr`, `markdown`, and
`architecture-index`.

> **Artifact status:** this directory contains the v1.0 specification, workflow
> templates, implementation contracts, and planning records. The JSON Schema,
> compiler, and v1.0 linter are contracts to implement. A pre-v1.0 linter script is
> retained at the repository root as a starting point; it is not v1.0-conformant.

### 1.2 Normative language

`MUST`, `MUST NOT`, `SHOULD`, `SHOULD NOT`, and `MAY` are used as defined in
RFC 2119. The spec is normative. The compiler and linter contracts in §9 are
normative for their tools. The tooling catalog in §9.3 and the templates are
advisory.

### 1.3 Document precedence

1. This specification, including the tool contracts in §9.
2. The templates, as workflow aids.

The former root-level D4 documents and historical remediation plans were
removed. If a template conflicts with this spec, the spec wins and the template is
defective until corrected.

---

## 2. Core Model

### 2.1 The sidecar

Every bounded context is described by one `.arch.yaml` sidecar. A repository MAY
contain several sidecars. A sidecar is authoritative; generated diagrams are build
products and MUST NOT be hand-edited.

```yaml
schema_version: "1.0"
system:
  id: SYS-PAY
  name: "Payment Processing Platform"
  # render_targets, containers, externals, persons, relationships...
```

Cross-sidecar relationships are **out of scope for v1.0**. A relationship
`source` or `target` MUST resolve inside the same sidecar.

### 2.2 Entity kinds

| Kind | YAML location | ID form | Purpose |
| :--- | :--- | :--- | :--- |
| System | `system` | `SYS-<NAME>` | Root boundary and context |
| Container | `system.containers[]` | `SYS-<NAME>.CNT-<NAME>` | Deployable/runnable unit |
| Component | `system.containers[].components[]` | `SYS-<NAME>.CNT-<NAME>.CMP-<NAME>` | Module/service inside a container |
| External | `system.externals[]` | `EXT-<NAME>` | System outside the trust boundary |
| Person | `system.persons[]` | `PER-<NAME>` | Human actor |
| Relationship | `system.relationships[]` | `REL-<SRC>-<TGT>-<NN>` | Directed interaction |

`SYS-*` is a boundary and **MUST NOT** be used as a relationship endpoint.
Relationships connect `CNT`, `CMP`, `EXT`, or `PER` entities.

### 2.3 ID taxonomy

#### 2.3.1 Node IDs

| ID | Pattern | Example |
| :--- | :--- | :--- |
| System | `SYS-[A-Z0-9]+(-[A-Z0-9]+)*` | `SYS-PAY` |
| Container | `SYS-[A-Z0-9-]+\.CNT-[A-Z0-9-]+` | `SYS-PAY.CNT-API` |
| Component | `SYS-[A-Z0-9-]+\.CNT-[A-Z0-9-]+\.CMP-[A-Z0-9-]+` | `SYS-PAY.CNT-API.CMP-ROUTER` |
| External | `EXT-[A-Z0-9]+(-[A-Z0-9]+)*` | `EXT-STRIPE` |
| Person | `PER-[A-Z0-9]+(-[A-Z0-9]+)*` | `PER-OPERATOR` |

Names are uppercase ASCII letters, digits, and hyphens. A name MUST NOT start or
end with a hyphen and MUST NOT contain two consecutive hyphens.

#### 2.3.2 Relationship IDs

`REL-<SRC>-<TGT>-<NN>` where:

- `<SRC>` and `<TGT>` are endpoint abbreviations, uppercased.
- For `CNT-*`, the abbreviation is the container name: `CNT-API` → `API`.
- For `CMP-*`, the abbreviation is the **containing container name**, not the
  component name: `SYS-PAY.CNT-API.CMP-ROUTER` → `API`. This matches the v1.0
  examples and keeps IDs readable.
- For `EXT-*`, the abbreviation is the external name: `EXT-STRIPE` → `STRIPE`.
- For `PER-*`, the abbreviation is the person name: `PER-OPERATOR` → `OPERATOR`.
- `<NN>` is a zero-padded two-digit sequence (`01`–`99`) scoped to the ordered
  pair of abbreviations. Sequence increments for every relationship with that
  pair, including relationships from different components of the same container.
- A relationship between two components of the same container therefore uses an
  `API-API` pair and a sequence, e.g. `REL-API-API-01`. Such an ID is valid in
  the sidecar; it is not rendered as a self-edge at L2 (see §3.3).

Examples:

```text
REL-API-LEDGER-01   source CMP-ROUTER (container API) → CNT-LEDGER
REL-API-STRIPE-01   source CMP-ROUTER (container API) → EXT-STRIPE
REL-API-EVENTS-01   source CNT-API → CNT-EVENTS
REL-OPERATOR-API-01 source PER-OPERATOR → CNT-API
```

#### 2.3.3 Uniqueness and reuse

- All node IDs MUST be unique across every sidecar linted in one run.
- All relationship IDs MUST be unique across every sidecar linted in one run.
  Because the v1.0 grammar has no system segment, teams MUST choose endpoint
  abbreviations that do not collide across sidecars. The linter reports a
  duplicate-ID error with the colliding sidecars.
- An ID MUST NOT be reused after deletion or deprecation. Deprecate the entity
  and keep its ID reserved.

### 2.4 Lifecycle status

`status` applies to **containers, components, and relationships only**. `SYS`,
`EXT`, and `PER` entities do not carry status in v1.0.

Allowed values: `planned`, `active` (default when omitted), `deprecated`.

| Status | Diagram | Code annotation | Orphan check | Ticket generation |
| :--- | :--- | :--- | :--- | :--- |
| `planned` | Rendered; name suffixed `(planned)` | Not required | Exempt | Yes, if `plan_refs` is empty |
| `active` | Rendered normally | Required | Required | Yes, if `plan_refs` is empty; an empty list also emits an advisory |
| `deprecated` | Rendered muted and dashed; name suffixed `(deprecated)` | Not required | Exempt | No |

A `deprecated` relationship is still rendered in every view where its endpoints
are rendered. Removing it from the sidecar is the only way to remove it from
diagrams. Parent status does not cascade; each entity's status is local.

### 2.5 Type system and visual class

Every container, component, external, and person MUST declare a `type` from the
allowed values below. Unknown types are schema errors.

| Entity kind | Allowed `type` values | Visual class |
| :--- | :--- | :--- |
| Container | `service`, `gateway`, `ui`, `database`, `queue`, `cache` | Container, datastore, queue, or cache |
| Component | `service`, `module`, `job`, `library`, `gateway` | Component |
| External | `external_saas`, `external_system` | External system |
| Person | `internal_person`, `external_person` | Person |

Entity kind determines the visual class; `gateway` is a container type when used
on a container and a component type when used on a component. The palette and
shapes are defined in §4.1.

### 2.6 Relationships

A relationship declares:

- `id` — `REL-*` as defined in §2.3.2.
- `source`, `target` — resolvable `CNT`, `CMP`, `EXT`, or `PER` IDs in the same
  sidecar. `source` and `target` MUST NOT be equal; self-edges are not allowed.
- `label` — short action, e.g. `Execute charge`. Relationships carry `label`,
  not `name`.
- `protocol` — optional, e.g. `HTTPS / JSON`.
- `sync` — boolean, default `true`. `false` means asynchronous.
- `data_classification` — optional string. Recommended values:
  `public`, `internal`, `confidential`, `restricted`; categories may follow a
  colon, e.g. `restricted: PII, Financial`.
- `resilience` — optional string, e.g. `Circuit Breaker + Exponential Backoff`.
- `status` — `planned`, `active`, or `deprecated` per §2.4.
- `plan_refs` — optional array of ticket IDs.

### 2.7 Render targets

`render_targets` is optional and lives in `.arch.yaml` in v1.0. Each target
declares:

| Field | Required | Allowed values |
| :--- | :--- | :--- |
| `format` | yes | `mermaid`, `drawio`, `plantuml`, `structurizr`, `markdown`, `architecture-index` |
| `output` | yes | path relative to the sidecar's directory; unique within the sidecar. v1.1 also allows a `{docs}/` prefix resolved through `docs_dir` in `d4.config.yaml`. |
| `zoom_level` | yes | `1`, `2`, `3` |
| `focus` | level 3 only | `CNT-*` ID in this sidecar |

`focus` MUST be present for `zoom_level: 3` and MUST be absent for levels 1 and
2. A target without a declared level is invalid.

### 2.8 Field reference

#### Top level

| Field | Required | Type | Notes |
| :--- | :--- | :--- | :--- |
| `schema_version` | yes | string | `1.0`; major mismatch fails |
| `system` | yes | object | Root system |

#### System

| Field | Required | Type | Notes |
| :--- | :--- | :--- | :--- |
| `id` | yes | `SYS-*` | Root ID |
| `name` | yes | string | Human-readable |
| `description` | no | string | Purpose |
| `owner` | no | string | Owning team |
| `standards` | no | string[] | Compliance tags |
| `render_targets` | no | object[] | §2.7 |
| `containers` | no | object[] | May be empty for context-only models |
| `externals` | no | object[] | External systems |
| `persons` | no | object[] | Human actors |
| `relationships` | no | object[] | Directed interactions |

#### Container

| Field | Required | Type | Notes |
| :--- | :--- | :--- | :--- |
| `id` | yes | `SYS-*.CNT-*` | Unique |
| `name` | yes | string | Human-readable |
| `description` | no | string | Purpose |
| `type` | yes | enum | §2.5 |
| `tech_stack` | no | string[] | Languages, frameworks, stores |
| `owner` | no | string | Owning team |
| `status` | no | enum | §2.4; default `active` |
| `standards` | no | string[] | Compliance tags |
| `plan_refs` | no | string[] | Ticket IDs |
| `code_refs` | no | string[] | Repo-relative paths |
| `components` | no | object[] | Nested components |

#### Component

| Field | Required | Type | Notes |
| :--- | :--- | :--- | :--- |
| `id` | yes | `SYS-*.CNT-*.CMP-*` | Unique |
| `name` | yes | string | Human-readable |
| `description` | no | string | Behaviour |
| `type` | yes | enum | §2.5 |
| `tech_stack` | no | string[] | Languages, frameworks |
| `owner` | no | string | Owning team |
| `status` | no | enum | §2.4; default `active` |
| `standards` | no | string[] | Compliance tags |
| `plan_refs` | no | string[] | Ticket IDs |
| `code_refs` | no | string[] | Repo-relative paths |

#### External

| Field | Required | Type | Notes |
| :--- | :--- | :--- | :--- |
| `id` | yes | `EXT-*` | Unique |
| `name` | yes | string | Human-readable |
| `description` | no | string | Purpose |
| `type` | yes | enum | `external_saas`, `external_system` |
| `sla` | no | string | Service level |
| `owner` | no | string | Owning team or vendor |
| `standards` | no | string[] | Compliance tags |
| `plan_refs` | no | string[] | Ticket IDs |

#### Person

| Field | Required | Type | Notes |
| :--- | :--- | :--- | :--- |
| `id` | yes | `PER-*` | Unique |
| `name` | yes | string | Human-readable |
| `description` | no | string | Role |
| `type` | yes | enum | `internal_person`, `external_person` |
| `owner` | no | string | Owning team |
| `standards` | no | string[] | Compliance tags |
| `plan_refs` | no | string[] | Ticket IDs |

#### Relationship

| Field | Required | Type | Notes |
| :--- | :--- | :--- | :--- |
| `id` | yes | `REL-*` | Unique across the lint run |
| `source` | yes | node ID | Resolves in the same sidecar |
| `target` | yes | node ID | Resolves in the same sidecar |
| `label` | yes | string | Action; not `name` |
| `description` | no | string | Longer explanation |
| `protocol` | no | string | Wire protocol / transport |
| `sync` | no | boolean | Default `true` |
| `data_classification` | no | string | Recommended values in §2.6 |
| `resilience` | no | string | Retry/circuit-breaker policy |
| `status` | no | enum | §2.4; default `active` |
| `plan_refs` | no | string[] | Ticket IDs |

`standards` is optional everywhere. When a container, component, external, or
person has no `standards`, the standards line of the node label is omitted; an
empty tag MUST NOT be rendered.

### 2.9 Reference sidecar

```yaml
schema_version: "1.0"
system:
  id: SYS-PAY
  name: "Payment Processing Platform"
  description: "Handles merchant settlements, ledger accounting, and gateway routing."
  owner: "team-payments"
  standards:
    - "PCI-DSS v4.0"
    - "ISO-20022"

  render_targets:
    - format: "mermaid"
      output: "docs/architecture-L1.mmd"
      zoom_level: 1
    - format: "mermaid"
      output: "docs/architecture-L2.mmd"
      zoom_level: 2
    - format: "mermaid"
      output: "docs/architecture-L3-api.mmd"
      zoom_level: 3
      focus: "SYS-PAY.CNT-API"
    - format: "drawio"
      output: "docs/architecture-L2.drawio"
      zoom_level: 2
    - format: "plantuml"
      output: "docs/architecture-L2.puml"
      zoom_level: 2

  containers:
    - id: SYS-PAY.CNT-API
      name: "Payment Gateway API"
      type: "service"
      tech_stack: ["Go", "gRPC", "REST"]
      owner: "team-checkout"
      standards: ["PCI-DSS v4.0"]
      components:
        - id: SYS-PAY.CNT-API.CMP-ROUTER
          name: "Smart Payment Router"
          description: "Selects the optimal PSP based on currency and fee tier."
          type: "service"
          tech_stack: ["Go"]
          standards: ["PCI-DSS v4.0"]
          code_refs: ["src/router/engine.go"]
          plan_refs: ["PROJ-1042"]
        - id: SYS-PAY.CNT-API.CMP-WEBHOOK
          name: "Webhook Receiver"
          description: "Receives asynchronous PSP callbacks."
          type: "service"
          tech_stack: ["Go"]
          status: "planned"
        - id: SYS-PAY.CNT-API.CMP-LEGACY
          name: "Legacy PSP Adapter"
          description: "Retained for historical settlement replay."
          type: "module"
          tech_stack: ["Go"]
          status: "deprecated"

    - id: SYS-PAY.CNT-LEDGER
      name: "Double-Entry Ledger"
      type: "database"
      tech_stack: ["PostgreSQL 16"]
      standards: ["ACID", "SOC2"]

    - id: SYS-PAY.CNT-EVENTS
      name: "Payment Event Bus"
      type: "queue"
      tech_stack: ["Kafka"]

    - id: SYS-PAY.CNT-CACHE
      name: "Payment Cache"
      type: "cache"
      tech_stack: ["Redis"]

  externals:
    - id: EXT-STRIPE
      name: "Stripe Payment Gateway"
      type: "external_saas"
      sla: "99.99%"
      standards: ["PCI-DSS Level 1"]

  persons:
    - id: PER-OPERATOR
      name: "Merchant Operations Staff"
      type: "external_person"

  relationships:
    - id: REL-API-LEDGER-01
      source: SYS-PAY.CNT-API.CMP-ROUTER
      target: SYS-PAY.CNT-LEDGER
      label: "Record pending authorization"
      protocol: "SQL / TLS 1.3"
      sync: true
      data_classification: "restricted: PII, Financial"

    - id: REL-API-STRIPE-01
      source: SYS-PAY.CNT-API.CMP-ROUTER
      target: EXT-STRIPE
      label: "Execute charge"
      protocol: "HTTPS / JSON"
      sync: true
      data_classification: "restricted: PII, Financial"
      resilience: "Circuit Breaker + Exponential Backoff"

    - id: REL-API-EVENTS-01
      source: SYS-PAY.CNT-API.CMP-ROUTER
      target: SYS-PAY.CNT-EVENTS
      label: "Publish payment authorized"
      protocol: "Kafka"
      sync: false
      data_classification: "restricted: PII"

    - id: REL-API-CACHE-01
      source: SYS-PAY.CNT-API
      target: SYS-PAY.CNT-CACHE
      label: "Read idempotency key"
      protocol: "Redis / TLS"
      sync: true

    - id: REL-OPERATOR-API-01
      source: PER-OPERATOR
      target: SYS-PAY.CNT-API
      label: "Review payment exceptions"
      protocol: "HTTPS"
      sync: true
```

### 2.10 Schema and validation

The canonical schema is `schema/d4-arch.schema.json`, JSON Schema draft
2020-12. It MUST enforce:

- required fields and types;
- `additionalProperties: false` for known objects;
- enums for `type`, `status`, `format`, and `zoom_level`;
- ID patterns from §2.3;
- conditional `focus` rules from §2.7;
- unique `render_targets.output` values within a sidecar.

The compiler and linter MUST additionally enforce cross-field rules that JSON
Schema cannot express: unique IDs across the lint run, resolvable
`source`/`target`, no self-edges, status applicability, and same-sidecar
relationships. A duplicated ID, unknown field, unresolved endpoint, self-edge, or
schema-major mismatch is an error, not a warning.

`schema_version` follows `MAJOR.MINOR`. A major mismatch MUST fail. A minor
mismatch SHOULD warn and continue. `1.0` is frozen for the v1.0 release.

---

## 3. Zoom-Level Semantics

### 3.1 Common rules

Diagrams are deterministic views of one sidecar:

1. Validate the model and apply defaults (`status: active`, `sync: true`).
2. Select the level and optional focus.
3. Map each relationship endpoint to its rendered endpoint (§3.2–§3.4).
4. Drop edges whose rendered source equals rendered target.
5. Aggregate remaining edges by `(rendered_source, rendered_target, sync)`.
6. Include every constituent `REL-*` ID in the rendered edge label.
7. Sort nodes by ID, then edges by `(source, target, sync, sorted REL IDs)`.
8. Emit the target adapter output with the provenance header (§4.6).

All non-deprecated entities are rendered. Deprecated entities are rendered muted.
Filtering by status is not allowed in diagrams; the status is a visual modifier.

**Aggregated edge labels.** An edge label MUST contain every constituent
relationship ID inside brackets, comma-separated, followed by the merged action
and protocol:

```text
[REL-API-LEDGER-01, REL-API-EVENTS-01] Record pending authorization; Publish payment authorized (SQL / TLS 1.3; Kafka)
```

For a single relationship, the concise form is used:

```text
[REL-API-STRIPE-01] Execute charge (HTTPS / JSON)
```

An aggregated edge is `deprecated` only if every constituent is deprecated. It is
`planned` if at least one constituent is planned and none is active. Otherwise it
is `active`. This determines the muted/planned modifiers in §4.4.

### 3.2 Level 1 — System Context

**Nodes:**

- the `SYS-*` root rendered as one black-box node;
- every `EXT-*` that participates in at least one relationship whose mapped
  endpoint is the system root;
- every `PER-*` that participates in at least one relationship whose mapped
  endpoint is the system root or a rendered external.

**Edges:**

- map every `CNT-*` and `CMP-*` endpoint to the `SYS-*` root;
- keep `EXT-*` and `PER-*` endpoints;
- internal-to-internal relationships map to `SYS → SYS` and are dropped;
- external-to-external and person-to-external relationships are rendered as-is;
- aggregate duplicates as in §3.1.

An L1 diagram contains no `CNT-*` or `CMP-*` node IDs.

### 3.3 Level 2 — Container View

**Nodes:**

- the `SYS-*` boundary;
- every `CNT-*` in the sidecar;
- every `EXT-*` connected to a rendered container;
- every `PER-*` connected to a rendered container or a rendered external.

**Edges:**

- map every `CMP-*` endpoint to its containing `CNT-*`;
- keep `CNT-*`, `EXT-*`, and `PER-*` endpoints;
- relationships whose mapped source and target are the same container are
  dropped (container-internal edges are not shown at L2);
- aggregate duplicates as in §3.1.

An L2 diagram contains no `CMP-*` node IDs.

### 3.4 Level 3 — Component View

`focus` is required and MUST name a `CNT-*` in the sidecar.

**Nodes:**

- the focus container rendered as a boundary;
- every `CMP-*` inside the focus container;
- every sibling `CNT-*` that is directly connected to the focus container or one
  of its components, including a connection to a sibling component that promotes
  to that container; the sibling is rendered collapsed (no child components);
- every `EXT-*` and `PER-*` directly connected to the focus container or one of
  its components.

**Edges:**

- map a focus-container `CMP-*` endpoint to that component;
- map a non-focus `CMP-*` endpoint to its containing container (the sibling is
  rendered collapsed);
- keep focus `CNT-*`, `EXT-*`, and `PER-*` endpoints;
- only relationships with at least one endpoint in the focus container or its
  components are rendered; a non-focus component endpoint is promoted to its
  containing container;
- drop edges whose mapped source equals mapped target;
- aggregate duplicates as in §3.1.

An L3 diagram MUST NOT contain components of sibling containers.

### 3.5 Actor visibility

| Level | Persons rendered |
| :--- | :--- |
| L1 | Persons connected to the system root or a rendered external |
| L2 | Persons connected to a rendered container or a rendered external |
| L3 | Persons directly connected to the focus container or one of its components |

### 3.6 Node anatomy exceptions

| Element | Required label parts |
| :--- | :--- |
| System boundary | `[SYS-ID]` and name only |
| Container | Full four-part anatomy (§4.2) |
| Component | Full four-part anatomy |
| External | Full four-part anatomy; type is the stereotype |
| Person | `[PER-ID]`, name, `[Person: type]`; standards omitted unless declared |
| Edge | `[REL-IDs]`, optional `🔒`, action, optional protocol |

### 3.7 Worked example expected sets

Using §2.9:

| View | Expected node IDs | Expected relationship IDs |
| :--- | :--- | :--- |
| L1 | `SYS-PAY`, `EXT-STRIPE`, `PER-OPERATOR` | `REL-API-STRIPE-01`, `REL-OPERATOR-API-01` |
| L2 | `SYS-PAY`, `SYS-PAY.CNT-API`, `SYS-PAY.CNT-LEDGER`, `SYS-PAY.CNT-EVENTS`, `SYS-PAY.CNT-CACHE`, `EXT-STRIPE`, `PER-OPERATOR` | `REL-API-LEDGER-01`, `REL-API-STRIPE-01`, `REL-API-EVENTS-01`, `REL-API-CACHE-01`, `REL-OPERATOR-API-01` |
| L3 (`SYS-PAY.CNT-API`) | `SYS-PAY.CNT-API`, `SYS-PAY.CNT-API.CMP-ROUTER`, `SYS-PAY.CNT-API.CMP-WEBHOOK`, `SYS-PAY.CNT-API.CMP-LEGACY`, `SYS-PAY.CNT-LEDGER`, `SYS-PAY.CNT-EVENTS`, `SYS-PAY.CNT-CACHE`, `EXT-STRIPE`, `PER-OPERATOR` | `REL-API-LEDGER-01`, `REL-API-STRIPE-01`, `REL-API-EVENTS-01`, `REL-API-CACHE-01`, `REL-OPERATOR-API-01` |

At L1, the internal ledger, event, and cache flows aggregate to `SYS → SYS` and
are dropped. At L2, `REL-API-EVENTS-01` remains an asynchronous API → EVENTS edge.
At L3, the focus boundary contains the three API components; the ledger, events,
and cache containers are collapsed siblings; the planned and deprecated components
are still present.

---

## 4. Visual Contract

### 4.1 Palette

| Visual class | Border | Fill | Stroke | Text | Shape |
| :--- | :--- | :--- | :--- | :--- | :--- |
| System boundary | dashed `4 4` | `#F8FAFC` | `#94A3B8` | `#1E293B` | rounded boundary |
| Container | solid `1.5` | `#EFF6FF` | `#60A5FA` | `#1D4ED8` | rounded rectangle |
| Datastore | solid `1.5` | `#EEF2FF` | `#818CF8` | `#3730A3` | cylinder |
| Queue | solid `1.5` | `#FFF1F2` | `#FB7185` | `#BE123C` | queue/hexagon |
| Cache | solid `1.5` | `#F0FDFA` | `#2DD4BF` | `#0F766E` | cylinder |
| Component | solid `1.25` | `#F8FAFC` | `#38BDF8` | `#0369A1` | rounded rectangle |
| External system | solid `1.5` | `#E2E8F0` | `#94A3B8` | `#334155` | rounded rectangle |
| External person | solid `1.5` | `#FFFBEB` | `#FBBF24` | `#B45309` | person/actor |
| Internal person | solid `1.5` | `#EFF6FF` | `#60A5FA` | `#1D4ED8` | person/actor |
| Deprecated modifier | dashed `4 2` | `#F8FAFC` | `#CBD5E1` | `#64748B` | inherits shape |
| Cross-boundary edge | — | — | `#DC2626` | `#DC2626` | width `1.5`, lock `🔒` |
| Async edge | dashed | — | inherit | inherit | open arrowhead where supported |

The system-boundary fill is always `#F8FAFC`; “Transparent” is not a v1.0 value.
The default typography uses the sans-serif stack
`Inter, Segoe UI, Roboto, Helvetica Neue, Arial, sans-serif`, and the default
canvas is `#F8FAFC`. The default external fill is `#E2E8F0`, distinct from the
component and boundary fills for monochrome/print clarity.
`palette.cross_boundary.width` is applied by every diagram adapter: Mermaid
stroke-width, Draw.io `strokeWidth`, PlantUML `AddRelTag $lineThickness`, and
Structurizr relationship thickness (rounded to the nearest positive integer).
A vendored [`themes/classic.yaml`](../themes/classic.yaml) reproduces the
pre-v2.1 default look for projects that prefer it.

### 4.2 Node anatomy

Every container, component, external, and person label has four vertical parts:

1. **ID badge:** `<code>[TRACEABILITY-ID]</code>`
2. **Title:** `**Human-readable name**`; append ` (planned)` or ` (deprecated)`
   for lifecycle status.
3. **Stereotype:** `*[Kind: type; tech_stack]*`; omit `; tech_stack` when empty.
4. **Standards:** `🏷️ Standards: tag1, tag2`; omit the entire line when no
   standards are declared.

Examples:

```text
[SYS-PAY.CNT-API]
Payment Gateway API
[Container: service; Go, gRPC, REST]
🏷️ Standards: PCI-DSS v4.0
```

Boundaries use `[SYS-ID] Name` and no stereotype/standards. Persons use
`[PER-ID] Name` and `[Person: internal_person|external_person]`.

### 4.3 Edges

- `sync: true` → solid line, filled arrowhead.
- `sync: false` → dashed line, open arrowhead where the target supports it.
  Mermaid uses `-.->`; Draw.io uses `dashed=1;endArrow=open;endFill=0`;
  PlantUML uses a dashed `Rel`.
- **Cross-boundary** means exactly one endpoint is `EXT-*` and the other is
  `CNT-*` or `CMP-*`. Such an edge MUST be red (`#DC2626`), width `2`, and carry
  a `🔒` in the label. A person-to-container edge is not an `EXT-*` boundary
  crossing.
- Edge labels follow §3.1: `[REL-ID(s)] [🔒] Action (Protocol)`.

### 4.4 Status styling

- `planned` nodes/edges use the normal palette and append ` (planned)` to the
  title/label.
- `active` nodes/edges use the normal palette with no suffix.
- `deprecated` nodes/edges use the deprecated modifier, dashed outline, and append
  ` (deprecated)`.
- An aggregated edge uses the status rule in §3.1.

### 4.5 Determinism

- Nodes sorted by ID (ASCII).
- Edges sorted by rendered source ID, rendered target ID, `sync` (`true` before
  `false`), then sorted constituent `REL-*` IDs.
- Style declarations emitted in a fixed order.
- UTF-8, LF line endings, one trailing newline.
- No timestamps, hostnames, absolute paths, or random IDs.
- Re-running the compiler on the same sidecar, target, level, and focus MUST
  produce byte-identical output.

### 4.6 Provenance header

Every generated artifact begins with a provenance header. Exact field order:

```text
d4-generated: model-sha256=<64-hex> sidecar-sha256=<64-hex> [theme-name=<name> theme-sha256=<64-hex>] schema_version=1.0 level=<1|2|3> focus=<CNT-ID|-> target=<mermaid|drawio|plantuml|structurizr|markdown|architecture-index> generator=d4-compiler/<semver>
```

`theme-name` and `theme-sha256` are v1.1 additions. They are present only when a
custom theme is active; the default theme omits them so v1.0 artifacts remain
valid. `theme-sha256` is the SHA-256 of the canonicalized resolved theme
(defaults merged with overrides); comments and file paths do not participate.

Header syntax by target:

| Target | Syntax | Position |
| :--- | :--- | :--- |
| Mermaid | `%% d4-generated: ...` | first line |
| PlantUML | `' d4-generated: ...` | first line |
| Structurizr | `// d4-generated: ...` | first line |
| Markdown | `<!-- d4-generated: ... -->` | first line |
| Architecture index | `<!-- d4-generated: ... -->` | first line |
| Draw.io | `<!-- d4-generated: ... -->` | first child of `<mxfile>` |

Hash input rules:

- Parse YAML with duplicate-key detection; apply defaults; validate the schema.
- Canonicalize with JSON: `sort_keys=True`, `separators=(",", ":")`,
  `ensure_ascii=False`, UTF-8, no trailing newline.
- `sidecar-sha256` is the SHA-256 of the canonicalized full sidecar.
- `model-sha256` is the SHA-256 of the canonicalized **filtered model** for the
  requested target/level/focus: the rendered nodes, the aggregated edges with
  constituent REL IDs, and the render target. This is the drift authority.
- Comments, whitespace, and key order in the YAML do not affect either hash.
  Semantic changes do.
- The header itself is not part of either hash.
- The compiler MUST NOT include a compile timestamp or any other non-deterministic
  value in the header.

The linter recomputes `model-sha256`. If it differs, the artifact is stale. If the
header is missing or malformed, that is an error. `sidecar-sha256` is informational
and MAY be checked separately. Filesystem mtime is only a fallback warning.

---

## 5. Compilation and Traceability

### 5.1 Compiler

The reference compiler is the deterministic Python CLI `tools/d4_compile.py`.
The agent skill is an orchestration wrapper. The compiler contract is §9.1 and the
detailed implementation contract is [compiler.md](compiler.md).

### 5.2 Ticket generation

The compiler’s `tickets` mode emits Markdown work items from the sidecar:

| Entity | Ticket type | Title |
| :--- | :--- | :--- |
| `CNT-*` | Epic | `[<CNT-ID>] Implement <name>` |
| `CMP-*` | Story | `[<CMP-ID>] Implement <name>` |
| `REL-*` | Integration Task | `[<REL-ID>] Implement <label>` |

Each generated ticket also carries a stable local ID
`D4-T-<8 uppercase hex>` derived from the entity ID. Teams may use it in
`plan_refs` until the real tracker ID is filed.

Rules:

- Include `planned` and `active` entities whose `plan_refs` is empty.
- Skip `deprecated` entities.
- Skip entities with a non-empty `plan_refs`.
- Include description, standards, required code annotation, and required test
  annotation in each ticket body.
- Sort by entity type (`CNT`, `CMP`, `REL`), then ID.
- An active entity with empty `plan_refs` also produces an advisory in the linter;
  the ticket mode can be used to retrofit traceability.

### 5.3 Code annotations

| Format | Canonical | Also recognized when configured |
| :--- | :--- | :--- |
| Source comments | `@arch-id: <ID>`, `@arch-rel: <REL-ID>` | — |
| IaC tags | — | `ArchID = "<ID>"`, `arch_id = "<ID>"` |
| Test names | — | `Test_REL_<SRC>_<TGT>_<NN>_<Behaviour>` |

The test-name convention replaces hyphens with underscores:
`REL-API-STRIPE-01` → `Test_REL_API_STRIPE_01_...`. IaC and test-name recognition
apply only when the corresponding roots are configured (`--iac`, `--tests`).

### 5.4 Enforcement matrix

| Entity | Status | Diagram obligation | Code annotation | Orphan check | Ticket |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `SYS` | n/a | L1/L2 boundary | not required | n/a | no |
| `CNT` | `planned` | L2/L3 | not required | exempt | yes if empty |
| `CNT` | `active` | L2/L3 | required | required | yes if empty; empty also advisory |
| `CNT` | `deprecated` | L2/L3 muted | not required | exempt | no |
| `CMP` | `planned` | L3 | not required | exempt | yes if empty |
| `CMP` | `active` | L3 | required | required | yes if empty; empty also advisory |
| `CMP` | `deprecated` | L3 muted | not required | exempt | no |
| `EXT` | n/a | L1/L2/L3 if connected | not required | n/a | no |
| `PER` | n/a | L1/L2/L3 if connected | not required | n/a | no |
| `REL` | `planned` | rendered levels | not required | exempt | yes if empty |
| `REL` | `active` | rendered levels | required | required | yes if empty; empty also advisory |
| `REL` | `deprecated` | rendered levels muted | not required | exempt | no |

### 5.5 Diagram validation

For every `render_target`, the linter derives the expected node and relationship
ID sets from §3 and checks the artifact in both directions:

- every expected node ID appears in the artifact;
- every expected `REL-*` ID appears in the artifact;
- every node ID in the artifact is expected for that view;
- every `REL-*` ID in the artifact is expected for that view.

The linter reads labels, not aliases: node labels carry `[ID]`; edge labels carry
every constituent `[REL-*]`. Mermaid, PlantUML, Structurizr, Markdown, and architecture-index pages are parsed as text; Draw.io is
parsed as XML. Relationship IDs are aggregated into edge labels and are not
invented as new IDs.

### 5.6 Drift

Drift is content-based, not mtime-based. The linter recomputes `model-sha256` per
render target and compares it to the header. A missing/malformed header or a hash
mismatch fails. `sidecar-sha256` is checked when present. mtime may be reported as
a fallback warning only.

### 5.7 Boundary audit

A security boundary crossing is a relationship with exactly one `EXT-*` endpoint
and one `CNT-*`/`CMP-*` endpoint. The linter’s boundary audit:

- accepts a base ref or a changed-file list;
- reports changed cross-boundary `REL-*` IDs;
- can fail the run (`--fail-on-boundary`);
- can require a security label (`--security-label <label>`) in the PR metadata
  supplied by CI.

### 5.8 CI gate

The reference gate runs:

1. schema validation;
2. compiler determinism (compile twice, byte-compare);
3. golden-artifact comparison;
4. linter on the positive example;
5. every negative fixture, each failing for exactly one intended reason;
6. boundary audit against the PR diff.

---

## 6. Security and Supply Chain

- Never put secrets, credentials, or customer data in a sidecar. Use
  classifications and references, not values.
- Cross-boundary flows require security review. The `data_classification` and
  `resilience` fields are inputs to that review, not a substitute for it.
- External skills execute with the agent’s filesystem and shell privileges. They
  MUST be pinned to an immutable commit, vendored after review, and recorded with
  license and audit date. The canonical catalog is §9.3.
- Generated diagrams are build products. Review the sidecar and the generated
  text diff, never a hand-edited artifact.

---

## 7. Versioning and Migration

- Spec version: semantic version in this document.
- Schema version: `MAJOR.MINOR` in `schema_version`; major mismatch fails.
- v1.1 backlog: system-namespaced relationship IDs, cross-sidecar relationships,
  `d4.config.yaml`, advanced Structurizr views, three-way document split.
  The v1.1 root configuration and cross-sidecar registry are tool-level and do
  not change the sidecar schema; see
  [the linter contract](linter.md#31-v11-configuration) and
  [the registry contract](linter.md#32-v11-cross-sidecar-registry).
- Any incompatible model change bumps the schema major and requires a migration
  note beside the schema.
- The former root-level D4 documents and historical review plans were removed.
  This directory is the only canonical source; there is no parallel root-level
  specification. See [migration notes](internal/migration.md) for the mapping.

---

## 8. Conformance

A v1.0 implementation conforms only when:

- [ ] the spec and JSON Schema agree;
- [ ] the reference example validates and compiles deterministically;
- [ ] all four diagram adapters plus the Markdown and architecture-index targets
      emit the palette, anatomy, edges, and provenance header;
- [ ] the linter implements §5.3–§5.7, including EXT/PER known IDs, global ID
      uniqueness, zoom-aware checks, content-hash drift, and boundary audit;
- [ ] the positive example passes the full gate;
- [ ] each negative fixture fails for exactly one intended reason;
- [ ] Structurizr is consistently marked Supported and has a golden fixture;
- [ ] the catalog entries carry license, pin, and audit metadata.

The current requirement → implementation → test mapping and the remaining
release gaps are recorded in the
[v1.0 conformance audit](internal/audit-v1.md). That audit is advisory evidence;
the normative requirements remain the sections above.

---

## 9. Tool Contracts

### 9.1 Compiler

The compiler is `tools/d4_compile.py`, a deterministic Python CLI. The agent
skill orchestrates it and MUST NOT hand-write diagram syntax that the CLI does not
generate. See the detailed [compiler contract](compiler.md).

```bash
python3 tools/d4_compile.py render \
  --arch path/to/system.arch.yaml \
  --target mermaid|drawio|plantuml|structurizr|markdown|architecture-index \
  --level 1|2|3 \
  [--focus SYS-...CNT-...] \
  --out path/to/artifact \
  [--config path/to/d4.config.yaml] \
  [--theme path/to/d4.theme.yaml] \
  [--json]

python3 tools/d4_compile.py tickets \
  --arch path/to/system.arch.yaml \
  --out path/to/tickets.md \
  [--json]
```

- `--focus` is required for level 3 and rejected for levels 1 and 2.
- Exit codes: `0` success, `2` validation/usage, `3` unsupported target/level,
  `4` I/O.
- The compiler validates the schema, applies defaults, resolves references,
  enforces ID rules, and filters/promotes/aggregates per §3.
- Nodes are sorted by ID; edges by source, target, `sync`, then constituent IDs.
  Output is UTF-8/LF with one trailing newline, no timestamps, and byte-identical
  across runs.
- Every artifact carries the §4.6 provenance header.

Adapter contract:

| Target | Required behavior |
| :--- | :--- |
| Mermaid | `flowchart TD`; fixed `classDef` order; HTML labels; sanitized stable aliases; `-->` sync, `-.->` async; computed `linkStyle` indices for red cross-boundary edges; Mermaid 10.9+ |
| Draw.io | Uncompressed `<mxfile>` XML; no timestamp; stable cell IDs; parent/child boundaries; deterministic grid; exact palette/component/actor/queue/cache styles; `umlActor` glyphs render at a fixed draw.io-native size with the label in a companion `l-<id>` text cell sized to the label band (never stretched, never overflowing the slot); `endArrow=block` sync, `dashed=1;endArrow=open;endFill=0` async; red cross-boundary; Draw.io 24.0+ |
| PlantUML | C4 includes; `AddElementTag`/`AddRelTag` palette with cross-boundary `$lineThickness` from the theme; `System_Boundary`, `Container_Boundary`, `Component`, `Container`, `System_Ext`, `Person`/`Person_Ext`; async/cross-boundary/deprecated tags; C4-PlantUML 2.10+ |
| Structurizr | DSL workspace with `model`/`views`; C4 `softwareSystem`/`container`/`component`/`person`; L1 `systemContext`, L2 `container`, L3 `component`; D4 tags and styles; `//` provenance header; Structurizr CLI v2026.09.19+ |
| Markdown | Human-readable page with overview counts, fenced Mermaid view, node/relationship tables, boundary crossings, provenance header, and sidecar/raw links |
| Architecture index | Landing page with the L1 Mermaid view, provenance header, sidecar link, and links to every declared view/target; `zoom_level` 1 only |

Ticket mode follows §5.2. It skips deprecated entities and entities with
non-empty `plan_refs`.

### 9.2 Linter

The linter is the CI gate. See the detailed [linter contract](linter.md):

```bash
python3 d4_linter.py \
  --arch path/to/system.arch.yaml [--arch ...] \
  --src path/to/src [--src ...] \
  [--tests path/to/tests ...] \
  [--iac path/to/iac ...] \
  [--config path/to/d4.config.yaml] \
  [--theme path/to/d4.theme.yaml] \
  [--registry path/to/d4.registry.yaml] \
  [--schema schema/d4-arch.schema.json] \
  [--base-ref origin/main] \
  [--changed-files changed.txt] \
  [--fail-on-boundary] \
  [--security-label security-reviewed] \
  [--json]
```

- All sidecars share one node registry; duplicate node IDs fail. Relationship
  identity is `(system.id, REL-ID)`, so the same short `REL-*` may appear in
  different systems. Relationships resolve within their own sidecar or, when a
  v1.1 registry is supplied, through a registered target system.
- Validation order: schema → global IDs → referential integrity → status →
  annotations → orphan/ghost → diagrams → drift → boundary audit.
- `planned` and `deprecated` are exempt from orphan checks; `active` `CNT`, `CMP`,
  and `REL` require annotations. `SYS`, `EXT`, and `PER` never require them.
- `EXT-*` and `PER-*` are known IDs; annotating them is not a ghost.
- Diagram checks derive expected sets from `render_targets` and §3; they check
  nodes and constituent `REL-*` IDs in both directions. No filename heuristics.
- Drift recomputes `model-sha256`; `sidecar-sha256` is informational. mtime is a
  fallback warning only.
- Boundary audit accepts a base ref or changed-file list and can fail or require a
  security label.
- Exit codes: `0` pass, `1` lint failure, `2` usage/configuration error.
- The pre-v1.0 linter script is retained at the repository root; it is not
  v1.0-conformant, and this section is the contract to implement.

### 9.3 Tooling catalog

Canonical roles and audited pins (GitHub metadata verified 2026-12-05). See the
full [tooling reference](tooling.md):

| Role | Skill | Pin | License | Risk |
| :--- | :--- | :--- | :--- | :--- |
| D4 core | `d4-architect-compiler` (internal) | repo `v2.1.0` | repository license | internal |
| Mermaid authoring | `softaworks/agent-toolkit` (`mermaid-diagrams`) | `3027f20f3181758385a1bb8c022d4041dfb4de84` | MIT | low |
| Mermaid rendering | `imxv/Pretty-mermaid-skills` (`pretty-mermaid`) | `e234ab73c2992f03c36db04fd55ebb90abca9c45` | MIT | low–medium |
| Draw.io | `Agents365-ai/drawio-skill` | `6901378` (v3.5.0) | MIT | medium |
| PlantUML/C4 | `jovd83/plantuml-skill` | `a143378b189f5b3042a9dab7319e0f332bde309a` | MIT | high (0 stars; vendor) |
| Brownfield bootstrap | `lmammino/c4-codebase-architecture-skill` | `41b9e00f33d71a0a60ac5fb79ea83bc69e6dbe61` | MIT | low–medium |

`softaworks` authors Mermaid text; `imxv` renders it. `hoodini/ai-agents-skills`
is **not approved**: no declared license, duplicate `mermaid-diagrams` name, broad
installer pattern. Any external skill MUST be pinned, vendored, license-checked,
and audited before use. Re-audit on update and record the new pin/date together.

### 9.4 Governed intent artifacts

D4 v1.4 adds three separately versioned artifacts. They reference stable D4
identities but do not extend the `.arch.yaml` sidecar; the sidecar schema
remains `1.0`.

| Artifact | File | Version key | Contract |
| :--- | :--- | :--- | :--- |
| Engineering Work Package | `*.ewp.yaml` | `ewp_version: "1.0"` | [`ewp.md`](ewp.md) |
| Contract references | `d4.contracts.yaml` | `contracts_version: "1.0"` | [`contracts.md`](contracts.md) |
| Evidence records | `*.evidence.yaml` | `evidence_version: "1.0"` | [`evidence.md`](evidence.md) |

**Engineering Work Packages** express a bounded change: intent, architecture
references, constraints, contract references, tasks, acceptance criteria,
evidence requirements, and declarative permissions. Lifecycle states are
`draft`, `approved`, `in-progress`, `completed`, and `rejected`. Approved or
later packages require architecture references, acceptance criteria, and
evidence requirements. Permissions are declarative in v1.4; use
`permissions.enforcement: declarative` to make that explicit. Enforcement is
v1.6.

**Contract references** are a standard-neutral index. A reference declares an
ID, kind (`openapi`, `asyncapi`, `json-schema`, `odcs`, `protobuf`, `other`), a
local path or external URI, a version, an owner, and optional `applies_to`
architecture IDs. v1.4 validates existence, identity, ownership, and references;
it does not parse contract contents or assess compatibility.

**Evidence records** capture a validation result: subject, command, result,
provenance (`tool`, `tool_version`, `generated_at`, optional hashes), and
artifacts. Local artifact `path` values resolve relative to the evidence file.
v1.4 validates records and local artifact hashes; the `d4 evidence record`
helper fills the timestamp, sidecar hash, relative paths, and hashes. v1.4 does
not scan source or generate evidence.

The governed-intent validators use the `D4-G*` diagnostic namespace:

| Range | Validator |
| :--- | :--- |
| `D4-G000` | Shared YAML, schema, or architecture-sidecar load error |
| `D4-G001`–`D4-G009` | EWP |
| `D4-G010`–`D4-G019` | Contract references |
| `D4-G020`–`D4-G029` | Evidence |
| `D4-G030`–`D4-G039` | Semantic diff |
| `D4-G040`–`D4-G049` | Registry verification |

`d4 diff` and `d4 registry verify` are deterministic tools, not artifacts. Diff
exit codes are `0` (no change), `1` (change), and `2` (error). Registry verify
exit codes are `0` (pass), `1` (findings), and `2` (load error).

v1.4 deliberately did not scan source code, parse contracts, or enforce agent
permissions. v1.5 adds the scan, contract content/compatibility, and assurance
layers; permission enforcement remains v1.6.

### 9.5 Verification and assurance (v1.5)

**Annotation-aware scan.** `d4 evidence scan` (also `d4 scan`) discovers
architectural IDs in source, tests, and selected IaC. It compares declared
active containers/components/relationships with annotated IDs, reports missing
and ghost IDs, checks `code_refs` existence, and reports basic IaC linkage.
Discovery patterns are documented in [`scan.md`](scan.md). The scan is
read-only and never modifies the sidecar or source.

**IaC linkage.** The scan recognizes Terraform `ArchID`/`arch_id` tags,
Kubernetes `d4.io/arch-id` labels/annotations, and Compose `d4.arch-id` labels.
Unlinked active elements are warnings by default and errors with
`--strict-iac`.

**Contract content and compatibility.** `d4 contracts validate
--check-content` parses local JSON Schema, OpenAPI, AsyncAPI, and ODCS
documents. `d4 contracts compat` reports basic structural breaking changes
(removed paths/channels/properties, new required properties, type changes, and
enum narrowing). External `$ref` resolution and full semantic equivalence are
out of scope. See [`contract-compatibility.md`](contract-compatibility.md).

**Unified assurance.** `d4 assure` runs the requested scan, contract, EWP,
evidence, diff, and registry sections and emits one report with
`assurance_version: "1.0"`, `status`, `generated_at`, `sections`, `summary`, and
`provenance`. Exit codes are `0` pass, `1` findings, `2` usage/load error. The
report is deterministic apart from `generated_at` and external command outputs.
See [`assure.md`](assure.md).

**Exceptions.** A separate `*.exceptions.yaml` records time-bounded accepted
deviations with an owner, reason, approver, and expiry. `d4 assure
--exceptions` moves matching findings to an `exceptions` section. Expired
exceptions do not suppress findings and are reported as errors. Exceptions
never modify the model or evidence records.

| Range | Validator |
| :--- | :--- |
| `D4-G050`–`D4-G059` | Annotation scan |
| `D4-G060`–`D4-G069` | Assurance orchestration |
| `D4-G070`–`D4-G079` | Contract content/compatibility |
| `D4-G080`–`D4-G089` | Exceptions |

v1.5 does not perform full AST analysis, runtime drift detection, SBOM or graph
analysis. v1.6 adds the agent execution governance model; runtime enforcement
remains outside D4.

### 9.6 Governed agent execution (v1.6)

**Agent profiles.** A separate `d4.agents.yaml` declares agent capabilities,
repositories, paths, actions, and approval requirements. Profiles are
declarative and do not grant runtime access. A profile's allowed actions must be
within its capabilities; a deny in the profile wins.

**Execution requests.** A separate `*.execution.yaml` binds an agent profile, an
EWP, actions, paths, approvals, evidence, and recorded outcomes. `d4 execute
check` is a pre-flight boundary check:

- the EWP is `approved` or `in-progress` (a completed request may reference a
  completed EWP);
- every action and path is allowed by **both** the agent profile and the EWP;
- `deploy`, `delete`, and `network` require an approved, unexpired approval
  scoped to the action; agent/EWP requirements can add more actions;
- a completed request has passing evidence that references the EWP.

The check never runs the `command` field. Path globs are matched against
repository-relative paths after removing leading `./` segments only; dot-prefixed
names such as `.github` are preserved. The execution wrapper is responsible for
enforcing the result and recording the outcome. See [`execution.md`](execution.md)
and [`agents.md`](agents.md).

**Lifecycle transitions.** EWPs may carry an optional `transitions` list.
`d4 ewp transition` enforces `draft` → `approved` → `in-progress` →
`completed`/`rejected`, appends an audit record, and requires a reason for
rejection and passing evidence for completion.

| Range | Validator |
| :--- | :--- |
| `D4-G090`–`D4-G094` | Agent profiles |
| `D4-G095`–`D4-G099` | Execution requests and pre-flight checks |

v1.6 does not provide an agent runtime, sandbox, secret injection, model/prompt
management, or an identity provider for approvals.

### 9.7 Continuous assurance (v1.7)

**Runtime snapshots.** A separate `*.runtime.yaml` (or another explicit path)
carries point-in-time observations produced by external tools. It declares
`runtime_version` (`1.0`), `environment`, `collected_at`, `source` (`tool`,
optional `version`/`notes`), optional `system`, and optional `components`,
`dependencies`, and `contracts` lists. A component records an observed
`CNT`/`CMP` ID, `status` (`running`, `degraded`, `stopped`, `unknown`), and
optional name, version, instance count, timestamp, technology, and attributes.
A dependency records observed `source` and `target` node IDs and optional
protocol/timestamp. A contract records an indexed contract ID, observed
version, and optional timestamp. Timestamps are timezone-aware ISO 8601.

D4 validates snapshots and their optional architecture/contract references
(`d4 runtime validate`, `d4 runtime list`). Snapshots are input evidence; D4
never collects live runtime data, stores metrics, or edits the snapshot.

**Drift detection.** `d4 drift` compares a snapshot with declared architecture
and an optional contract index:

- active declared `CNT`/`CMP` elements missing from the snapshot;
- observed components not declared in the architecture;
- status drift where a declared `planned`/`deprecated` component is observed
  `running`;
- technology drift where an observed `technology` is not a declared `tech_stack`
  value (case-insensitive exact match);
- active declared non-person relationships missing from observed dependencies;
- observed dependencies not declared in the architecture;
- contract versions that differ from the contract index, or observed contracts
  not in the index;
- stale snapshots older than `--max-age-hours` (default 24), with `--now` for a
  deterministic clock.

Person relationships (`PER-*`) are excluded from runtime dependency comparison.
Snapshots are environment-scoped; a partial snapshot can report missing
components. Exit codes are `0` clean, `1` drift, and `2` usage/load error.

**Assurance integration.** `d4 assure --snapshot <file>` adds a `drift` section
carrying the snapshot path, environment, collection timestamp, component/
dependency/contract counts, summary, and findings. `--snapshot-now` and
`--max-age-hours` control the staleness clock and threshold. The report remains
`assurance_version: "1.0"`; the section is additive and existing sections are
unchanged.

**Portfolio rollup.** `d4 portfolio` loads a registry, optional assurance JSON
reports, and optional runtime snapshots. Reports map to systems through
`provenance.sidecars`; snapshots map through the top-level `system` field or a
single unambiguous ID prefix. Each system receives an attention level:

- `unassured` when no assurance report is supplied;
- `critical` when the assurance report or a drift comparison has errors;
- `warning` when either has warnings or the assurance report status is
  `findings`;
- `ok` otherwise.

The rollup does not re-run the scan/contracts/EWP/evidence/execution
validators; drift is computed with the shared comparator against the system
sidecar. Exit codes are `0` all `ok`, `1` attention required, and `2`
usage/mapping/load error.

| Range | Validator |
| :--- | :--- |
| `D4-G100` | Runtime snapshot schema/version/duplicate/load error |
| `D4-G101` | Runtime component reference or consistency finding |
| `D4-G102` | Runtime contract not in the contract index |
| `D4-G103` | Runtime timestamp invalid or in the future |
| `D4-G104` | Runtime snapshot stale |
| `D4-G105` | Active declared component missing from the runtime snapshot |
| `D4-G106` | Undeclared runtime component |
| `D4-G107` | Component status drift (`planned`/`deprecated` observed running) |
| `D4-G108` | Technology drift |
| `D4-G109` | Active declared dependency missing from the snapshot |
| `D4-G110` | Undeclared runtime dependency |
| `D4-G111` | Contract version drift |
| `D4-G112` | Runtime contract not in the contract index (drift) |
| `D4-G113` | Drift usage/input error |
| `D4-G114` | Portfolio configuration/mapping/load error |
| `D4-G115`–`D4-G119` | Reserved for continuous-assurance refinements |

v1.7 is ingestion and deterministic comparison, not an observability platform,
collector, daemon, dashboard, or remediation engine. External tooling handles
collection and scheduling; D4 consumes the resulting snapshots.

### 9.8 Operational conformance and risk-based governance (v2.0)

**Governance policy.** A separate `d4.policy.yaml` carries `policy_version`
(`1.0`), `default_tier`, closed tier definitions `low`, `medium`, `high`, and
`critical`, and optional `systems` assignments (`id`, `tier`, optional `owner`,
`rationale`, `notes`). Each tier declares optional `required_sections` from the
assurance section names (`scan`, `contracts`, `ewp`, `evidence`, `execution`,
`drift`, `diff`, `registry`), `max_errors` (default `0`), `max_warnings`
(non-negative integer or `null` for unlimited; default `null`), optional v2.2
scoped warning budgets — `max_warnings_by_code` (keys are governed diagnostic
codes `D4-Gxxx`, values are non-negative integers) and `max_section_warnings`
(keys are assurance section names, values are non-negative integers; both
default to empty) — and `max_snapshot_age_hours` (non-negative number or
`null`; default `null`).
Systems without an assignment resolve to `default_tier`. Unknown keys, missing
tier definitions, invalid tier references, and duplicate system assignments
fail with `D4-G120`. `d4 policy validate` validates a policy; `d4 policy list`
lists tiers and assignments.

**Operational conformance.** `d4 conformance --policy <file> --assurance
<report.json> [--system <SYS-ID>] [--now <iso8601>]` evaluates an existing
assurance JSON report against the system's resolved tier:

- every `required_sections` entry must exist and must not have status `error`
  (`D4-G121`);
- report errors must not exceed `max_errors` and report status must not be
  `error` (`D4-G122`);
- report warnings must not exceed `max_warnings` when set (`D4-G123`);
- when `max_warnings_by_code` has entries, warning findings with each listed
  code (counted across all sections from `sections[*].findings`) must not
  exceed that entry (`D4-G126`);
- when `max_section_warnings` has entries, warning findings in each listed
  section must not exceed that entry (`D4-G127`); scoped budgets never relax
  the total budget;
- when `max_snapshot_age_hours` is set, the report's `drift` section must exist
  with a valid timezone-aware `collected_at` within the threshold relative to
  `--now` (or current UTC) (`D4-G124`);
- invalid use/input/mapping fails with `D4-G125`, and policy errors use
  `D4-G120`.

The system resolves from `--system` or a single `provenance.sidecars` sidecar.
The conformance report has `conformance_version: "1.0"`, `status`
(`conformant` or `non-conformant`), `policy`, `system` (`id`, `tier`,
`tier_source`), `assurance` summary (including observed `warnings_by_code`
and `warnings_by_section` counts), resolved `requirements`, `findings`, and
`summary`; exit codes are `0` conformant, `1` non-conformant, and `2` error.
Conformance consumes existing evidence; it does not re-run validators, modify
reports, or approve exceptions.

**Portfolio integration.** `d4 portfolio --policy <file>` evaluates each
registered system's assurance report with the same conformance logic and
additively adds top-level `policy` (`path`, `default_tier`), per-system `risk`
(`tier`, `source`) and `conformance` (`status`, `summary`, `findings`), and
summary `conformant`/`non_conformant` counts. A non-conformant system becomes
attention `critical`; a system without an assurance report remains `unassured`
with conformance status `unassured`. Without `--policy`, portfolio output is
unchanged and `portfolio_version` remains `"1.0"`.

Risk classification is system-level in v2.0; component-level risk is not added
to the sidecar schema. D4 does not provide live collection, dashboards,
remediation, agent runtime, workflow execution, security/SBOM scanning, or
automatic exception approval.

| Range | Validator |
| :--- | :--- |
| `D4-G120` | Governance policy schema/version/duplicate/tier error |
| `D4-G121` | Required assurance section missing or errored |
| `D4-G122` | Assurance error budget exceeded or report status `error` |
| `D4-G123` | Assurance warning budget exceeded |
| `D4-G124` | Snapshot freshness requirement unmet or drift data missing/invalid |
| `D4-G125` | Conformance usage/input/report/mapping error |
| `D4-G126` | Scoped per-code warning budget exceeded (v2.2) |
| `D4-G127` | Scoped per-section warning budget exceeded (v2.2) |
| `D4-G128`–`D4-G139` | Reserved for policy and conformance refinements |

## 10. Changelog

| Date | Version | Change |
| :--- | :--- | :--- |
| 2026-12-18 | 2.1.0 | Modern default visual style: softer palette, sans-serif typography stack, rounded component/external shapes, light canvas, and consistent typography/canvas application across adapters. No sidecar schema or semantic change. |
| 2026-12-18 | 2.1.1 | Draw.io `umlActor` glyphs render at a fixed draw.io-native size with the node label in a companion `l-<id>` text cell; actor edge ports use compensating glyph-relative fractions. No sidecar schema or semantic change. |
| 2026-12-19 | 2.4.0 | Actor slot labels: person slots rendered with the `actor` shape reserve label height (`max(node_height, 80 + lines × 16)`), the Draw.io label cell fills the slot, and rows/channels become height-aware — ports and edge labels clear actor label text. No sidecar schema change. |
| 2026-12-19 | 2.5.0 | Adapter visual parity: PlantUML tags/boundary palette with `hide stereotype` and four-part creole labels (no tag-id or raw-enum leaks), Structurizr elements without sidecar prose, Mermaid explicit boundary style, and one shared label truncation budget in every adapter. No sidecar schema change. |
| 2026-12-19 | 2.6.0 | Reader-first sizing: shipped `themes/reader.yaml`, `layout.display_width` recorded in the provenance header, and linter diagnostic D4-L062 warning when the effective body font at the declared display width drops below 9 px. No sidecar schema change. |
| 2026-12-19 | 2.6.1 | Placement safeguard: the Draw.io label fallback never co-locates two labels and warns on shared anchors; the reader profile is documented as opt-in pending budget-aware placement. No sidecar schema change. |
| 2026-12-19 | 2.7.0 | Budget-aware sizing: placement label metrics scale with the theme body size, `layout.outer_max_width` caps outer column width, the hard viewport budget scales with the type scale, and geometry bounds include edge labels. No sidecar schema change. |
| 2026-12-19 | 2.8.0 | Page template: Name-first titles with named-view names, HTML tables with d4-* class hooks and flat relationship rows, node-note cards, a theme-styled class legend, and the publishing CSS recipe. No sidecar schema change. |
| 2026-12-19 | 2.9.0 | Budget-aware label placement: Draw.io edges try the full label, then an ID-only compact label (full text in tooltip) across widening offsets, every rung clearing all nodes and placed labels; degradation emits a compile warning. No sidecar schema change. |
| 2026-12-19 | 2.9.1 | Endpoint text-band rule: D4-L061 flags an edge label covering its own endpoint's text band, and the last-resort placement avoids the edge's endpoint boxes. No sidecar schema change. |
| 2026-12-19 | 2.10.0 | Reader-profile consistency: height-aware outer width cap, label-height placement ladder with in-bounds preference, D4-L058 vertical fit, canvas bounds with negative extents, and page-template table rows per relationship with constant columns dropped and scroll wrappers. No sidecar schema change. |
| 2026-12-19 | 2.11.0 | Anatomy tokens (`typography.id_size`, `palette.id_text`, `layout.label_align`, `layout.node_padding`, `edges.stroke`/`width`/`label_background`/`label_border`) and the opt-in `themes/anatomy-candidate.yaml` for the P2 review; default outputs unchanged. No sidecar schema change. |
| 2026-12-19 | 2.12.0 | Anatomy candidate refinements: opt-in `layout.auto_node_height`/`max_node_height` tokens, body-scaled actor label bands, per-class candidate tints (≥1.05:1), `display_width: 688` on the candidate, long-ID `node_width: 340` guidance. No sidecar schema change. |
| 2026-12-20 | 2.13.0 | Shared label-wrap estimator for auto height and D4-L058, needed-width width warnings with per-line font sizes, display_width minimum 1, D4-L062 split hint for reader themes, IaC @arch-rel scanning, long-ID formula docs. No sidecar schema change. |
| 2026-12-20 | 2.14.0 | Monospace 0.6 em advance and theme `node_padding` allowance in the D4-L058 width estimate and shared label-height estimator; anatomy long-ID formula, 0.602 em calibration note, and vertical-estimate constant note. No sidecar schema change. |
| 2026-12-20 | 2.15.0 | Shape-level anatomy candidate items: opt-in `shapes.person: avatar` (40×48 inline-SVG glyph), `shapes.system_boundary: header_band` (swimlane band + padded title chip, optional `band_fill`), and `shapes.corner_radius` shared radius with `rounded_rectangle` for datastore/cache/queue; default/classic outputs unchanged. No sidecar schema change. |
| 2026-12-18 | 2.2.0 | Scoped warning budgets: optional `max_warnings_by_code` and `max_section_warnings` tier fields in `d4.policy.yaml`, enforced by `d4 conformance` with `D4-G126`/`D4-G127` and surfaced through `d4 portfolio --policy`. `policy_version` stays `1.0`; no sidecar schema change. |
| 2026-12-18 | 2.3.0 | Visual/print polish: default external fill strengthened to `#E2E8F0`, cross-boundary width applied by every adapter (PlantUML gains `AddRelTag $lineThickness`), and the pre-v2.1 look ships as vendored `themes/classic.yaml`. No sidecar schema change. |
| 2026-12-18 | 2.0.0 | Operational Conformance and Risk-Based Governance: versioned `d4.policy.yaml` risk tiers and system assignments, deterministic `d4 conformance` evaluation of assurance reports, additive `d4 portfolio --policy` risk/conformance attention, and consolidated governance overview. No sidecar schema change. |
| 2026-12-15 | 1.7.1 | Adoption patch: preserve dot-prefixed execution paths when matching globs (strip only leading `./`), and deduplicate auto-discovered registry sidecars by absolute normalized path so relative `--arch` paths are loaded once. No schema or model change. |
| 2026-12-15 | 1.7.0 | Continuous Assurance: runtime snapshot validation, declared-vs-observed drift detection with staleness, additive `d4 assure --snapshot` drift section, and registry-level portfolio attention rollup. No sidecar schema change. |
| 2026-12-15 | 1.6.0 | Governed Agent Execution: agent profiles, execution requests, pre-flight permission intersection, scoped/expiring approvals, EWP lifecycle transitions with an audit trail, and assurance execution section. No runtime or sidecar schema change. |
| 2026-12-14 | 1.5.1 | Edge-aware Draw.io label placement: other edges' segments are obstacles, with a two-pass fallback that preserves node/label clearance. No model or schema change. |
| 2026-12-14 | 1.5.0 | Verified Implementation: annotation-aware evidence scan, declared-vs-annotated coverage, basic IaC linkage, contract content adapters and structural compatibility, unified `d4 assure` report, evidence index, and expiring exceptions. No sidecar schema change; runtime/agent execution remains later work. |
| 2026-12-13 | 1.4.4 | Boundary-label patch: Draw.io boundary cells set `verticalAlign=top`, so the system/container title no longer sits across the first row of child nodes and edges. No model or schema change. |
| 2026-12-13 | 1.4.3 | Renderer-mapping patch: mxGraph edge-label `x` uses `[-1,1]`; the compiler writes `2*ratio-1`, the linter decodes `(x+1)/2`, and `D4-L061` now matches the Draw.io renderer. No model or schema change. |
| 2026-12-13 | 1.4.2 | Adoption patch: `permissions.enforcement: declarative`, `d4 evidence record` with hashes and relative paths, documented script-verifier and data-product `other` examples. No breaking schema change. |
| 2026-12-13 | 1.4.1 | Label-placement patch: collision-aware edge-label placement, action-text truncation with full tooltips, `D4-L061` overlap errors, and sub-pixel port/waypoint rounding tolerance for wide themes. No model or schema change. |
| 2026-12-13 | 1.4.0 | Governed Intent: Engineering Work Packages, standard-neutral contract references, evidence records with provenance, semantic sidecar diff, registry verification, and the umbrella `d4` CLI. No sidecar schema change; source scanning, contract adapters, `d4 assure`, and permission enforcement move to v1.5/v1.6 (DEC-D4-043–049). |
| 2026-12-13 | 1.3.0 | Readable diagrams at scale: deterministic layered Draw.io layout, orthogonal waypoints and exact ports, wrapped edge labels, named `d4.views.yaml` views, `D4-L057`–`L059` readability diagnostics, and theme layout tokens. No schema change; Governed Intent moves to v1.4 (DEC-D4-037–041). |
| 2026-12-12 | 1.2.0 | System-scoped EXT/PER identity, qualified annotations and root mapping, registry-level Mermaid system map, cross-system boundary audit, and a 20-system scale test. Interop remains export-only; import/contracts deferred to v1.3 (DEC-D4-036). |
| 2026-12-12 | 1.1.0 | Adoption release: configurable roots and documentation root, theme model with provenance, Zensical publishing guide/nav validation, doctor preflight, registry validation for cross-system targets, and Draw.io structural checks. Cross-system visualization and interop are deferred to v1.2 (DEC-D4-032). |
| 2026-12-05 | 1.0.0 | Initial definitive release. Resolves the review findings: global ID uniqueness, deterministic REL derivation, status semantics, persons, type mapping, zoom algorithms, aggregated-edge traceability, dual provenance hashes, multi-sidecar linting, ticket semantics, catalog pins, template alignment, and the Structurizr adapter. |

## Appendix A — ID regex summary

```text
SYS:  ^SYS-[A-Z0-9]+(-[A-Z0-9]+)*$
CNT:  ^SYS-[A-Z0-9-]+\.CNT-[A-Z0-9-]+$
CMP:  ^SYS-[A-Z0-9-]+\.CNT-[A-Z0-9-]+\.CMP-[A-Z0-9-]+$
EXT:  ^EXT-[A-Z0-9]+(-[A-Z0-9]+)*$
PER:  ^PER-[A-Z0-9]+(-[A-Z0-9]+)*$
REL:  ^REL-[A-Z0-9]+(-[A-Z0-9]+)*-[A-Z0-9]+(-[A-Z0-9]+)*-[0-9]{2}$
```

The `REL` regex is a syntactic guard only. Referential integrity and the
abbreviation rules in §2.3.2 are enforced by the compiler and linter.

## Appendix B — Glossary

| Term | Meaning |
| :--- | :--- |
| Sidecar | The `.arch.yaml` source of truth for one bounded context |
| Compiled view | A diagram or ticket list generated from the sidecar |
| Rendered endpoint | An endpoint after zoom-level promotion |
| Constituent ID | A `REL-*` ID represented by an aggregated edge |
| Drift | An artifact whose `model-sha256` no longer matches the sidecar |
| Orphan | An active model node/relationship with no code annotation |
| Ghost | A code annotation or diagram ID absent from the expected model |
| Cross-boundary | Exactly one `EXT-*` endpoint and one internal endpoint |
