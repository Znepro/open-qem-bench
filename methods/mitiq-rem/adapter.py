"""Mitiq REM (readout error mitigation) using the archived per-job calibration snapshot.

Pipeline (deterministic):
  1. Build one 2x2 confusion matrix per physical qubit from the archived snapshot,
     with the same readout error rates M3 uses:
         C = [[1 - p10, p01],
              [p10,     1 - p01]]
     p10 = P(measure 1 | prepare 0), p01 = P(measure 0 | prepare 1).
     This is Mitiq's convention C = [[1 - p0, p1], [p0, 1 - p1]].
  2. Inverse of the tensor product: mitiq.rem.generate_tensored_inverse_confusion_matrix,
     with matrices ordered from the highest classical bit to classical bit 0 (Mitiq orders
     bitstrings with the leftmost bit most significant, and counts keys are in Qiskit order).
  3. Quasi-probabilities = inverse @ measured probability vector (the unprojected step of
     mitiq.rem.mitigate_measurements, before its closest-positive-distribution projection
     and random re-sampling).
  4. Metrics are linear combinations of Z-diagonal terms evaluated on the quasi-probabilities.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import numpy as np

from common.methods import Context, MethodResult
from common.observables import parse_z_term

_M3_ADAPTER = Path(__file__).resolve().parents[1] / "m3" / "adapter.py"


def _m3_matrices():
    """Reuse the M3 adapter's snapshot -> per-qubit matrix conversion (same information)."""
    spec = importlib.util.spec_from_file_location("oqemb_m3_adapter_for_mitiq", _M3_ADAPTER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.build_assignment_matrices


class Method:
    name = "mitiq-rem"
    track = "A"
    version = ""

    def __init__(self):
        import mitiq
        from mitiq.rem import generate_tensored_inverse_confusion_matrix
        self._inverse = generate_tensored_inverse_confusion_matrix
        self.version = f"mitiq {mitiq.__version__}"
        self._build = _m3_matrices()
        self._cache: dict[str, tuple] = {}

    def _matrices(self, rec, context: Context):
        ref = rec.calibration_ref
        if ref not in self._cache:
            snap = json.loads((context.cache / ref).read_text())["calibration_snapshot"]
            self._cache[ref] = self._build(snap)
        return self._cache[ref]

    def quasi_distribution(self, rec, context: Context):
        mats, cal_type = self._matrices(rec, context)
        c2p = {c: rec.layout[v] for v, c in rec.clbit_of_logical.items()}
        k = len(c2p)
        # classical bits 0..k-1 must be exactly the measured bits
        if sorted(c2p) != list(range(k)):
            raise ValueError(f"measured classical bits are not 0..{k-1}: {sorted(c2p)}")
        cms = []
        for c in range(k):
            m = mats[c2p[c]]
            if m is None:
                raise ValueError(f"no readout calibration for physical qubit {c2p[c]}")
            cms.append(np.asarray(m, dtype=float))
        cms_msb_first = cms[::-1]
        inv = self._inverse(k, cms_msb_first)
        p = np.zeros(2 ** k)
        total = float(sum(rec.counts.values()))
        for key, v in rec.counts.items():
            bits = key.replace(" ", "")
            if rec.counts_bit_order not in ("qiskit", "q0_right"):
                bits = bits[::-1]
            idx = int(bits[-k:], 2) if len(bits) >= k else int(bits, 2)
            # bits above k-1 must be 0 (unmeasured classical bits)
            if len(bits) > k and int(bits[:-k] or "0", 2) != 0:
                raise ValueError(f"counts key {key!r} has bits outside the {k} measured bits")
            p[idx] += v / total
        q = inv @ p
        return q, k, cal_type

    def run(self, rec, context: Context) -> MethodResult:
        if not rec.calibration_ref:
            return MethodResult(values={}, status="failed", notes="no archived calibration snapshot")
        try:
            q, k, cal_type = self.quasi_distribution(rec, context)
            idx = np.arange(2 ** k)
            term_vals = {}
            for t in rec.observables:
                par = np.zeros(2 ** k, dtype=int)
                for logical in parse_z_term(t):
                    par ^= (idx >> rec.clbit_of_logical[logical]) & 1
                term_vals[t] = float(np.sum(np.where(par == 1, -1.0, 1.0) * q))
            values = {m.name: float(sum(c * term_vals[t] for t, c in m.coeffs.items())) for m in rec.metrics}
            neg = float(-np.sum(q[q < 0]))
            outside = [n for n, v in values.items() if abs(v) > 1 + 1e-12]
            notes = f"{cal_type}; negative_quasi_mass={neg:.3e}" + ("; |value|>1: " + ",".join(outside) if outside else "")
            return MethodResult(values=values, notes=notes)
        except Exception as e:  # noqa: BLE001 - failures are recorded, never dropped
            return MethodResult(values={}, status="failed", notes=f"{type(e).__name__}: {str(e)[:200]}")
