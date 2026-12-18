"""Manifest writer/validator (SPEC.md section 8)."""
from __future__ import annotations

import json
import platform
from datetime import datetime
from importlib import metadata
from pathlib import Path

REQUIRED_FIELDS = [
    "dataset", "upstream_repo", "pinned_commit", "dataset_confidence", "track", "methods",
    "engine_versions", "python_version", "package_versions", "input_hashes",
    "calibration_file_hashes", "raw_match", "excluded", "bootstrap", "tie_tolerance",
    "budget", "created", "maintainer_disclosure",
]

MAINTAINER_DISCLOSURE = (
    "open-qem-bench is maintained by ZNEPro, the developer of the ZNEPro mitigation API, "
    "which is one of the methods under test. Datasets are independent third-party publications "
    "pinned by commit; metrics and reporting rules are fixed for all methods; losses are reported "
    "for every method, including ZNEPro."
)

TRACKED_PACKAGES = ["numpy", "scipy", "pyyaml", "qiskit", "mthree", "mitiq", "znepro"]


def package_versions() -> dict[str, str]:
    out = {}
    for p in TRACKED_PACKAGES:
        try:
            out[p] = metadata.version(p)
        except metadata.PackageNotFoundError:
            pass
    return out


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def validate(manifest: dict) -> list[str]:
    problems = [f"missing field: {f}" for f in REQUIRED_FIELDS if f not in manifest]
    if manifest.get("track") not in ("A", "B", None):
        problems.append(f"track must be A or B, got {manifest.get('track')!r}")
    for m in manifest.get("methods", []) or []:
        for k in ("name", "version", "track", "calibration_used"):
            if k not in m:
                problems.append(f"methods entry {m.get('name')!r} missing {k}")
    if manifest.get("maintainer_disclosure") and "ZNEPro" not in manifest["maintainer_disclosure"]:
        problems.append("maintainer_disclosure does not name the maintainer")
    return problems


def write(path: Path, manifest: dict) -> None:
    manifest.setdefault("python_version", platform.python_version())
    manifest.setdefault("package_versions", package_versions())
    path.write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n")
