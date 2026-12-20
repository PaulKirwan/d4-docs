"""Compiler tests: CLI contract, filtering, goldens, determinism, tickets (T-2.x, T-4.2)."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))

from conftest import COMPILER, EXAMPLE, EXAMPLE_ARCH, REPO_ROOT, run_compile  # noqa: E402

GOLDENS = EXAMPLE / "diagrams"
TARGETS = ("mermaid", "drawio", "plantuml", "structurizr", "markdown")
EXTENSIONS = {"mermaid": "mmd", "drawio": "drawio", "plantuml": "puml", "structurizr": "dsl", "markdown": "md"}

GOLDEN_MATRIX = [
    (target, level,
     GOLDENS / f"architecture-L{level}{'' if level in (1, 2) else '-api'}.{EXTENSIONS[target]}")
    for target in TARGETS for level in (1, 2, 3)
]


def render_args(target, level, out):
    args = ["render", "--arch", str(EXAMPLE_ARCH), "--target", target,
            "--level", str(level)]
    if int(level) == 3:
        args += ["--focus", "SYS-PAY.CNT-API"]
    return args + ["--out", str(out)]


@pytest.mark.parametrize("target,level,golden", GOLDEN_MATRIX)
def test_golden_artifacts_are_reproduced(tmp_path, target, level, golden):
    out = tmp_path / "out"
    result = run_compile(*render_args(target, level, out))
    assert result.returncode == 0, result.stderr
    assert out.read_text(encoding="utf-8") == golden.read_text(encoding="utf-8")


@pytest.mark.parametrize("target", TARGETS)
@pytest.mark.parametrize("level", (1, 2, 3))
def test_compile_twice_is_byte_identical(tmp_path, target, level):
    a, b = tmp_path / "a", tmp_path / "b"
    assert run_compile(*render_args(target, level, a)).returncode == 0
    assert run_compile(*render_args(target, level, b)).returncode == 0
    assert a.read_bytes() == b.read_bytes()


@pytest.mark.parametrize("target,level", [(t, l) for t in TARGETS for l in (1, 2, 3)])
def test_provenance_header_fields(tmp_path, target, level):
    out = tmp_path / "artifact"
    assert run_compile(*render_args(target, level, out)).returncode == 0
    text = out.read_text(encoding="utf-8")
    if target == "mermaid":
        first = text.splitlines()[0]
        assert first.startswith("%% d4-generated: ")
    elif target == "plantuml":
        first = text.splitlines()[0]
        assert first.startswith("' d4-generated: ")
    elif target == "structurizr":
        first = text.splitlines()[0]
        assert first.startswith("// d4-generated: ")
    elif target == "markdown":
        first = text.splitlines()[0]
        assert first.startswith("<!-- d4-generated: ")
    else:  # drawio: header is the first child of <mxfile> (contract §7.1)
        lines = text.splitlines()
        assert lines[0].startswith("<mxfile ")
        first = lines[1]
        assert first.strip().startswith("<!-- d4-generated: ")
    assert "model-sha256=" in first and "sidecar-sha256=" in first
    assert f"level={level}" in first and f"target={target}" in first
    assert "generator=d4-compiler/2.14.0" in first
    assert f"focus={'SYS-PAY.CNT-API' if level == 3 else '-'}" in first


def test_focus_required_for_l3_and_rejected_for_l1_l2(tmp_path):
    out = tmp_path / "x"
    result = run_compile("render", "--arch", str(EXAMPLE_ARCH), "--target", "mermaid",
                         "--level", "3", "--out", str(out))
    assert result.returncode == 3
    assert "D4-E005" in result.stderr

    result = run_compile("render", "--arch", str(EXAMPLE_ARCH), "--target", "mermaid",
                         "--level", "2", "--focus", "SYS-PAY.CNT-API",
                         "--out", str(out))
    assert result.returncode == 3
    assert "D4-E005" in result.stderr


def test_structurizr_target_renders(tmp_path):
    out = tmp_path / "workspace.dsl"
    result = run_compile("render", "--arch", str(EXAMPLE_ARCH), "--target",
                         "structurizr", "--level", "2", "--out", str(out))
    assert result.returncode == 0, result.stderr
    text = out.read_text(encoding="utf-8")
    assert text.startswith("// d4-generated: ")
    assert "target=structurizr" in text
    assert "container SYS_PAY \"L2\"" in text


def test_plantuml_output_is_closed(tmp_path):
    """PlantUML CLI/server rendering rejects files without `@enduml`."""
    for level, focus in ((1, None), (2, None), (3, "SYS-PAY.CNT-API")):
        args = ["render", "--arch", str(EXAMPLE_ARCH), "--target",
                "plantuml", "--level", str(level), "--out",
                str(tmp_path / f"L{level}.puml")]
        if focus:
            args += ["--focus", focus]
        result = run_compile(*args)
        assert result.returncode == 0, result.stderr
        text = (tmp_path / f"L{level}.puml").read_text(encoding="utf-8")
        assert text.count("@startuml") == 1
        assert text.rstrip().endswith("@enduml")


def test_no_timestamps_or_env_values(tmp_path):
    out = tmp_path / "artifact"
    assert run_compile(*render_args("drawio", 2, out)).returncode == 0
    text = out.read_text(encoding="utf-8")
    for forbidden in ("modified=", "hostname", os.getcwd()):
        assert forbidden not in text


def test_l1_has_no_cnt_or_cmp_ids_and_l2_has_no_cmp_ids(tmp_path):
    out = tmp_path / "artifact"
    assert run_compile(*render_args("mermaid", 1, out)).returncode == 0
    l1 = out.read_text(encoding="utf-8")
    assert "[SYS-PAY]" in l1 and "[EXT-STRIPE]" in l1 and "[PER-OPERATOR]" in l1
    assert "CNT-" not in l1.replace("SYS_PAY_CNT", "")  # aliases may embed CNT segments
    for cmp_id in ("CMP-ROUTER", "CMP-WEBHOOK", "CMP-LEGACY"):
        assert f"[{cmp_id}]" not in l1

    assert run_compile(*render_args("mermaid", 2, out)).returncode == 0
    l2 = out.read_text(encoding="utf-8")
    for cmp_id in ("CMP-ROUTER", "CMP-WEBHOOK", "CMP-LEGACY"):
        assert f"[{cmp_id}]" not in l2
    # L2 keeps all five relationships
    for rel in ("REL-API-LEDGER-01", "REL-API-STRIPE-01", "REL-API-EVENTS-01",
                "REL-API-CACHE-01", "REL-OPERATOR-API-01"):
        assert f"[{rel}]" in l2


def test_expected_sets_match_spec_37(tmp_path):
    """§3.7 worked example: L1 drops internal flows; L3 keeps all five."""
    out = tmp_path / "artifact"
    assert run_compile(*render_args("mermaid", 1, out)).returncode == 0
    l1 = out.read_text(encoding="utf-8")
    assert "[REL-API-STRIPE-01]" in l1 and "[REL-OPERATOR-API-01]" in l1
    for internal in ("REL-API-LEDGER-01", "REL-API-EVENTS-01", "REL-API-CACHE-01"):
        assert f"[{internal}]" not in l1

    assert run_compile(*render_args("mermaid", 3, out)).returncode == 0
    l3 = out.read_text(encoding="utf-8")
    for rel in ("REL-API-LEDGER-01", "REL-API-STRIPE-01", "REL-API-EVENTS-01",
                "REL-API-CACHE-01", "REL-OPERATOR-API-01"):
        assert f"[{rel}]" in l3
    assert "[SYS-PAY.CNT-API.CMP-ROUTER]" in l3
    assert "[SYS-PAY.CNT-LEDGER]" in l3  # collapsed sibling
    assert "[SYS-PAY.CNT-LEDGER.CMP-" not in l3  # no sibling components


def test_aggregated_edge_label_contains_all_constituents(tmp_path):
    """Two relationships from CMP-ROUTER to containers aggregate at L1 → SYS→SYS
    (dropped); instead verify aggregation directly with a focused sidecar."""
    sidecar = tmp_path / "agg.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-AGG\n"
        "  name: Agg\n"
        "  containers:\n"
        "    - id: SYS-AGG.CNT-A\n"
        "      name: A\n"
        "      type: service\n"
        "      components:\n"
        "        - id: SYS-AGG.CNT-A.CMP-X\n"
        "          name: X\n"
        "          type: module\n"
        "        - id: SYS-AGG.CNT-A.CMP-Y\n"
        "          name: Y\n"
        "          type: module\n"
        "    - id: SYS-AGG.CNT-B\n"
        "      name: B\n"
        "      type: database\n"
        "  relationships:\n"
        "    - id: REL-A-B-01\n"
        "      source: SYS-AGG.CNT-A.CMP-X\n"
        "      target: SYS-AGG.CNT-B\n"
        "      label: One\n"
        "      sync: true\n"
        "    - id: REL-A-B-02\n"
        "      source: SYS-AGG.CNT-A.CMP-Y\n"
        "      target: SYS-AGG.CNT-B\n"
        "      label: Two\n"
        "      protocol: SQL\n"
        "      sync: true\n",
        encoding="utf-8")
    out = tmp_path / "artifact"
    result = run_compile("render", "--arch", str(sidecar), "--target", "mermaid",
                         "--level", "2", "--out", str(out))
    assert result.returncode == 0, result.stderr
    text = out.read_text(encoding="utf-8")
    # Mermaid labels share the Draw.io truncation budget and line format.
    assert "[REL-A-B-01,REL-A-B-02]<br/>One; Two (SQL)" in text


def test_hostile_labels_compile_deterministically(tmp_path):
    sidecar = tmp_path / "hostile.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-HOST\n"
        "  name: 'Hostile & <b>Bold</b> \"Quotes\" 😀'\n"
        "  containers:\n"
        "    - id: SYS-HOST.CNT-APP\n"
        "      name: 'Back\\slash <i>it</i> — ünïcode'\n"
        "      type: service\n"
        "      plan_refs: [\"T-1\"]\n"
        "  relationships:\n"
        "    - id: REL-APP-APP-02\n"
        "      source: SYS-HOST.CNT-APP\n"
        "      target: EXT-PARTNER\n"
        "      label: 'Quote \" & <tag> 🔒'\n"
        "      plan_refs: [\"T-1\"]\n"
        "  externals:\n"
        "    - id: EXT-PARTNER\n"
        "      name: 'Partner & Co <x>'\n"
        "      type: external_system\n",
        encoding="utf-8")
    outs = []
    for target in TARGETS:
        out = tmp_path / f"hostile-{target}"
        result = run_compile("render", "--arch", str(sidecar), "--target", target,
                             "--level", "2", "--out", str(out))
        assert result.returncode == 0, result.stderr
        outs.append(out.read_bytes())
    # determinism
    for i, target in enumerate(TARGETS):
        out2 = tmp_path / f"hostile2-{target}"
        run_compile("render", "--arch", str(sidecar), "--target", target,
                    "--level", "2", "--out", str(out2))
        assert out2.read_bytes() == outs[i]


def test_ticket_mode_golden():
    golden = (EXAMPLE / "tickets.md").read_text(encoding="utf-8")
    result = run_compile("tickets", "--arch", str(EXAMPLE_ARCH), "--out", "-")
    assert result.returncode == 0
    assert result.stdout == golden


def test_ticket_mode_exclusions(tmp_path):
    result = run_compile("tickets", "--arch", str(EXAMPLE_ARCH),
                         "--out", str(tmp_path / "t.md"))
    assert result.returncode == 0
    text = (tmp_path / "t.md").read_text(encoding="utf-8")
    assert "[SYS-PAY.CNT-API.CMP-WEBHOOK]" in text        # planned, empty plan_refs
    assert "[SYS-PAY.CNT-API.CMP-LEGACY]" not in text     # deprecated → skipped
    assert "[SYS-PAY.CNT-API.CMP-ROUTER]" not in text     # plan_refs non-empty → skipped
    assert "[REL-API-STRIPE-01] Implement Execute charge" in text


def test_duplicate_key_sidecar_rejected(tmp_path):
    sidecar = tmp_path / "dupkey.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-DUP\n"
        "  id: SYS-DUP2\n"
        "  name: Dup\n",
        encoding="utf-8")
    result = run_compile("render", "--arch", str(sidecar), "--target", "mermaid",
                         "--level", "1", "--out", str(tmp_path / "x"))
    assert result.returncode == 2
    assert "D4-E001" in result.stderr


def test_compiler_resolves_schema_from_any_cwd(tmp_path):
    """The compiler must work from outside the D4 checkout."""
    out = tmp_path / "outside.mmd"
    result = subprocess.run(
        [
            sys.executable,
            str(COMPILER),
            "render",
            "--arch",
            str(EXAMPLE_ARCH),
            "--target",
            "mermaid",
            "--level",
            "2",
            "--out",
            str(out),
        ],
        capture_output=True,
        text=True,
        cwd=str(tmp_path),
    )
    assert result.returncode == 0, result.stderr
    assert out.exists()


def test_scaffold_placeholders_report_one_friendly_compiler_error(tmp_path):
    sidecar = tmp_path / "system.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-{{NAME}}\n"
        "  name: Demo\n",
        encoding="utf-8",
    )
    result = run_compile("render", "--arch", str(sidecar), "--target", "mermaid",
                         "--level", "1", "--out", str(tmp_path / "x"))
    assert result.returncode == 2
    assert "D4-E008" in result.stderr
    assert "placeholder" in result.stderr.lower()


def test_structurizr_l1_deduplicates_person_with_multiple_relationships(tmp_path):
    sidecar = tmp_path / "system.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-PERSON\n"
        "  name: Person Test\n"
        "  containers:\n"
        "    - id: SYS-PERSON.CNT-APP\n"
        "      name: App\n"
        "      type: service\n"
        "  persons:\n"
        "    - id: PER-ANALYST\n"
        "      name: Analyst\n"
        "      type: external_person\n"
        "  relationships:\n"
        "    - id: REL-ANALYST-APP-01\n"
        "      source: PER-ANALYST\n"
        "      target: SYS-PERSON.CNT-APP\n"
        "      label: View\n"
        "    - id: REL-ANALYST-APP-02\n"
        "      source: PER-ANALYST\n"
        "      target: SYS-PERSON.CNT-APP\n"
        "      label: Edit\n",
        encoding="utf-8",
    )
    out = tmp_path / "L1.dsl"
    result = run_compile("render", "--arch", str(sidecar), "--target", "structurizr",
                         "--level", "1", "--out", str(out))
    assert result.returncode == 0, result.stderr
    text = out.read_text(encoding="utf-8")
    assert text.count("PER_ANALYST = person") == 1


def test_architecture_index_golden(tmp_path):
    out = tmp_path / "README.md"
    result = run_compile("render", "--arch", str(EXAMPLE_ARCH),
                         "--target", "architecture-index", "--level", "1",
                         "--out", str(out))
    assert result.returncode == 0, result.stderr
    golden = EXAMPLE / "diagrams" / "README.md"
    assert out.read_text(encoding="utf-8") == golden.read_text(encoding="utf-8")
    text = out.read_text(encoding="utf-8")
    assert "## System Context" in text
    assert "## Detailed views" in text
    assert "architecture-L2.md" in text


def test_architecture_index_requires_level_one(tmp_path):
    result = run_compile("render", "--arch", str(EXAMPLE_ARCH),
                         "--target", "architecture-index", "--level", "2",
                         "--out", str(tmp_path / "x"))
    assert result.returncode == 3
    assert "D4-E006" in result.stderr


def test_l3_focus_container_not_rendered_twice(tmp_path):
    mmd = tmp_path / "L3.mmd"
    assert run_compile(*render_args("mermaid", 3, mmd)).returncode == 0
    text = mmd.read_text(encoding="utf-8")
    assert "subgraph SYS_PAY_CNT_API[" in text
    assert "\n  SYS_PAY_CNT_API[\"" not in text

    puml = tmp_path / "L3.puml"
    assert run_compile(*render_args("plantuml", 3, puml)).returncode == 0
    text = puml.read_text(encoding="utf-8")
    assert "Container_Boundary(SYS_PAY_CNT_API" in text
    assert "\nContainer(SYS_PAY_CNT_API" not in text


def test_ticket_relationship_description_is_synthesized(tmp_path):
    result = run_compile("tickets", "--arch", str(EXAMPLE_ARCH), "--out", "-")
    assert result.returncode == 0
    assert "**Description:** Execute charge from SYS-PAY.CNT-API.CMP-ROUTER" in result.stdout
    assert "synchronous" in result.stdout


def test_markdown_page_has_human_readable_sections(tmp_path):
    out = tmp_path / "L2.md"
    assert run_compile(*render_args("markdown", 2, out)).returncode == 0
    text = out.read_text(encoding="utf-8")
    assert "## Overview" in text
    assert "## Diagram" in text
    assert "## Nodes" in text
    assert "## Relationships" in text
    assert "## Boundary crossings" in text
    assert "Payment Gateway API" in text


def test_ticket_ids_are_stable_and_unique():
    first = run_compile("tickets", "--arch", str(EXAMPLE_ARCH), "--out", "-")
    second = run_compile("tickets", "--arch", str(EXAMPLE_ARCH), "--out", "-")
    assert first.returncode == 0 and second.returncode == 0
    assert first.stdout == second.stdout
    ids = re.findall(r"^## (D4-T-[0-9A-F]{8})", first.stdout, re.MULTILINE)
    assert ids
    assert len(ids) == len(set(ids))
