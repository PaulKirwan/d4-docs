"""Repository layout guard for the agent-harness restructure."""

from __future__ import annotations

from conftest import REPO_ROOT

MOVED = {
    ".agents": "agents",
    ".windsurf": "windsurf",
    ".clinerules": "clinerules",
    ".roo": "roo",
    ".continue": "continue",
    ".junie": "junie",
    ".amazonq": "amazonq",
    ".kilocode": "kilocode",
}

ROOT_ENTRY_POINTS = [
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    "CONVENTIONS.md",
    ".aider.conf.yml",
    ".claude",
    ".cursor",
    ".github",
    ".opencode",
    "skills",
]


def test_long_tail_harnesses_live_under_integrations() -> None:
    for old, new in MOVED.items():
        assert not (REPO_ROOT / old).exists(), old
        assert (REPO_ROOT / "integrations" / "agent-harnesses" / new).is_dir(), new


def test_root_entry_points_remain_discoverable() -> None:
    for relative in ROOT_ENTRY_POINTS:
        assert (REPO_ROOT / relative).exists(), relative
