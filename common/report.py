"""results.csv -> comparison.csv + report.md (tables, CIs, W/L/T, loss lists)."""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from common.stats import bootstrap_mean_ci, fmt_ci, fmt_wlt, outcome

BASELINE = "raw"
COMPARISON_COLUMNS = ["record_id", "backend", "family", "circuit_id", "session", "metric", "metric_group",
                      "method_a", "method_b", "ideal", "value_a", "value_b", "abs_err_a", "abs_err_b",
                      "diff_a_minus_b", "outcome_a_vs_b"]


def read_results(path: Path) -> list[dict]:
    rows = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            r["value"] = float(r["value"]) if r["value"] != "" else None
            r["ideal"] = float(r["ideal"])
            r["abs_err"] = float(r["abs_err"]) if r["abs_err"] != "" else None
            rows.append(r)
    return rows


def wide(rows: list[dict]) -> tuple[list[dict], list[str]]:
    """One entry per record x metric (adapter load order), with values per method."""
    table: dict[tuple[str, str], dict] = {}
    methods: list[str] = []
    for r in rows:
        key = (r["record_id"], r["metric"])
        if key not in table:
            table[key] = {k: r[k] for k in ("record_id", "backend", "family", "circuit_id", "session",
                                           "shots", "metric", "metric_group")}
            table[key]["ideal"] = r["ideal"]
            table[key]["values"] = {}
        table[key]["values"][r["method"]] = r["value"]
        if r["method"] not in methods:
            methods.append(r["method"])
    if BASELINE in methods:
        methods = [BASELINE] + [m for m in methods if m != BASELINE]
    return list(table.values()), methods


def comparisons(table: list[dict], methods: list[str]) -> list[dict]:
    out = []
    for e in table:
        for i, a in enumerate(methods):
            for b in methods[:i]:
                va, vb = e["values"].get(a), e["values"].get(b)
                if va is None or vb is None:
                    continue
                ea, eb = abs(va - e["ideal"]), abs(vb - e["ideal"])
                out.append({"record_id": e["record_id"], "backend": e["backend"], "family": e["family"],
                            "circuit_id": e["circuit_id"], "session": e["session"], "metric": e["metric"],
                            "metric_group": e["metric_group"], "method_a": a, "method_b": b, "ideal": e["ideal"],
                            "value_a": va, "value_b": vb, "abs_err_a": ea, "abs_err_b": eb,
                            "diff_a_minus_b": ea - eb, "outcome_a_vs_b": outcome(ea, eb)})
    return out


def summarize(entries: list[dict], methods: list[str]) -> dict:
    s = {"n": len(entries), "mae": {}, "pairs": {}}
    for m in methods:
        s["mae"][m] = bootstrap_mean_ci([abs(e["values"][m] - e["ideal"]) for e in entries])
    for i, a in enumerate(methods):
        for b in methods[:i]:
            da = [abs(e["values"][a] - e["ideal"]) for e in entries]
            db = [abs(e["values"][b] - e["ideal"]) for e in entries]
            c = Counter(outcome(x, y) for x, y in zip(da, db))
            s["pairs"][(a, b)] = {"diff": bootstrap_mean_ci([x - y for x, y in zip(da, db)]),
                                  "wlt": {"win": c["win"], "loss": c["loss"], "tie": c["tie"]}}
    return s


def label(m: str) -> str:
    return {"raw": "Raw", "m3": "M3", "znepro-calibrated": "ZNEPro (cal)", "mitiq-rem": "Mitiq REM"}.get(m, m)


def build(run: Path) -> dict:
    rows = read_results(run / "results.csv")
    table, methods = wide(rows)
    comps = comparisons(table, methods)
    with open(run / "comparison.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COMPARISON_COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(comps)

    manifest = json.loads((run / "manifest.json").read_text()) if (run / "manifest.json").exists() else {}
    failed = [r for r in rows if r["status"] == "failed"]
    devices: list[str] = []
    families: list[str] = []
    for e in table:
        if e["backend"] not in devices:
            devices.append(e["backend"])
        if e["family"] not in families:
            families.append(e["family"])
    groups = [g for g in ("headline", "parity") if any(e["metric_group"] == g for e in table)]
    pairs = [(a, b) for i, a in enumerate(methods) for b in methods[:i]]

    summary = {"methods": methods, "groups": {}}
    md = [f"# {run.name}", "",
          f"> {manifest.get('maintainer_disclosure', '')}", "",
          f"Dataset `{manifest.get('dataset', '')}` from {manifest.get('upstream_repo', '')} at pinned commit "
          f"`{manifest.get('pinned_commit', '')}`. Confidence: {manifest.get('dataset_confidence', '')}. "
          f"Track {manifest.get('track', 'A')} (offline replay, 0 extra shots).", ""]
    rm = manifest.get("raw_match") or {}
    if rm:
        md.append(f"Raw-match gate: {rm.get('checks_passed')}/{rm.get('checks')} published raw numbers recomputed "
                  f"within {rm.get('tolerance')}; excluded records: {len(manifest.get('excluded') or [])}.")
    md.append(f"Failed method results: {len(failed)}.")
    md.append("")
    md.append("Score: mean absolute error (MAE) to the ideal; lower is better. Intervals are 95% percentile "
              "bootstrap CIs (B = 10000, seed 20261217). W/L/T = wins / **losses** / ties on absolute error per "
              "circuit (tie tolerance 1e-9). Paired differences: negative means the first method has lower error.")
    md.append("")

    for g in groups:
        md.append(f"## {g.capitalize()} metric")
        md.append("")
        head = ["QPU", "n"] + [f"{label(m)} MAE [95% CI]" for m in methods]
        for a, b in pairs:
            head += [f"{label(a)} − {label(b)} [95% CI]", f"{label(a)} vs {label(b)} (W/**L**/T)"]
        md.append("| " + " | ".join(head) + " |")
        md.append("|" + "---|" * len(head))
        summary["groups"][g] = {}
        for dev in devices + ["all"]:
            ents = [e for e in table if e["metric_group"] == g and (dev == "all" or e["backend"] == dev)]
            if not ents:
                continue
            s = summarize(ents, methods)
            summary["groups"][g][dev] = s
            cells = [f"`{dev}`" if dev != "all" else f"**all ({len(devices)} QPUs)**", str(s["n"])]
            cells += [fmt_ci(s["mae"][m]) for m in methods]
            for a, b in pairs:
                p = s["pairs"][(a, b)]
                cells += [fmt_ci(p["diff"], True), fmt_wlt(p["wlt"])]
            md.append("| " + " | ".join(cells) + " |")
        md.append("")

        md.append(f"### {g.capitalize()}: by QPU and family")
        md.append("")
        head = ["QPU", "family", "n"] + [f"{label(m)} MAE" for m in methods]
        head += [f"{label(a)} vs {label(b)} (W/**L**/T)" for a, b in pairs]
        md.append("| " + " | ".join(head) + " |")
        md.append("|" + "---|" * len(head))
        for dev in devices:
            for fam in families:
                ents = [e for e in table if e["metric_group"] == g and e["backend"] == dev and e["family"] == fam]
                if not ents:
                    continue
                s = summarize(ents, methods)
                cells = [f"`{dev}`", fam, str(s["n"])] + [f"{s['mae'][m][0]:.4f}" for m in methods]
                cells += [fmt_wlt(s["pairs"][(a, b)]["wlt"]) for a, b in pairs]
                md.append("| " + " | ".join(cells) + " |")
        md.append("")

    md.append("## Where each method loses")
    md.append("")
    for g in groups:
        ents = [e for e in table if e["metric_group"] == g]
        for a in methods:
            for b in methods:
                # losses of each method against every method listed before it (Raw, baselines)
                if a == b or methods.index(b) > methods.index(a):
                    continue
                losses = [e for e in ents if e["values"].get(a) is not None and e["values"].get(b) is not None
                          and outcome(abs(e["values"][a] - e["ideal"]), abs(e["values"][b] - e["ideal"])) == "loss"]
                md.append(f"### {label(a)} loses to {label(b)}: {len(losses)} of {len(ents)} {g} values")
                md.append("")
                if losses:
                    by = Counter(f"`{e['backend']}`/{e['family']}" for e in losses)
                    md.append("By QPU/family: " + ", ".join(f"{k} {v}" for k, v in sorted(by.items())) + ".")
                    byc = Counter(e["circuit_id"] for e in losses)
                    md.append("By circuit: " + ", ".join(f"`{k}` {v}" for k, v in sorted(byc.items())) + ".")
                    md.append("")
                    md.append(f"| Record | Metric | Ideal | {label(b)} | {label(a)} | \\|err\\| {label(b)} | \\|err\\| {label(a)} |")
                    md.append("|---|---|---|---|---|---|---|")
                    for e in sorted(losses, key=lambda e: -(abs(e["values"][a] - e["ideal"]) - abs(e["values"][b] - e["ideal"]))):
                        md.append(f"| {e['record_id']} | {e['metric']} | {e['ideal']:.4f} | {e['values'][b]:.4f} | "
                                  f"{e['values'][a]:.4f} | {abs(e['values'][b] - e['ideal']):.4f} | "
                                  f"{abs(e['values'][a] - e['ideal']):.4f} |")
                else:
                    md.append("None.")
                md.append("")
    md.append("## Attribution")
    md.append("")
    md.append("Derived from qbench (https://github.com/asif-saad/qbench), data licensed CC BY 4.0, code MIT. See NOTICE.")
    md.append("")
    (run / "report.md").write_text("\n".join(md))
    return summary
