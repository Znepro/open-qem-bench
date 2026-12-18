#!/usr/bin/env python3
"""Check a run folder against the submission rules (SPEC.md sections 8 and 11).

    python scripts/check_submission.py runs/<run_folder> [--check-report]

Checks: manifest fields, disclosure text, no upstream raw data committed, results.csv
schema, Track A budget of 0 extra shots, and (with --check-report) that report.md
and comparison.csv regenerate identically from results.csv.
"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from common.manifest import validate  # noqa: E402

RAW_DATA_MARKERS = ('"counts"', '"calibration_snapshot"', '"transpiled_qpy_b64"')
RESULT_COLUMNS = {"record_id", "backend", "family", "circuit_id", "session", "shots", "metric",
                  "metric_group", "method", "value", "ideal", "abs_err", "status", "extra_shots", "notes"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_folder")
    ap.add_argument("--check-report", action="store_true")
    a = ap.parse_args(argv)
    run = Path(a.run_folder)
    problems: list[str] = []

    for req in ("manifest.json", "results.csv"):
        if not (run / req).exists():
            problems.append(f"missing {req}")
    if problems:
        print("\n".join(problems)); return 1

    man = json.loads((run / "manifest.json").read_text())
    problems += validate(man)

    for p in sorted(q for q in run.rglob("*") if q.is_file()):
        f = str(p)
        if p.suffix in (".ipynb",):
            problems.append(f"notebook committed: {f}")
        if p.suffix in (".json", ".jsonl", ".csv", ".yaml"):
            txt = p.read_text(errors="ignore")
            for mk in RAW_DATA_MARKERS:
                if mk in txt:
                    problems.append(f"possible upstream raw data ({mk}) in {f}")

    with open(run / "results.csv", newline="") as f:
        rd = csv.DictReader(f)
        missing = RESULT_COLUMNS - set(rd.fieldnames or [])
        if missing:
            problems.append(f"results.csv missing columns: {sorted(missing)}")
        rows = list(rd)
    if man.get("track") == "A":
        bad = [r for r in rows if str(r.get("extra_shots", "0")) not in ("0", "0.0")]
        if bad:
            problems.append(f"{len(bad)} Track A rows report extra shots")
    failed = [r for r in rows if r.get("status") == "failed"]

    if a.check_report:
        from common.report import build
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td) / run.name
            shutil.copytree(run, tmp)
            build(tmp)
            for name in ("report.md", "comparison.csv"):
                if not (run / name).exists():
                    problems.append(f"missing {name}")
                elif (run / name).read_text() != (tmp / name).read_text():
                    problems.append(f"{name} differs from the version regenerated from results.csv")

    print(f"{run}: {len(rows)} result rows, {len(failed)} failed, {len(problems)} problem(s)")
    for p in problems:
        print("  -", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
