# Drift Detection (v1.7)

`d4 drift` compares an ingested runtime snapshot with the declared architecture
and an optional contract index. It reports missing, undeclared, mismatched, and
stale runtime state deterministically; it never queries or changes a live
system.

**Related:** [Runtime snapshots](runtime.md) · [Assurance](assure.md) ·
[Portfolio rollup](portfolio.md) · [Specification](specification.md)

## Command

```bash
python3 tools/d4.py drift \
  --runtime runtime.yaml \
  --arch system.arch.yaml \
  --contracts d4.contracts.yaml \
  --json
```

Options:

- `--runtime <file>` — runtime snapshot to compare (required);
- `--arch <sidecar>` — declared architecture; repeat for multiple systems;
- `--contracts <file>` — contract index for observed contract versions;
- `--max-age-hours <hours>` — staleness threshold (default `24`);
- `--now <iso8601>` — fixed clock for deterministic staleness;
- `--json`, `--out <path>` — machine-readable output.

Exit codes: `0` clean, `1` drift/findings (including a stale snapshot), `2`
usage/load error.

## Drift classes

| Code | Class | Meaning |
| :--- | :--- | :--- |
| `D4-G104` | Stale snapshot | Snapshot older than `--max-age-hours` (warning, still exit `1`) |
| `D4-G105` | Missing runtime component | Active declared `CNT`/`CMP` absent from observed components |
| `D4-G106` | Undeclared runtime component | Observed component ID not declared in the architecture |
| `D4-G107` | Status drift | Declared `planned`/`deprecated` component observed `running` |
| `D4-G108` | Technology drift | Observed `technology` is not a declared `tech_stack` value |
| `D4-G109` | Missing dependency | Active declared non-person relationship has no observed dependency |
| `D4-G110` | Undeclared dependency | Observed dependency pair is not declared in the architecture |
| `D4-G111` | Contract version drift | Observed contract version differs from `d4.contracts.yaml` |
| `D4-G112` | Unindexed runtime contract | Observed contract ID is absent from the contract index |

Runtime timestamp and consistency checks also emit `D4-G101`–`D4-G104`.
`D4-G113` is a drift usage/input error.

## Comparison rules

- Declared **active** `CNT`/`CMP` entities are required in the snapshot.
  `planned` and `deprecated` entities are not required; observing one as
  `running` is status drift (`D4-G107`).
- Technology drift compares the observed `technology` with declared `tech_stack`
  entries using trimmed, case-insensitive exact matching. Omit `technology` when
  it is unknown; an empty observed value does not trigger drift.
- Declared active relationships are compared by `(source, target)` pair with
  observed dependencies. Relationships involving a `PER-*` endpoint are excluded
  because people are not deployed runtime dependencies.
- Contract checks apply only to contracts present in the snapshot. A mismatched
  version is `D4-G111`; an unindexed ID is `D4-G112`.
- Staleness is measured from `collected_at`. `--now` fixes the clock for tests
  and CI.

## JSON report

```json
{
  "drift_version": "1.0",
  "status": "ok",
  "runtime": "runtime.yaml",
  "environment": "production",
  "collected_at": "2026-12-15T12:00:00Z",
  "max_age_hours": 24.0,
  "declared": {"components": 5, "relationships": 4, "contracts": 5},
  "observed": {"components": 5, "dependencies": 4, "contracts": 5},
  "findings": [],
  "summary": {"errors": 0, "warnings": 0}
}
```

- `status` is `ok` or `drift`.
- Findings follow a deterministic order for a given snapshot and input set.
- The report is a review artifact; D4 does not remediate drift. Fix the running
  system, the declared sidecar, or the collector mapping as appropriate.

## Boundaries

- Partial snapshots can report missing components; scope collection by
  environment and include every active container/component you expect the
  snapshot to cover.
- D4 does not collect, schedule, or authenticate collectors.
- D4 does not run remediation or deployment actions in response to drift.
- A snapshot is not a replacement for the sidecar; the declared model remains
  the source of truth.
