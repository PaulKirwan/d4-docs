"""Linter tests: registry, orphans/ghosts, diagrams, drift, boundary audit (T-3.7, T-4.3)."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "tools"))
sys.path.insert(0, str(REPO_ROOT))

from conftest import (  # noqa: E402
    EXAMPLE, EXAMPLE_ARCH, NEGATIVE, REPO_ROOT, SCHEMA,
    annotation_dir, error_codes, header_hash_swapped, lint_json, run_compile,
    run_linter,
)

from d4_linter import duplicate_dsl_declarations  # noqa: E402


def lint(arch, tmp_path, *, src=None, tests=None, iac=None, extra=()):
    args = ["--arch", str(arch), "--schema", str(SCHEMA), "--json"]
    if src:
        args += ["--src", str(src)]
    if tests:
        args += ["--tests", str(tests)]
    if iac:
        args += ["--iac", str(iac)]
    args += list(extra)
    return run_linter(*args)


def test_positive_example_passes():
    result = run_linter(
        "--arch", str(EXAMPLE_ARCH),
        "--src", str(EXAMPLE / "src"),
        "--tests", str(EXAMPLE / "tests"),
        "--iac", str(EXAMPLE / "iac"),
        "--json")
    payload = lint_json(result)
    assert payload["status"] == "pass", payload["diagnostics"]
    assert error_codes(result) == []
    assert result.returncode == 0


def test_orphan_node_and_relationship(tmp_path):
    # only the container is annotated → the relationship stays an orphan
    src = annotation_dir(tmp_path, ["SYS-NEG2.CNT-APP", "SYS-NEG2.CNT-DB"])
    result = lint(NEGATIVE / "orphan-rel.arch.yaml", tmp_path, src=src)
    assert error_codes(result) == ["D4-L012"]

    src = annotation_dir(tmp_path, ["SYS-NEG.CNT-LONELY"])
    result = lint(NEGATIVE / "orphan-node.arch.yaml", tmp_path, src=src)
    assert error_codes(result) == []  # annotated → clean (planned/deprecated-style exemption n/a)

    # nothing annotated → the container itself is the orphan
    result = lint(NEGATIVE / "orphan-node.arch.yaml", tmp_path)
    assert error_codes(result) == ["D4-L011"]


def test_planned_and_deprecated_are_exempt(tmp_path):
    src = annotation_dir(tmp_path, ["SYS-PAY.CNT-API", "SYS-PAY.CNT-LEDGER",
                                    "SYS-PAY.CNT-EVENTS", "SYS-PAY.CNT-CACHE"])
    rels = ["REL-API-LEDGER-01", "REL-API-STRIPE-01", "REL-API-EVENTS-01",
            "REL-API-CACHE-01", "REL-OPERATOR-API-01"]
    src2 = annotation_dir(tmp_path, [], rels)
    # merge: one annotation dir covering nodes and rels
    combined = tmp_path / "combined-src"
    combined.mkdir()
    (combined / "annot.go").write_text(
        "\n".join(f"// @arch-id: {i}" for i in
                  ["SYS-PAY.CNT-API", "SYS-PAY.CNT-LEDGER", "SYS-PAY.CNT-EVENTS",
                   "SYS-PAY.CNT-CACHE", "SYS-PAY.CNT-API.CMP-ROUTER"]) + "\n" +
        "\n".join(f"// @arch-rel: {r}" for r in rels) + "\n", encoding="utf-8")
    result = lint(EXAMPLE_ARCH, tmp_path, src=combined, tests=EXAMPLE / "tests",
                  iac=EXAMPLE / "iac")
    assert error_codes(result) == []
    # CMP-WEBHOOK (planned) and CMP-LEGACY (deprecated) need no annotation:
    # the run above already proves it — no L011/L012 for them.


def test_ghost_node_and_relationship(tmp_path):
    src = annotation_dir(tmp_path, ["SYS-NEG.CNT-LONELY", "SYS-GHOST.CNT-NOPE"])
    result = lint(NEGATIVE / "orphan-node.arch.yaml", tmp_path, src=src)
    assert error_codes(result) == ["D4-L013"]

    src = annotation_dir(tmp_path, ["SYS-NEG2.CNT-APP", "SYS-NEG2.CNT-DB"],
                         ["REL-APP-DB-01", "REL-GHOST-GHOST-99"])
    result = lint(NEGATIVE / "orphan-rel.arch.yaml", tmp_path, src=src)
    assert error_codes(result) == ["D4-L014"]


def test_ext_and_per_annotations_are_not_ghosts(tmp_path):
    src = annotation_dir(tmp_path, ["SYS-NEG.CNT-LONELY", "EXT-STRIPE", "PER-OPERATOR",
                                    "SYS-PAY"])
    result = lint(NEGATIVE / "orphan-node.arch.yaml", tmp_path, src=src)
    assert error_codes(result) == []


def test_duplicate_id_across_sidecars(tmp_path):
    base = (NEGATIVE / "orphan-node.arch.yaml").read_text(encoding="utf-8")
    a = tmp_path / "dup-a.arch.yaml"
    b = tmp_path / "dup-b.arch.yaml"
    a.write_text(base, encoding="utf-8")
    b.write_text(base.replace("SYS-NEG\n", "SYS-NEG-B\n"), encoding="utf-8")
    result = lint(a, tmp_path, extra=["--arch", str(b)])
    assert "D4-L001" in error_codes(result)


def test_unresolved_endpoint_and_self_edge(tmp_path):
    result = lint(NEGATIVE / "unresolved-endpoint.arch.yaml", tmp_path)
    assert "D4-L004" in error_codes(result)
    result = lint(NEGATIVE / "self-edge.arch.yaml", tmp_path)
    assert "D4-L004" in error_codes(result)


def test_duplicate_code_isolated(tmp_path):
    """Schema-invalid fixtures fail with exactly the intended code."""
    for fixture, code in [
        ("bad-enum.arch.yaml", "D4-L003"),
        ("unknown-field.arch.yaml", "D4-L003"),
        ("l3-no-focus.arch.yaml", "D4-L003"),
        ("focus-on-l2.arch.yaml", "D4-L003"),
        ("unsupported-target.arch.yaml", "D4-L003"),
        ("status-on-ext.arch.yaml", "D4-L003"),
        ("schema-major.arch.yaml", "D4-L023"),
    ]:
        result = lint(NEGATIVE / fixture, tmp_path)
        errs = error_codes(result)
        assert errs == [code], (fixture, errs)


def test_stale_artifact_fails_drift(tmp_path):
    work = tmp_path / "stale"
    shutil.copytree(EXAMPLE, work)
    stale = work / "diagrams" / "architecture-L2.mmd"
    stale.write_text(header_hash_swapped(
        "", stale.read_text(encoding="utf-8")), encoding="utf-8")
    result = lint(work / "system.arch.yaml", tmp_path,
                  src=work / "src", tests=work / "tests", iac=work / "iac")
    assert "D4-L021" in error_codes(result)
    # the other artifacts still verify, so drift is the only error
    assert set(error_codes(result)) == {"D4-L021"}


def test_malformed_header_fails(tmp_path):
    work = tmp_path / "malformed"
    shutil.copytree(EXAMPLE, work)
    target = work / "diagrams" / "architecture-L1.mmd"
    target.write_text(target.read_text(encoding="utf-8").replace(
        "%% d4-generated:", "%% something-else:"), encoding="utf-8")
    result = lint(work / "system.arch.yaml", tmp_path,
                  src=work / "src", tests=work / "tests", iac=work / "iac")
    assert "D4-L020" in error_codes(result)


def test_missing_artifact_fails(tmp_path):
    work = tmp_path / "missing"
    shutil.copytree(EXAMPLE, work)
    (work / "diagrams" / "architecture-L1.mmd").unlink()
    result = lint(work / "system.arch.yaml", tmp_path,
                  src=work / "src", tests=work / "tests", iac=work / "iac")
    assert "D4-L020" in error_codes(result)


def test_fresh_clone_mtime_does_not_false_fail(tmp_path):
    """Restore artifacts with an old mtime: the content hash is authoritative."""
    work = tmp_path / "fresh"
    shutil.copytree(EXAMPLE, work)
    for artifact in (work / "diagrams").iterdir():
        os.utime(artifact, (0, 0))  # epoch mtime, older than the sidecar
    result = lint(work / "system.arch.yaml", tmp_path,
                  src=work / "src", tests=work / "tests", iac=work / "iac")
    payload = lint_json(result)
    assert payload["status"] == "pass"
    assert not any(d["code"] == "D4-L021" for d in payload["diagnostics"])


def test_boundary_audit_changed_files(tmp_path):
    changed_list = tmp_path / "changed.txt"
    changed_list.write_text(f"{EXAMPLE_ARCH}\n", encoding="utf-8")
    result = run_linter(
        "--arch", str(EXAMPLE_ARCH), "--src", str(EXAMPLE / "src"),
        "--tests", str(EXAMPLE / "tests"), "--iac", str(EXAMPLE / "iac"),
        "--changed-files", str(changed_list), "--fail-on-boundary", "--json",
        env={"D4_PR_LABELS": ""})
    assert "D4-L030" in error_codes(result)
    assert result.returncode == 1

    # with the security label the change is approved
    result = run_linter(
        "--arch", str(EXAMPLE_ARCH), "--src", str(EXAMPLE / "src"),
        "--tests", str(EXAMPLE / "tests"), "--iac", str(EXAMPLE / "iac"),
        "--changed-files", str(changed_list), "--fail-on-boundary", "--json",
        env={"D4_PR_LABELS": "bug,security-reviewed"})
    assert "D4-L030" not in error_codes(result)
    assert result.returncode == 0

    # unchanged sidecar → no boundary finding
    untouched = tmp_path / "untouched.txt"
    untouched.write_text("src/other.py\n", encoding="utf-8")
    result = run_linter(
        "--arch", str(EXAMPLE_ARCH), "--src", str(EXAMPLE / "src"),
        "--tests", str(EXAMPLE / "tests"), "--iac", str(EXAMPLE / "iac"),
        "--changed-files", str(untouched), "--fail-on-boundary", "--json")
    assert not any(d["code"].startswith("D4-L03") for d in lint_json(result)["diagnostics"])


def test_boundary_audit_base_ref(tmp_path):
    """Build a tiny git repo where a cross-boundary rel is added after HEAD."""
    repo = tmp_path / "repo"
    repo.mkdir()
    def git(*args):
        subprocess.run(["git", "-C", str(repo), *args], check=True,
                       capture_output=True)

    git("init", "-q")
    git("config", "user.email", "t@example.com")
    git("config", "user.name", "t")
    base_sidecar = (
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-BA\n"
        "  name: BA\n"
        "  containers:\n"
        "    - id: SYS-BA.CNT-APP\n"
        "      name: App\n"
        "      type: service\n"
        "      plan_refs: [\"T-1\"]\n")
    (repo / "system.arch.yaml").write_text(base_sidecar, encoding="utf-8")
    (repo / "src").mkdir()
    (repo / "src" / "a.go").write_text(
        "// @arch-id: SYS-BA.CNT-APP\n// @arch-rel: REL-APP-PSP-01\n",
        encoding="utf-8")
    git("add", ".")
    git("commit", "-qm", "base")

    # add a cross-boundary relationship (unstaged → visible in git diff HEAD)
    changed = base_sidecar + (
        "  externals:\n"
        "    - id: EXT-PSP\n"
        "      name: PSP\n"
        "      type: external_saas\n"
        "  relationships:\n"
        "    - id: REL-APP-PSP-01\n"
        "      source: SYS-BA.CNT-APP\n"
        "      target: EXT-PSP\n"
        "      label: Charge\n"
        "      data_classification: \"restricted: PII\"\n"
        "      plan_refs: [\"T-1\"]\n")
    (repo / "system.arch.yaml").write_text(changed, encoding="utf-8")

    result = run_linter(
        "--arch", str(repo / "system.arch.yaml"), "--src", str(repo / "src"),
        "--base-ref", "HEAD", "--fail-on-boundary", "--json",
        env={"D4_PR_LABELS": ""})
    assert "D4-L030" in error_codes(result)


def test_strict_tickets_flag(tmp_path):
    src = annotation_dir(tmp_path, ["SYS-NEG.CNT-LONELY"])
    result = lint(NEGATIVE / "orphan-node.arch.yaml", tmp_path, src=src,
                  extra=["--strict-tickets"])
    assert error_codes(result) == []
    assert result.returncode == 1  # L010 advisory escalates


def test_no_diff_input_lists_flows_but_passes():
    result = run_linter(
        "--arch", str(EXAMPLE_ARCH), "--src", str(EXAMPLE / "src"),
        "--tests", str(EXAMPLE / "tests"), "--iac", str(EXAMPLE / "iac"), "--json")
    assert result.returncode == 0
    codes_seen = [d["code"] for d in lint_json(result)["diagnostics"]]
    assert "D4-L031" in codes_seen  # declared flow reported for review


def test_hostile_labels_in_diagram_checks(tmp_path):
    """Compiled artifacts with hostile labels must still lint clean."""
    sidecar = tmp_path / "hostile.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-HOST\n"
        "  name: 'Hostile & <b>Bold</b> 😀'\n"
        "  render_targets:\n"
        "    - format: mermaid\n"
        "      output: host-l2.mmd\n"
        "      zoom_level: 2\n"
        "  containers:\n"
        "    - id: SYS-HOST.CNT-APP\n"
        "      name: 'Back\\slash <i>it</i>'\n"
        "      type: service\n"
        "      plan_refs: [\"T-1\"]\n"
        "  externals:\n"
        "    - id: EXT-PARTNER\n"
        "      name: 'Partner & Co <x>'\n"
        "      type: external_system\n"
        "  relationships:\n"
        "    - id: REL-APP-PARTNER-01\n"
        "      source: SYS-HOST.CNT-APP\n"
        "      target: EXT-PARTNER\n"
        "      label: 'Quote \" & <tag>'\n"
        "      plan_refs: [\"T-1\"]\n",
        encoding="utf-8")
    from conftest import run_compile
    result = run_compile("render", "--arch", str(sidecar), "--target", "mermaid",
                         "--level", "2", "--out", str(tmp_path / "host-l2.mmd"))
    assert result.returncode == 0, result.stderr
    src = tmp_path / "src"
    src.mkdir()
    (src / "a.go").write_text(
        "// @arch-id: SYS-HOST.CNT-APP\n// @arch-rel: REL-APP-PARTNER-01\n",
        encoding="utf-8")
    result = lint(sidecar, tmp_path, src=src)
    assert error_codes(result) == [], lint_json(result)["diagnostics"]


def test_scaffold_placeholders_report_one_friendly_error(tmp_path):
    sidecar = tmp_path / "system.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-{{NAME}}\n"
        "  name: Demo\n",
        encoding="utf-8",
    )
    result = run_linter("--arch", str(sidecar), "--src", str(tmp_path),
                        "--tests", str(tmp_path), "--iac", str(tmp_path), "--json")
    assert result.returncode == 1
    assert error_codes(result) == ["D4-L008"]
    assert "placeholder" in result.stdout.lower()


def _empty_sidecar(tmp_path: Path) -> Path:
    sidecar = tmp_path / "system.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-TEST\n"
        "  name: Test\n",
        encoding="utf-8",
    )
    return sidecar


def test_documentation_files_do_not_create_ghost_annotations(tmp_path):
    sidecar = _empty_sidecar(tmp_path)
    src = tmp_path / "src"
    src.mkdir()
    (src / "README.md").write_text(
        "# Source\n\nExample: `@arch-id: SYS-GHOST.CNT-X`\n",
        encoding="utf-8",
    )
    result = run_linter("--arch", str(sidecar), "--src", str(src),
                        "--tests", str(src), "--iac", str(src), "--json")
    payload = lint_json(result)
    assert payload["status"] == "pass", payload["diagnostics"]


def test_text_output_includes_pathless_ghost_diagnostics(tmp_path):
    sidecar = _empty_sidecar(tmp_path)
    src = tmp_path / "src"
    src.mkdir()
    ghost = src / "bad.py"
    ghost.write_text("# @arch-id: SYS-GHOST.CNT-X\n", encoding="utf-8")

    result = run_linter("--arch", str(sidecar), "--src", str(src),
                        "--tests", str(src), "--iac", str(src))
    assert result.returncode == 1
    assert "D4-L013" in result.stdout
    assert str(ghost) in result.stdout
    assert "other findings" in result.stdout


def test_structurizr_duplicate_declarations_are_detected():
    text = """
    model {
      PER_ANALYST = person "Analyst"
      PER_ANALYST = person "Analyst again"
      SYS_DATA = softwareSystem "Data"
    }
    """
    assert duplicate_dsl_declarations(text) == ["PER_ANALYST"]


def test_linter_rejects_duplicate_structurizr_declaration(tmp_path):
    sidecar = tmp_path / "system.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-DUP-DSL\n"
        "  name: Duplicate DSL\n"
        "  render_targets:\n"
        '    - format: "structurizr"\n'
        '      output: "L1.dsl"\n'
        "      zoom_level: 1\n",
        encoding="utf-8",
    )
    artifact = tmp_path / "L1.dsl"
    assert run_compile("render", "--arch", str(sidecar), "--target", "structurizr",
                       "--level", "1", "--out", str(artifact)).returncode == 0
    text = artifact.read_text(encoding="utf-8")
    dup = '    SYS_DUP_DSL = softwareSystem "[SYS-DUP-DSL] Duplicate" "" "d4-system"\n'
    artifact.write_text(text.replace("  model {\n", "  model {\n" + dup), encoding="utf-8")

    result = run_linter("--arch", str(sidecar), "--src", str(tmp_path),
                        "--tests", str(tmp_path), "--iac", str(tmp_path), "--json")
    assert "D4-L009" in error_codes(result)


def test_markdown_broken_link_is_reported(tmp_path):
    sidecar = tmp_path / "system.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-LINK\n"
        "  name: Link Test\n"
        "  render_targets:\n"
        '    - format: "markdown"\n'
        '      output: "L1.md"\n'
        "      zoom_level: 1\n",
        encoding="utf-8",
    )
    artifact = tmp_path / "L1.md"
    assert run_compile("render", "--arch", str(sidecar), "--target", "markdown",
                       "--level", "1", "--out", str(artifact)).returncode == 0
    artifact.write_text(
        artifact.read_text(encoding="utf-8") + "\n[missing](does-not-exist.md)\n",
        encoding="utf-8",
    )
    result = run_linter("--arch", str(sidecar), "--src", str(tmp_path),
                        "--tests", str(tmp_path), "--iac", str(tmp_path), "--json")
    assert "D4-L044" in error_codes(result)


def test_architecture_index_missing_target_is_reported(tmp_path):
    sidecar = tmp_path / "system.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-INDEX\n"
        "  name: Index Test\n"
        "  render_targets:\n"
        '    - format: "markdown"\n'
        '      output: "L1.md"\n'
        "      zoom_level: 1\n"
        '    - format: "architecture-index"\n'
        '      output: "README.md"\n'
        "      zoom_level: 1\n",
        encoding="utf-8",
    )
    l1 = tmp_path / "L1.md"
    assert run_compile("render", "--arch", str(sidecar), "--target", "markdown",
                       "--level", "1", "--out", str(l1)).returncode == 0
    index = tmp_path / "README.md"
    assert run_compile("render", "--arch", str(sidecar), "--target",
                       "architecture-index", "--level", "1",
                       "--out", str(index)).returncode == 0
    text = index.read_text(encoding="utf-8")
    index.write_text(text.replace("[System Context — markdown](L1.md)", "L1 page removed"),
                     encoding="utf-8")
    result = run_linter("--arch", str(sidecar), "--src", str(tmp_path),
                        "--tests", str(tmp_path), "--iac", str(tmp_path), "--json")
    assert "D4-L045" in error_codes(result)


def test_isolated_model_component_warns(tmp_path):
    sidecar = tmp_path / "system.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-ISO\n"
        "  name: Isolated\n"
        "  containers:\n"
        "    - id: SYS-ISO.CNT-APP\n"
        "      name: App\n"
        "      type: service\n"
        "      status: planned\n"
        "      components:\n"
        "        - id: SYS-ISO.CNT-APP.CMP-FLOAT\n"
        "          name: Floating\n"
        "          type: module\n"
        "          status: planned\n",
        encoding="utf-8",
    )
    result = run_linter("--arch", str(sidecar), "--src", str(tmp_path),
                        "--tests", str(tmp_path), "--iac", str(tmp_path), "--json")
    payload = lint_json(result)
    assert payload["status"] == "pass"
    assert any(d["code"] == "D4-L046" for d in payload["diagnostics"])


def test_l046_container_is_not_warned_when_components_are_wired(tmp_path):
    sidecar = tmp_path / "system.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-WIRED\n"
        "  name: Wired\n"
        "  containers:\n"
        "    - id: SYS-WIRED.CNT-APP\n"
        "      name: App\n"
        "      type: service\n"
        "      status: planned\n"
        "      components:\n"
        "        - id: SYS-WIRED.CNT-APP.CMP-WORKER\n"
        "          name: Worker\n"
        "          type: module\n"
        "          status: planned\n"
        "  externals:\n"
        "    - id: EXT-TARGET\n"
        "      name: Target\n"
        "      type: external_system\n"
        "  relationships:\n"
        "    - id: REL-WORKER-TARGET-01\n"
        "      source: SYS-WIRED.CNT-APP.CMP-WORKER\n"
        "      target: EXT-TARGET\n"
        "      label: Send\n"
        "      status: planned\n",
        encoding="utf-8",
    )
    result = run_linter("--arch", str(sidecar), "--src", str(tmp_path),
                        "--tests", str(tmp_path), "--iac", str(tmp_path), "--json")
    payload = lint_json(result)
    assert payload["status"] == "pass"
    assert not any(d["code"] == "D4-L046" for d in payload["diagnostics"])


def test_l046_container_is_warned_when_components_are_also_unwired(tmp_path):
    sidecar = tmp_path / "system.arch.yaml"
    sidecar.write_text(
        'schema_version: "1.0"\n'
        "system:\n"
        "  id: SYS-HOLLOW\n"
        "  name: Hollow\n"
        "  containers:\n"
        "    - id: SYS-HOLLOW.CNT-APP\n"
        "      name: App\n"
        "      type: service\n"
        "      status: planned\n"
        "      components:\n"
        "        - id: SYS-HOLLOW.CNT-APP.CMP-WORKER\n"
        "          name: Worker\n"
        "          type: module\n"
        "          status: planned\n",
        encoding="utf-8",
    )
    result = run_linter("--arch", str(sidecar), "--src", str(tmp_path),
                        "--tests", str(tmp_path), "--iac", str(tmp_path), "--json")
    payload = lint_json(result)
    messages = [d["message"] for d in payload["diagnostics"] if d["code"] == "D4-L046"]
    assert any("container SYS-HOLLOW.CNT-APP" in m for m in messages)
    assert any("component SYS-HOLLOW.CNT-APP.CMP-WORKER" in m for m in messages)


def test_iac_rel_annotation_is_scanned(tmp_path):
    """057 item 5: @arch-rel in IaC files counts (was src/tests only)."""
    work = tmp_path / "iacrel"
    shutil.copytree(EXAMPLE, work)
    flows = work / "src" / "flows.go"
    text = flows.read_text(encoding="utf-8")
    flows.write_text(
        text.replace("// @arch-rel: REL-OPERATOR-API-01\n", ""),
        encoding="utf-8")
    tests = work / "tests" / "flows_test.go"
    tests.write_text(
        tests.read_text(encoding="utf-8").replace(
            "Test_REL_OPERATOR_API_01_ReviewPaymentExceptions",
            "Test_ReviewPaymentExceptions"),
        encoding="utf-8")
    (work / "iac" / "rel.tf").write_text(
        '# @arch-rel: REL-OPERATOR-API-01\nresource "null_resource" "x" {}\n',
        encoding="utf-8")
    result = lint(work / "system.arch.yaml", tmp_path,
                  src=work / "src", tests=work / "tests", iac=work / "iac")
    payload = lint_json(result)
    assert not any(
        d["code"] == "D4-L012" and "REL-OPERATOR-API-01" in d["message"]
        for d in payload["diagnostics"]), payload["diagnostics"]
