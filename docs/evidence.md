# Evidence Records (v1.4)

An evidence record captures **what was checked, against which architecture or
EWP, by which tool, with what result and artifacts**. Evidence is a separate
versioned artifact (`*.evidence.yaml`); v1.4 validates records but does not scan
source or generate evidence.

**Related:** [Specification](specification.md) · [EWP](ewp.md) ·
[Contracts](contracts.md) · [Diff](diff.md)

## Why evidence

A validation result without provenance is a claim, not assurance. A record ties
the result to:

- the subject (architecture element, EWP, or contract);
- the command or procedure;
- the tool and version;
- the model or sidecar hash;
- the result and status;
- local or external artifacts.

v1.5 adds annotation-aware scanning and `d4 assure`; v1.4 defines the record
shape and validates it.

## File shape

```yaml
evidence_version: "1.0"

records:
  - id: EVD-PAY-API-01
    type: test
    status: pass
    subject:
      architecture:
        - SYS-PAY.CNT-API
        - REL-API-LEDGER-01
      ewp:
        - EWP-PAY-API-01
      contracts:
        - CONTRACT-PAYMENTS-OPENAPI
    command: python3 -m pytest examples/payment/tests -q
    result: 12 passed in 0.42s
    provenance:
      tool: pytest
      tool_version: "8.3.0"
      generated_at: "2026-12-13T13:00:00Z"
      sidecar_sha256: 280c960eff9fd8de96cb1963d075d3e5bf62a088ab4b1fdacce7405d3e471112
    artifacts:
      - path: artifacts/pytest-summary.txt
        sha256: fc30d26ada60bec61e79b63f1c59762130172be6e3b6f57fcf5a73cfbb9a2cce
        description: Pytest summary
    notes: Recorded from the payment reference fixture.
```

## Fields

| Field | Required | Meaning |
| :--- | :--- | :--- |
| `id` | yes | `EVD-<SLUG>-<NN>`; unique in the file |
| `type` | yes | `test`, `lint`, `contract`, `scan`, `manual`, `ci` |
| `status` | yes | `pass`, `fail`, `partial`, `not-applicable` |
| `subject` | yes | At least one of `architecture`, `ewp`, `contracts` |
| `command` | no | Exact command or procedure |
| `result` | yes | Observed result summary |
| `provenance` | yes | `tool`, `tool_version`, `generated_at`, optional hashes and environment |
| `artifacts` | no | Local path or external URI, optional SHA-256 |
| `notes` | no | Caveats and context |

### Provenance

- `generated_at` must be ISO 8601.
- `model_sha256` and `sidecar_sha256` are optional 64-hex hashes.
- `environment` is an optional string map.
- A record may carry an external artifact URI; D4 does not fetch it.

### Artifacts

Each artifact has exactly one of `path` or `uri`.

- A local `path` resolves relative to the evidence file, **not** the repository
  root or the process working directory. For an evidence file at
  `docs/planning/registry.evidence.yaml`:
  - `docs/spikes/registry.md` is `../spikes/registry.md`;
  - `apps/ingest/trip_event.schema.json` is
    `../../apps/ingest/trip_event.schema.json`.
- If `sha256` is present, the validator recomputes it and fails on a mismatch.
- An external `uri` is accepted without fetching; a non-HTTP scheme is a
  warning.
- Use `d4 evidence record --evidence <file> --artifact <path>` to compute the
  relative path and hash automatically.

### Script verifiers

`tool` is the executable or script that produced the result. `tool_version` is
free-form; use a stable label such as a Git revision or a script revision:

```yaml
provenance:
  tool: compose/verify-registry.sh
  tool_version: "git:3ce4a7f"     # or "script-2026-12-13"
  generated_at: "2026-12-13T16:36:34Z"
  sidecar_sha256: "501a6c21020b194214ef1d90e821c1b25e12a92dc30ff3c2eeadeabd25c37aae"
```

The D4 version is not a substitute for the verifier's version unless the
verifier is D4 itself.

### Structured results

`result` is free text. Include counts in a stable form when they are available,
for example `5 passed, 0 failed`; a structured result object is deferred.

## Validation

```bash
python3 tools/d4.py evidence validate \
  --evidence docs/planning/payment.evidence.yaml \
  --arch system.arch.yaml \
  --ewp docs/planning/payment.ewp.yaml \
  --contracts d4.contracts.yaml
```

- Architecture subjects require `--arch`; EWP subjects require `--ewp`;
  contract subjects require `--contracts`.
- Unknown subjects fail.
- Missing local artifacts and hash mismatches fail.
- Duplicate record IDs fail.
- Exit codes: `0` pass, `1` validation findings, `2` usage/configuration error.
  Use `--strict` to fail on warnings.

## Recording evidence

The `record` helper fills `generated_at`, `sidecar_sha256`, artifact paths
relative to the evidence file, and artifact SHA-256 values:

```bash
python3 tools/d4.py evidence record \
  --evidence docs/planning/registry.evidence.yaml \
  --id EVD-DP-REGISTRY-01 \
  --type test --status pass \
  --result "5 passed, 0 failed" \
  --command "bash compose/verify-registry.sh" \
  --tool compose/verify-registry.sh \
  --tool-version "git:3ce4a7f" \
  --arch system.arch.yaml \
  --subject-arch SYS-DATA-PLATFORM.CNT-KAFKA.CMP-REGISTRY \
  --subject-ewp EWP-DP-REGISTRY-01 \
  --subject-contract CONTRACT-DP-TRIP-EVENT-JSON \
  --artifact docs/spikes/registry.md \
  --artifact apps/ingest/trip_event.schema.json \
  --append
```

Without `--append`, the helper prints a YAML record to stdout for review.
With `--append`, it appends the record to the evidence file and validates the
result. `--artifact` paths are resolved from the current directory and written
relative to the evidence file.

## Diagnostics

| Code | Meaning |
| :--- | :--- |
| `D4-G020` | Evidence file/schema/version error or duplicate ID |
| `D4-G021` | Subject missing, unknown, or required input not supplied |
| `D4-G022` | Artifact missing or SHA-256 mismatch |
| `D4-G023` | Invalid `generated_at` |
| `D4-G024` | External artifact uses a non-HTTP scheme (warning) |

## Relationship to later releases

- **v1.5** adds annotation-aware evidence scanning, declared-vs-observed
  reporting, contract adapters, `d4 assure`, and basic IaC linkage.
- **v1.6** adds agent execution boundaries and action provenance.
- **v1.7+** adds runtime evidence and continuous assurance.

v1.4 evidence is authored and validated, not discovered.
