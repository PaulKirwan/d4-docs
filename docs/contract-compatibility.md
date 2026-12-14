# Contract Content and Compatibility (v1.5)

v1.4 validates contract references. v1.5 adds basic content adapters and
structural compatibility checks for the supported standards. It is deliberately
not a full semantic contract linter.

**Related:** [Contracts](contracts.md) · [Assurance](assure.md) ·
[Specification](specification.md)

## Supported content kinds

| Kind | Parsed | Basic content checks | Compatibility checks |
| :--- | :--- | :--- | :--- |
| `json-schema` | JSON | Schema mapping, optional title/version | Removed property, new required property, type change, enum narrowing |
| `openapi` | YAML/JSON | `openapi` 3.x, `info.version` | Removed path, removed operation |
| `asyncapi` | YAML/JSON | `asyncapi` 2.x/3.x, `info.version` | Removed channel |
| `odcs` | YAML | `apiVersion`, `kind`, `id`, `name`, `version` | Removed schema/property, new required property |
| `other` | Reference only | None | None |

External `$ref` graphs and every standard keyword are out of scope.

## Content validation

```bash
python3 tools/d4.py contracts validate \
  --contracts d4.contracts.yaml \
  --arch system.arch.yaml \
  --check-content
```

`--check-content` parses local contract files and reports `D4-G070`/`D4-G071`
findings. Without the flag, v1.4 reference validation is unchanged. External
`uri` references are not fetched.

## Compatibility

```bash
python3 tools/d4.py contracts compat \
  --before old/openapi.yaml \
  --after new/openapi.yaml \
  --kind openapi
```

Exit codes: `0` compatible, `1` breaking, `2` error. Use `--json` for CI.

### Rules

- **JSON Schema:** removing a property, adding a required property, changing a
  property type, or narrowing an enum is breaking. Adding an optional property
  is compatible.
- **OpenAPI:** removing a path or an operation is breaking.
- **AsyncAPI:** removing a channel is breaking.
- **ODCS:** removing a schema or property, or making a property required, is
  breaking.
- **`other`:** no content compatibility; reference validation only.

These are structural signals, not a guarantee of runtime compatibility. Keep
specialist contract tests in the pipeline.

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G070` | Contract content cannot be read/parsed |
| `D4-G071` | Contract content is missing a required standard field |
| `D4-G072` | JSON Schema breaking change |
| `D4-G073` | Contract kind changed |
| `D4-G074` | OpenAPI breaking change |
| `D4-G075` | AsyncAPI breaking change |
| `D4-G076` | ODCS breaking change |
| `D4-G077` | Content compatibility not available for this kind (warning) |

## Limitations

- The adapters do not resolve external references or validate every keyword.
- Compatibility checks are structural; they do not prove semantic equivalence.
- Only local files are parsed; external `uri` contracts remain references.
- ODCS validation is basic; a dedicated ODCS adapter can be added later.
