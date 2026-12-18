#!/usr/bin/env python3
"""Build comparison.csv and report.md from a run folder's results.csv, and print the summary.

    python scripts/compare.py runs/<run_folder>
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from common.report import build, label  # noqa: E402
from common.stats import fmt_ci, fmt_wlt  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_folder")
    a = ap.parse_args(argv)
    run = Path(a.run_folder)
    s = build(run)
    methods = s["methods"]
    pairs = [(x, y) for i, x in enumerate(methods) for y in methods[:i]]
    for g, devs in s["groups"].items():
        for dev, d in devs.items():
            maes = " | ".join(f"{label(m)} {fmt_ci(d['mae'][m])}" for m in methods)
            print(f"{g:<9} {dev:<14} n={d['n']:<4} {maes}")
            for x, y in pairs:
                p = d["pairs"][(x, y)]
                print(f"{'':<24} {label(x)} vs {label(y)}: {fmt_wlt(p['wlt']).replace('**', '')}  "
                      f"paired {fmt_ci(p['diff'], True)}")
    print(f"wrote {run}/comparison.csv and {run}/report.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
