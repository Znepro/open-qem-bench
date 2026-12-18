"""Method adapter interface (SPEC.md section 5) and adapter loading."""
from __future__ import annotations

import importlib.util
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]


@dataclass
class Context:
    cache: Path                 # verified upstream checkout, cache/<slug>@<sha12>/
    dataset: str
    options: dict[str, Any] = field(default_factory=dict)


@dataclass
class MethodResult:
    values: dict[str, float]            # metric name -> mitigated value
    extra_shots: int = 0
    shot_multiplier: float = 1.0
    calibration_shots: int = 0
    qpu_seconds: float | None = None
    status: str = "ok"                  # ok | returned_raw | failed
    notes: str = ""


class Method:
    name: str = ""
    track: str = "A"
    version: str = ""

    def run(self, record, context: Context) -> MethodResult:  # pragma: no cover - interface
        raise NotImplementedError


def method_info(name: str) -> dict:
    return yaml.safe_load((ROOT / "methods" / name / "method.yaml").read_text())


def load_method(name: str) -> Method:
    path = ROOT / "methods" / name / "adapter.py"
    if not path.exists():
        raise SystemExit(f"unknown method {name!r}; available: {', '.join(available_methods())}")
    spec = importlib.util.spec_from_file_location(f"oqemb_method_{name.replace('-', '_')}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.Method()


def available_methods() -> list[str]:
    return sorted(p.parent.name for p in (ROOT / "methods").glob("*/method.yaml"))
