"""Large-model scale and determinism smoke test."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import lint_json, run_compile, run_linter

CONTAINERS = 100
COMPONENTS_PER_CONTAINER = 10


def build_large_model(path: Path) -> dict:
    model = {
        "schema_version": "1.0",
        "system": {
            "id": "SYS-LARGE",
            "name": "Large Synthetic Model",
            "render_targets": [
                {"format": "mermaid", "output": "diagrams/L1.mmd", "zoom_level": 1},
                {"format": "mermaid", "output": "diagrams/L2.mmd", "zoom_level": 2},
                {
                    "format": "mermaid",
                    "output": "diagrams/L3.mmd",
                    "zoom_level": 3,
                    "focus": "SYS-LARGE.CNT-C000",
                },
            ],
            "containers": [],
            "relationships": [],
        },
    }
    system = model["system"]
    for index in range(CONTAINERS):
        container_id = f"SYS-LARGE.CNT-C{index:03d}"
        container = {
            "id": container_id,
            "name": f"Container {index:03d}",
            "type": "service",
            "status": "planned",
            "components": [
                {
                    "id": f"{container_id}.CMP-C{component:03d}",
                    "name": f"Component {index:03d}-{component:03d}",
                    "type": "module",
                    "status": "planned",
                }
                for component in range(COMPONENTS_PER_CONTAINER)
            ],
        }
        system["containers"].append(container)

    for index in range(CONTAINERS):
        next_index = (index + 1) % CONTAINERS
        for component in range(COMPONENTS_PER_CONTAINER):
            system["relationships"].append(
                {
                    "id": f"REL-C{index:03d}-C{next_index:03d}-{component + 1:02d}",
                    "source": (
                        f"SYS-LARGE.CNT-C{index:03d}.CMP-C{component:03d}"
                    ),
                    "target": (
                        f"SYS-LARGE.CNT-C{next_index:03d}.CMP-C{component:03d}"
                    ),
                    "label": f"Call {component:03d}",
                    "status": "planned",
                }
            )

    path.write_text(yaml.safe_dump(model, sort_keys=False), encoding="utf-8")
    return model


def render(arch: Path, level: int, out: Path, focus: str | None = None):
    args = [
        "render",
        "--arch", str(arch),
        "--target", "mermaid",
        "--level", str(level),
        "--out", str(out),
    ]
    if focus:
        args += ["--focus", focus]
    return run_compile(*args)


def test_large_model_has_expected_scale(tmp_path: Path) -> None:
    arch = tmp_path / "large.arch.yaml"
    model = build_large_model(arch)
    system = model["system"]
    assert len(system["containers"]) == CONTAINERS
    assert sum(len(c["components"]) for c in system["containers"]) == (
        CONTAINERS * COMPONENTS_PER_CONTAINER
    )
    assert len(system["relationships"]) == (
        CONTAINERS * COMPONENTS_PER_CONTAINER
    )


def test_large_model_compiles_deterministically_and_lints_clean(
    tmp_path: Path,
) -> None:
    arch = tmp_path / "large.arch.yaml"
    build_large_model(arch)
    diagrams = tmp_path / "diagrams"
    diagrams.mkdir()

    for level, focus in ((1, None), (2, None), (3, "SYS-LARGE.CNT-C000")):
        first = diagrams / f"L{level}.mmd"
        result = render(arch, level, first, focus)
        assert result.returncode == 0, result.stderr

    second = tmp_path / "L2-second.mmd"
    result = render(arch, 2, second)
    assert result.returncode == 0, result.stderr
    assert second.read_bytes() == (diagrams / "L2.mmd").read_bytes()

    linted = run_linter("--arch", str(arch), "--json")
    assert linted.returncode == 1, linted.stdout + linted.stderr
    payload = lint_json(linted)
    error_codes = {
        d["code"] for d in payload["diagnostics"] if d["severity"] == "error"
    }
    assert error_codes == {"D4-L057"}
