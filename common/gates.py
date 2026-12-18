"""Input gates run before any method (SPEC.md section 9, rule 3: mandatory raw-match).

G1 shots      the histogram is non-empty and its total equals the declared shot count
G2 raw_match  every raw number published upstream, recomputed from the stored counts,
              agrees within the dataset tolerance (qbench: 1e-9)

Records that fail a gate are excluded from scoring and listed in the manifest.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

MIN_SHOTS = 1


@dataclass
class GateResult:
    name: str
    ok: bool
    detail: str = ""


def gate_shots(rec) -> GateResult:
    total = int(sum(rec.counts.values()))
    declared = rec.extra.get("declared_shots")
    ok = total >= MIN_SHOTS and (declared is None or total == int(declared))
    return GateResult("G1_shots", ok, f"total={total} declared={declared}")


def gate_raw_match(rec, adapter, cache: Path) -> tuple[GateResult, list[dict]]:
    checks = []
    ok = True
    max_diff = 0.0
    for name, published, recomputed, tol in adapter.raw_match(rec, cache):
        if published is None:
            ok = False
            checks.append({"record_id": rec.record_id, "check": name, "published": None,
                           "recomputed": recomputed, "abs_diff": None, "ok": False})
            continue
        diff = abs(float(published) - float(recomputed))
        max_diff = max(max_diff, diff)
        good = diff <= tol
        ok = ok and good
        checks.append({"record_id": rec.record_id, "check": name, "published": float(published),
                       "recomputed": float(recomputed), "abs_diff": diff, "ok": good})
    return GateResult("G2_raw_match", ok, f"max_abs_diff={max_diff:.2e}"), checks


def run_gates(records, adapter, cache: Path) -> tuple[list, list[dict], dict]:
    """Return (included records, excluded [{record_id, excluded_by, detail}], raw_match summary)."""
    included, excluded, all_checks = [], [], []
    for rec in records:
        g1 = gate_shots(rec)
        g2, checks = gate_raw_match(rec, adapter, cache)
        all_checks.extend(checks)
        failed = [g for g in (g1, g2) if not g.ok]
        if failed:
            excluded.append({"record_id": rec.record_id, "excluded_by": failed[0].name,
                             "detail": "; ".join(g.detail for g in failed)})
        else:
            included.append(rec)
    diffs = [c["abs_diff"] for c in all_checks if c["abs_diff"] is not None]
    summary = {
        "records_checked": len(records),
        "checks": len(all_checks),
        "checks_passed": sum(1 for c in all_checks if c["ok"]),
        "max_abs_diff": max(diffs) if diffs else None,
        "tolerance": 1e-9,
        "passed": all(c["ok"] for c in all_checks) and bool(all_checks),
    }
    return included, excluded, summary
