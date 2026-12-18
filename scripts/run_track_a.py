#!/usr/bin/env python3
"""Track A offline replay: run methods on every record of a dataset.

    python scripts/run_track_a.py qbench --methods raw,m3
    python scripts/run_track_a.py qbench --methods raw,m3,znepro-calibrated   # optional, needs ZNEPRO_API_KEY

Writes runs/<YYYY-MM-DD>_<dataset>_A_<methods>/ with results.csv and manifest.json.
Raw and M3 need no API keys. Then build tables with scripts/compare.py <run folder>.
"""
from __future__ import annotations

import argparse
import csv
import importlib
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from common import gates, hashing, manifest as mf  # noqa: E402
from common.fetch import source_info, verify  # noqa: E402
from common.methods import Context, load_method, method_info  # noqa: E402
from common.stats import BOOT_B, BOOT_SEED, TIE_TOLERANCE  # noqa: E402

ROW_ORDER = ("devices in datasets/<slug>/source.yaml order, then record_id, headline metric "
            "before parity; breakdowns keep this relative order")

RESULT_COLUMNS = ["record_id", "backend", "family", "circuit_id", "session", "shots", "metric",
                  "metric_group", "method", "value", "ideal", "abs_err", "status", "extra_shots", "notes"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dataset")
    ap.add_argument("--methods", default="raw,m3", help="comma-separated method names (default: raw,m3)")
    ap.add_argument("--out", help="output run folder (default: runs/<today>_<dataset>_A_<methods>)")
    ap.add_argument("--merge-from", action="append", default=[],
                    help="existing run folder or results.csv whose rows for methods NOT re-run here "
                         "are copied into the new results.csv (e.g. committed ZNEPro derived results)")
    a = ap.parse_args(argv)

    names = [m.strip() for m in a.methods.split(",") if m.strip()]
    cache = verify(a.dataset)
    adapter = importlib.import_module(f"datasets.{a.dataset}.adapter")
    src = source_info(a.dataset)
    records = adapter.load(cache)
    included, excluded, raw_match = gates.run_gates(records, adapter, cache)
    print(f"{a.dataset}: {len(records)} records loaded; raw-match {raw_match['checks_passed']}/{raw_match['checks']} "
          f"checks passed (max abs diff {raw_match['max_abs_diff']:.2e}, tol {raw_match['tolerance']:.0e}); "
          f"{len(excluded)} excluded")
    if excluded:
        for e in excluded:
            print("  excluded:", e)

    methods = {n: load_method(n) for n in names}
    ctx = Context(cache=cache, dataset=a.dataset)
    rows = []
    failures = []
    for rec in included:
        for n, meth in methods.items():
            res = meth.run(rec, ctx)
            if res.extra_shots:
                print(f"  warning: {n} reported extra_shots={res.extra_shots} on Track A")
            for i, m in enumerate(rec.metrics):
                v = res.values.get(m.name)
                status = res.status if v is not None or res.status == "failed" else "failed"
                if status == "failed":
                    failures.append({"record_id": rec.record_id, "metric": m.name, "method": n, "notes": res.notes})
                rows.append({
                    "record_id": rec.record_id, "backend": rec.backend, "family": rec.family,
                    "circuit_id": rec.circuit_id, "session": rec.session, "shots": rec.shots,
                    "metric": m.name, "metric_group": "headline" if i == 0 else "parity",
                    "method": n, "value": "" if v is None else repr(float(v)), "ideal": repr(float(m.ideal)),
                    "abs_err": "" if v is None else repr(abs(float(v) - float(m.ideal))),
                    "status": status, "extra_shots": res.extra_shots, "notes": res.notes,
                })
        print(f"  {rec.record_id}", end="\r", flush=True)
    print(" " * 60, end="\r")

    merged_methods = []
    for srcp in a.merge_from:
        p = Path(srcp)
        p = p / "results.csv" if p.is_dir() else p
        with open(p, newline="") as f:
            for r in csv.DictReader(f):
                if r["method"] in names:
                    continue
                rows.append({k: r.get(k, "") for k in RESULT_COLUMNS})
                if r["method"] not in merged_methods:
                    merged_methods.append(r["method"])

    all_methods = names + merged_methods
    out = Path(a.out) if a.out else ROOT / "runs" / f"{date.today().isoformat()}_{a.dataset}_A_{'-'.join(all_methods)}"
    out.mkdir(parents=True, exist_ok=True)
    # keep adapter load order; stable sort by method order within each record x metric
    # Fixed row order (documented in the manifest): devices in source.yaml order, then
    # record_id, headline metric before parity, then method order. Bootstrap CIs depend
    # on row order, so this makes every interval reproduce exactly.
    order = {n: i for i, n in enumerate(all_methods)}
    devs = list(src.get("devices") or [])
    rows.sort(key=lambda r: (devs.index(r["backend"]) if r["backend"] in devs else len(devs),
                             r["record_id"], r["metric_group"] != "headline", order.get(r["method"], 99)))
    with open(out / "results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=RESULT_COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    input_hashes, cal_hashes = {}, {}
    for rec in records:
        input_hashes[rec.record_id] = hashing.record_input_hash(rec)
        if rec.calibration_ref and rec.calibration_ref not in cal_hashes:
            cal_hashes[rec.calibration_ref] = hashing.sha256_file(cache / rec.calibration_ref)
    minfo = []
    engines = {}
    for n in all_methods:
        info = method_info(n)
        inst = methods.get(n)
        minfo.append({"name": n, "version": (getattr(inst, "version", "") or info.get("version", "")),
                      "track": info.get("track", "A"),
                      "calibration_used": info.get("calibration_source", "none") != "none"})
        if inst is not None and getattr(inst, "engine_versions", None):
            engines[n] = sorted(inst.engine_versions)
    man = {
        "dataset": a.dataset,
        "upstream_repo": src["repo_url"],
        "pinned_commit": src["pinned_commit"],
        "dataset_confidence": src.get("confidence_label", "executed circuits replayed as archived"),
        "track": "A",
        "methods": minfo,
        "engine_versions": engines,
        "input_hashes": input_hashes,
        "calibration_file_hashes": cal_hashes,
        "raw_match": raw_match,
        "excluded": excluded,
        "failed": failures,
        "bootstrap": {"B": BOOT_B, "seed": BOOT_SEED, "ci_type": "95% percentile bootstrap over records",
                      "row_order": ROW_ORDER},
        "tie_tolerance": TIE_TOLERANCE,
        "budget": {n: {"extra_shots": 0, "shot_multiplier": 1.0, "calibration_shots": 0, "qpu_time": 0}
                   for n in all_methods},
        "created": mf.now_iso(),
        "maintainer_disclosure": mf.MAINTAINER_DISCLOSURE,
    }
    if merged_methods:
        man["merged_methods"] = {"methods": merged_methods, "source": a.merge_from,
                                 "note": "derived results copied from earlier verified runs; not re-run here"}
    man.setdefault("package_versions", mf.package_versions())
    # When methods are merged from a published run written into the same folder, keep that
    # run's provenance (creation time, sources, versions of the merged methods).
    if merged_methods and (out / "manifest.json").exists():
        import json
        prev = json.loads((out / "manifest.json").read_text())
        merged_names = set(merged_methods)
        if merged_names & {m.get("name") for m in prev.get("methods", [])}:
            for k in ("created", "znepro_sources"):
                if k in prev:
                    man[k] = prev[k]
            for k in ("engine_versions",):
                for name, v in (prev.get(k) or {}).items():
                    if name in merged_names:
                        man[k][name] = v
            prev_methods = {m.get("name"): m for m in prev.get("methods", [])}
            man["methods"] = [prev_methods.get(m["name"], m) if m["name"] in merged_names else m
                              for m in man["methods"]]
            for k, v in (prev.get("package_versions") or {}).items():
                man["package_versions"].setdefault(k, v)
    mf.write(out / "manifest.json", man)
    print(f"wrote {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}/results.csv ({len(rows)} rows) and manifest.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
