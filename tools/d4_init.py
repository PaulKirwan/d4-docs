#!/usr/bin/env python3
"""Scaffold a new D4 project.

Copies the D4 starter sidecar, docs, CI workflow, schema, compiler, linter,
document templates, and agent skill into a target directory. Existing files are
preserved unless --force is passed.

Usage:
    python3 tools/d4_init.py --target /path/to/project
    python3 tools/d4_init.py --target . --force
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def copy_file(src: Path, dst: Path, force: bool) -> tuple[bool, bool]:
    """Copy one file. Returns (copied, skipped_existing)."""
    if not src.is_file():
        return False, False
    if dst.exists() and not force:
        return False, True
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    return True, False


def copy_tree(src: Path, dst: Path, force: bool) -> tuple[int, int]:
    copied = skipped = 0
    if not src.is_dir():
        return copied, skipped
    for path in sorted(src.rglob("*")):
        if path.is_file():
            ok, skipped_existing = copy_file(path, dst / path.relative_to(src), force)
            copied += int(ok)
            skipped += int(skipped_existing)
    return copied, skipped


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="d4-init",
        description="Scaffold a new D4 project.",
    )
    parser.add_argument(
        "--target",
        default=".",
        help="target project directory (default: current directory)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="overwrite existing files",
    )
    parser.add_argument(
        "--no-skill",
        action="store_true",
        help="do not install the D4 agent skill",
    )
    args = parser.parse_args(argv)

    target = Path(args.target).expanduser().resolve()
    if target.exists() and not target.is_dir():
        print(f"[ERROR] target is not a directory: {target}", file=sys.stderr)
        return 2
    target.mkdir(parents=True, exist_ok=True)

    copied = skipped = 0

    # Project starter: sidecar, AGENTS.md, docs/architecture, CI, placeholders.
    c, s = copy_tree(REPO_ROOT / "templates" / "project", target, args.force)
    copied += c
    skipped += s

    # Document workflow templates.
    c, s = copy_tree(
        REPO_ROOT / "templates" / "documents",
        target / "templates" / "documents",
        args.force,
    )
    copied += c
    skipped += s

    # Vendored toolchain so the project works without installing D4.
    for name in ("d4_compile.py", "d4_model.py"):
        ok, skip = copy_file(
            REPO_ROOT / "tools" / name,
            target / "tools" / name,
            args.force,
        )
        copied += int(ok)
        skipped += int(skip)
    for name in ("d4-arch.schema.json", "CHANGELOG.md"):
        ok, skip = copy_file(
            REPO_ROOT / "schema" / name,
            target / "schema" / name,
            args.force,
        )
        copied += int(ok)
        skipped += int(skip)
    ok, skip = copy_file(REPO_ROOT / "d4_linter.py", target / "d4_linter.py", args.force)
    copied += int(ok)
    skipped += int(skip)

    # Deterministic project scripts.
    for name in ("compile-all.py", "check-doc-links.py", "check-determinism.py"):
        ok, skip = copy_file(
            REPO_ROOT / "scripts" / name,
            target / "scripts" / name,
            args.force,
        )
        copied += int(ok)
        skipped += int(skip)

    # Portable skill plus harness wrappers.
    if not args.no_skill:
        c, s = copy_tree(REPO_ROOT / "skills" / "d4", target / "skills" / "d4", args.force)
        copied += c
        skipped += s
        for harness in (".opencode", ".claude", ".agents"):
            wrapper = REPO_ROOT / harness / "skills" / "d4" / "SKILL.md"
            ok, skip = copy_file(
                wrapper,
                target / harness / "skills" / "d4" / "SKILL.md",
                args.force,
            )
            copied += int(ok)
            skipped += int(skip)

    print(f"D4 project scaffolded at {target}")
    print(f"  files copied: {copied}")
    if skipped:
        print(f"  existing files kept: {skipped} (use --force to overwrite)")
    print("\nNext steps:")
    print("  1. Replace the placeholders in system.arch.yaml.")
    print("  2. Compile every view with scripts/compile-all.py --arch system.arch.yaml.")
    print("  3. Run d4_linter.py against src/, tests/, and iac/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
