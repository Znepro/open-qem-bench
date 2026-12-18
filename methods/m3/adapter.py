"""M3 (mthree) readout mitigation using the archived per-job calibration snapshot.

Assignment-matrix convention (verified against mthree 3.0.0):
    M = [[1 - p10, p01],
         [p10,     1 - p01]]
where p01 = P(meas 0 | prep 1) and p10 = P(meas 1 | prep 0).
"""
from __future__ import annotations

import json

import numpy as np

from common.methods import Context, MethodResult
from common.observables import expval, metric_value


def build_assignment_matrices(snap: dict) -> tuple[list, str]:
    """Per-physical-qubit 2x2 column-stochastic matrices from a calibration snapshot."""
    fmt = snap.get("format")
    if fmt == "ibm_backend_properties":
        mats = []
        for q in snap["properties"]["qubits"]:
            pmap = {p["name"]: float(p["value"]) for p in q}
            p01 = pmap["prob_meas0_prep1"]
            p10 = pmap["prob_meas1_prep0"]
            mats.append(np.array([[1.0 - p10, p01], [p10, 1.0 - p01]], dtype=float))
        return mats, "asymmetric_ibm_properties"

    if fmt == "iqm_quality_metric_set":
        qnames: dict[str, str] = snap["qubit_names"]
        obs = snap["quality_metric_set"]["observations"]
        e01: dict[str, float] = {}  # P(meas 1 | prep 0)
        e10: dict[str, float] = {}  # P(meas 0 | prep 1)
        for o in obs:
            if o.get("invalid"):
                continue
            fld = o["dut_field"]
            if fld.startswith("metrics.ssro.measure.constant.") and fld.endswith(".error_0_to_1"):
                e01[fld.split(".")[4]] = float(o["value"])
            elif fld.startswith("metrics.ssro.measure.constant.") and fld.endswith(".error_1_to_0"):
                e10[fld.split(".")[4]] = float(o["value"])
        mats: list = [None] * (max(int(k) for k in qnames) + 1)
        for idx_s, qb in qnames.items():
            p10 = e01[qb]
            p01 = e10[qb]
            mats[int(idx_s)] = np.array([[1.0 - p10, p01], [p10, 1.0 - p01]], dtype=float)
        return mats, "asymmetric_iqm_ssro"

    raise ValueError(f"unsupported calibration format: {fmt!r}")


class Method:
    name = "m3"
    track = "A"
    version = ""

    def __init__(self):
        import mthree
        from importlib.metadata import version
        self._mthree = mthree
        self.version = f"mthree {version('mthree')}"
        self._cache: dict[str, tuple] = {}

    def _mitigation(self, rec, context: Context):
        ref = rec.calibration_ref
        if ref not in self._cache:
            snap = json.loads((context.cache / ref).read_text())["calibration_snapshot"]
            mats, cal_type = build_assignment_matrices(snap)
            mit = self._mthree.M3Mitigation()
            mit.cals_from_matrices(mats)
            self._cache[ref] = (mit, cal_type)
        return self._cache[ref]

    def run(self, rec, context: Context) -> MethodResult:
        if not rec.calibration_ref:
            return MethodResult(values={}, status="failed", notes="no archived calibration snapshot")
        try:
            mit, cal_type = self._mitigation(rec, context)
            c2p = {c: rec.layout[v] for v, c in rec.clbit_of_logical.items()}
            qubits = [c2p[c] for c in range(len(c2p))]
            qd = mit.apply_correction(rec.counts, qubits=qubits)
            qd_f = {k: float(v) for k, v in qd.items()}
            terms = {t: expval(qd_f, t, rec.clbit_of_logical, rec.counts_bit_order) for t in rec.observables}
            return MethodResult(values={m.name: metric_value(terms, m.coeffs) for m in rec.metrics},
                                notes=cal_type)
        except Exception as e:  # noqa: BLE001 - failures are recorded, never dropped
            return MethodResult(values={}, status="failed", notes=f"{type(e).__name__}: {str(e)[:200]}")
