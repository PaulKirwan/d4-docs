# Semantic Diff (v1.4)

`d4 diff` compares two validated `.arch.yaml` sidecars semantically, by stable
ID. It is intended for CI and review: it answers **what changed in the model**,
not how the YAML text was reformatted.

**Related:** [Specification](specification.md) · [Compiler](compiler.md) ·
[Registry verification](registry-verify.md)

## What is compared

| Kind | Fields |
| :--- | :--- |
| System | `id`, `name`, `description`, `owner`, `standards`, `schema_version`, `render_targets` |
| Container | `id`, `name`, `description`, `type`, `owner`, `tech_stack`, `standards`, `status`, `code_refs`, `plan_refs` |
| Component | The same fields as a container |
| External | `id`, `name`, `description`, `type`, `owner`, `sla`, `standards`, `plan_refs` |
| Person | `id`, `name`, `description`, `type`, `owner`, `standards`, `plan_refs` |
| Relationship | `id`, `source`, `target`, `label`, `description`, `protocol`, `sync`, `data_classification`, `resilience`, `status`, `plan_refs` |

A component moving between containers appears as an add/remove because its ID
contains the container path. Comments, key order, and formatting are invisible.

## Output

```bash
python3 tools/d4.py diff \
  --before /tmp/base/system.arch.yaml \
  --after system.arch.yaml
```

```text
D4 semantic diff
before: /tmp/base/system.arch.yaml
after:  system.arch.yaml
added: 0  removed: 0  changed: 1

~ component SYS-PAY.CNT-API.CMP-WEBHOOK
    status: planned -> active
```

The text form uses `+` for added, `-` for removed, and `~` for changed.

### JSON

```json
{
  "status": "diff",
  "before": "old.yaml",
  "after": "new.yaml",
  "summary": {"added": 0, "removed": 0, "changed": 1},
  "changes": [
    {
      "change": "changed",
      "kind": "component",
      "id": "SYS-PAY.CNT-API.CMP-WEBHOOK",
      "fields": {
        "status": {"before": "planned", "after": "active"}
      }
    }
  ]
}
```

The JSON is sorted by kind, ID, and field. `status` is `clean` or `diff`.

## Exit codes

| Code | Meaning |
| :--- | :--- |
| `0` | No semantic change |
| `1` | At least one change |
| `2` | Validation or usage error |

The exit code makes the command usable as a CI gate:

```bash
# Fail the job when the architecture changed and no review label is present.
# Materialise the base sidecar first (for example with `git show`).
if ! python3 tools/d4.py diff --before "$BASE_FILE" --after system.arch.yaml --json >/dev/null; then
  echo "Architecture changed; request review."
  exit 1
fi
```

## Limitations

- The diff is sidecar-to-sidecar; registry and system-map diffs are not part of
  the v1.4 contract.
- It does not infer intent or classify a change as breaking.
- It does not compare EWP or evidence files; their lifecycle validators cover
  them.
- It does not read Git history; the caller supplies the two files.
