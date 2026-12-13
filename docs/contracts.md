# Contract References (v1.4)

D4 architecture elements can reference external interface, event, data, and
schema contracts without duplicating their models. The references live in a
separate `d4.contracts.yaml`; the contract files remain owned by their teams.

**Related:** [Specification](specification.md) · [EWP](ewp.md) ·
[Evidence](evidence.md) · [Compiler](compiler.md)

## Why a separate index

An OpenAPI document, an AsyncAPI document, a JSON Schema, and an ODCS data
contract all have their own formats and toolchains. D4 should not reimplement
them. It should record **which contract applies to which architecture element**,
who owns it, and where it lives. That is enough for v1.4; compatibility checks
and adapters are v1.5.

## File shape

```yaml
contracts_version: "1.0"

contracts:
  - id: CONTRACT-PAYMENTS-OPENAPI
    kind: openapi
    path: contracts/payments.openapi.yaml
    version: "1.2.0"
    owner: payments-team
    description: Public payment authorization and capture API.
    applies_to:
      - SYS-PAY.CNT-API
      - REL-API-STRIPE-01

  - id: CONTRACT-STRIPE-API
    kind: openapi
    uri: https://example.com/contracts/stripe.openapi.yaml
    version: "2026-01-01"
    owner: payments-team
    description: External PSP contract reference; D4 does not fetch it.
    applies_to:
      - EXT-STRIPE
```

## Fields

| Field | Required | Meaning |
| :--- | :--- | :--- |
| `id` | yes | `CONTRACT-<SLUG>`; unique in the file |
| `kind` | yes | `openapi`, `asyncapi`, `json-schema`, `odcs`, `protobuf`, `other` |
| `path` | one of | Local file, resolved relative to `d4.contracts.yaml` |
| `uri` | one of | External reference; D4 does not fetch it |
| `version` | yes | Contract version string |
| `owner` | yes | Accountable team or role |
| `description` | no | What the contract covers |
| `applies_to` | no | Architecture IDs (`SYS-*`, `CNT-*`, `CMP-*`, `EXT-*`, `PER-*`, `REL-*`) |

Exactly one of `path` or `uri` is required.

## Validation

`d4 contracts validate` checks:

- the file and schema version;
- unique contract IDs;
- local paths exist and are files;
- external URIs are not fetched;
- `applies_to` references exist in the supplied architecture sidecars;
- duplicate local paths are reported as a warning.

It does **not** parse the contract contents, compare versions, or assess
breaking changes. Those are v1.5 adapters.

```bash
python3 tools/d4.py contracts validate \
  --contracts d4.contracts.yaml \
  --arch system.arch.yaml
```

Exit codes: `0` pass, `1` validation findings, `2` usage/configuration error.
Use `--strict` to fail on warnings.

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G010` | Contract file/schema/version error or duplicate ID |
| `D4-G011` | Local contract file not found |
| `D4-G012` | `applies_to` reference missing or `--arch` not supplied |
| `D4-G013` | Multiple contract IDs reference the same local file (warning) |
| `D4-G014` | External URI uses a non-HTTP scheme (warning) |

## Supported kinds in v1.4

| Kind | Typical file | v1.4 | v1.5 |
| :--- | :--- | :--- | :--- |
| `openapi` | `*.openapi.yaml` | Reference and existence | Compatibility checks |
| `asyncapi` | `*.asyncapi.yaml` | Reference and existence | Compatibility checks |
| `json-schema` | `*.schema.json` | Reference and existence | Schema compatibility |
| `odcs` | `*.odcs.yaml` | Reference and existence | ODCS validation |
| `protobuf` | `*.proto` | Reference and existence | Compatibility checks |
| `other` | Any | Reference and existence | Adapter-specific |

## ODCS

ODCS is one adapter, not a special case in the core model. A data contract is
declared with `kind: odcs` and a local path or URI. v1.4 validates the reference;
v1.5 adds ODCS document and version validation.

## Data-product contracts (`other`)

Data-product and data-mesh contracts are the most common non-OpenAPI case. Use
`kind: other` and keep the owning team's file as the source of truth:

```yaml
contracts_version: "1.0"

contracts:
  - id: CONTRACT-DP-TRIPS-BY-VENDOR
    kind: other
    path: apps/semantic/contracts/exports.trips_by_vendor.yaml
    version: "1"
    owner: data-platform-team
    description: DEC-DP-015 data-product contract for the vendor-revenue export.
    applies_to:
      - SYS-DATA-PLATFORM.CNT-PIPELINES.CMP-EXPORTS
      - REL-PIPELINES-UC-10
  - id: CONTRACT-DP-OSSIE-TRIPS
    kind: other
    path: apps/semantic/models/trips.ossie.yaml
    version: "0.3.0.dev0"
    owner: data-platform-team
    description: Ossie semantic model for TLC trip metrics and dimensions.
    applies_to:
      - SYS-DATA-PLATFORM.CNT-SEMANTIC.CMP-MODELS
```

`other` is an escape hatch: v1.4 checks identity, ownership, existence, and
architecture references, but does not validate the data-product or semantic
model contents. A dedicated adapter can be added later without changing the
reference model.

## Path and version conventions

- A local `path` is resolved relative to `d4.contracts.yaml`, not the process
  working directory.
- `version` is the contract owner's version string. It can be a semantic
  version, a date, or a revision; keep it stable and meaningful to the owner.
- External `uri` references are not fetched.
