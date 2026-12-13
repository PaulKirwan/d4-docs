"""High-density readability fixtures and D4-L057 tests."""

from __future__ import annotations

from pathlib import Path

import yaml

from conftest import lint_json, run_compile, run_linter


def write_model(tmp_path: Path, model: dict, name: str = "system.arch.yaml") -> Path:
    path = tmp_path / name
    path.write_text(yaml.safe_dump(model, sort_keys=False), encoding="utf-8")
    return path


def compile_drawio(arch: Path, level: int, focus: str | None = None) -> Path:
    out = arch.parent / f"L{level}.drawio"
    args = [
        "render", "--arch", str(arch), "--target", "drawio",
        "--level", str(level), "--out", str(out),
    ]
    if focus:
        args += ["--focus", focus]
    result = run_compile(*args)
    assert result.returncode == 0, result.stderr
    return out


def lint(arch: Path):
    return run_linter("--arch", str(arch), "--json")


def density(arch: Path) -> list[dict]:
    result = lint(arch)
    return [
        d for d in lint_json(result)["diagnostics"] if d["code"] == "D4-L057"
    ]


def high_density_l2() -> dict:
    system_id = "SYS-DENSE"
    containers = []
    for index in range(25):
        containers.append({
            "id": f"{system_id}.CNT-C{index:02d}",
            "name": f"Container {index:02d}",
            "type": "service",
            "status": "planned",
        })
    externals = [
        {
            "id": f"EXT-E{index}",
            "name": f"External {index}",
            "type": "external_system",
        }
        for index in range(5)
    ]
    persons = [
        {
            "id": f"PER-P{index}",
            "name": f"Person {index}",
            "type": "internal_person",
        }
        for index in range(3)
    ]
    relationships = []
    for index in range(25):
        nxt = (index + 1) % 25
        relationships.append({
            "id": f"REL-C{index:02d}-C{nxt:02d}-01",
            "source": f"{system_id}.CNT-C{index:02d}",
            "target": f"{system_id}.CNT-C{nxt:02d}",
            "label": "Call",
            "status": "planned",
        })
    for index in range(25):
        ext = index % 5
        seq = index // 5 + 1
        relationships.append({
            "id": f"REL-C{index:02d}-E{ext}-{seq:02d}",
            "source": f"{system_id}.CNT-C{index:02d}",
            "target": f"EXT-E{ext}",
            "label": "Use",
            "status": "planned",
        })
    for person in range(3):
        for offset in range(14):
            container = (person * 14 + offset) % 25
            relationships.append({
                "id": f"REL-P{person}-C{container:02d}-01",
                "source": f"PER-P{person}",
                "target": f"{system_id}.CNT-C{container:02d}",
                "label": "Operate",
                "status": "planned",
            })
    return {
        "schema_version": "1.0",
        "system": {
            "id": system_id,
            "name": "Dense L2",
            "render_targets": [{
                "format": "drawio",
                "output": "L2.drawio",
                "zoom_level": 2,
            }],
            "containers": containers,
            "externals": externals,
            "persons": persons,
            "relationships": relationships,
        },
    }


def l3_model(containers: int, components: int) -> dict:
    system_id = "SYS-L3"
    cnts = []
    for index in range(containers):
        cnt = {
            "id": f"{system_id}.CNT-C{index:02d}",
            "name": f"Container {index:02d}",
            "type": "service",
            "status": "planned",
        }
        if index == 0 and components:
            cnt["components"] = [
                {
                    "id": f"{system_id}.CNT-C00.CMP-{chr(65 + comp)}",
                    "name": f"Component {comp}",
                    "type": "module",
                    "status": "planned",
                }
                for comp in range(components)
            ]
        cnts.append(cnt)
    relationships = []
    for index in range(1, containers):
        relationships.append({
            "id": f"REL-C00-C{index:02d}-01",
            "source": f"{system_id}.CNT-C00",
            "target": f"{system_id}.CNT-C{index:02d}",
            "label": "Call",
            "status": "planned",
        })
    if components >= 2:
        relationships.append({
            "id": "REL-C00-C00-01",
            "source": f"{system_id}.CNT-C00.CMP-A",
            "target": f"{system_id}.CNT-C00.CMP-B",
            "label": "Dispatch",
            "status": "planned",
        })
    relationships.append({
        "id": "REL-X-C00-01",
        "source": "EXT-X",
        "target": f"{system_id}.CNT-C00",
        "label": "Monitor",
        "status": "planned",
    })
    return {
        "schema_version": "1.0",
        "system": {
            "id": system_id,
            "name": "L3 Fixture",
            "render_targets": [{
                "format": "drawio",
                "output": "L3.drawio",
                "zoom_level": 3,
                "focus": f"{system_id}.CNT-C00",
            }],
            "containers": cnts,
            "externals": [{
                "id": "EXT-X",
                "name": "External",
                "type": "external_system",
            }],
            "relationships": relationships,
        },
    }


def test_high_density_l2_fails_readability_budget(tmp_path: Path) -> None:
    arch = write_model(tmp_path, high_density_l2())
    compile_drawio(arch, 2)
    findings = density(arch)
    assert findings
    assert any(d["severity"] == "error" for d in findings)


def test_l3_agents_view_fits_budget(tmp_path: Path) -> None:
    arch = write_model(tmp_path, l3_model(9, 4))
    compile_drawio(arch, 3, "SYS-L3.CNT-C00")
    assert density(arch) == []


def test_l3_telemetry_view_warns(tmp_path: Path) -> None:
    arch = write_model(tmp_path, l3_model(20, 1))
    compile_drawio(arch, 3, "SYS-L3.CNT-C00")
    findings = density(arch)
    assert any(d["severity"] == "warning" for d in findings)
    assert not any(d["severity"] == "error" for d in findings)
