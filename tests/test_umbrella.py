"""Umbrella CLI delegation tests (v1.4)."""

from __future__ import annotations

from pathlib import Path

from conftest import EXAMPLE, run_d4


def test_help_lists_commands() -> None:
    result = run_d4("--help")
    assert result.returncode == 0
    for command in ("render", "lint", "diff", "registry verify", "ewp",
                    "contracts", "evidence"):
        assert command in result.stdout


def test_version_reports_the_generator() -> None:
    result = run_d4("--version")
    assert result.returncode == 0
    assert result.stdout.strip().startswith("d4-compiler/")


def test_render_delegates(tmp_path: Path) -> None:
    out = tmp_path / "L1.mmd"
    result = run_d4(
        "render", "--arch", str(EXAMPLE / "system.arch.yaml"),
        "--target", "mermaid", "--level", "1", "--out", str(out),
    )
    assert result.returncode == 0, result.stderr
    assert out.is_file()


def test_lint_delegates() -> None:
    result = run_d4(
        "lint", "--arch", str(EXAMPLE / "system.arch.yaml"),
        "--src", str(EXAMPLE / "src"),
        "--tests", str(EXAMPLE / "tests"),
        "--iac", str(EXAMPLE / "iac"),
        "--json",
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_ewp_list_delegates() -> None:
    result = run_d4(
        "ewp", "list", "--ewp", str(EXAMPLE / "payment.ewp.yaml"), "--json",
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "EWP-PAY-API-01" in result.stdout


def test_diff_delegates() -> None:
    arch = EXAMPLE / "system.arch.yaml"
    result = run_d4("diff", "--before", str(arch), "--after", str(arch))
    assert result.returncode == 0, result.stdout + result.stderr


def test_unknown_command_exits_2() -> None:
    result = run_d4("frobnicate")
    assert result.returncode == 2
