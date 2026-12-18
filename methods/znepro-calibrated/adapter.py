"""OPTIONAL ZNEPro (calibrated) adapter. Needs ZNEPRO_API_KEY and consumes EMS credit.

Not needed to reproduce the Raw and M3 baselines or to score the committed
ZNEPro derived results. Running it submits one hosted job per record.

Inputs sent per record (same as the verified 2026-12-17 replays):
  * the compiled circuit as OpenQASM 2.0 at device width,
  * the stored lambda = 1 histogram with its bit order,
  * Z-diagonal terms written on physical qubit indices, layout=None,
  * hardware_backend (IQM Resonance Garnet is "Garnet"),
  * a device-wide calibration card from the archived per-job snapshot
    (extract_from_qiskit for IBM BackendProperties, extract_from_iqm for IQM
    quality-metric sets; requires znepro >= 1.4.5 for IQM).
"""
from __future__ import annotations

import json
import os
import re

from common.methods import Context, MethodResult
from common.observables import metric_value

_IDX = re.compile(r"[IXYZ](\d+)")


def physical_observables(rec) -> list[str]:
    """Logical terms rewritten on physical indices (device-width observable input)."""
    return [" ".join(f"Z{rec.layout[int(i)]}" for i in _IDX.findall(t)) for t in rec.observables]


def calibration_card(rec, cache):
    from znepro import extract_from_iqm, extract_from_qiskit
    snap = json.loads((cache / rec.calibration_ref).read_text())["calibration_snapshot"]
    fmt = snap.get("format")
    if fmt == "ibm_backend_properties":
        return extract_from_qiskit(snap["properties"])
    if fmt == "iqm_quality_metric_set":
        return extract_from_iqm(snap)
    raise ValueError(f"unsupported calibration format: {fmt!r}")


class Method:
    name = "znepro-calibrated"
    track = "A"
    version = ""

    def __init__(self):
        key = os.environ.get("ZNEPRO_API_KEY")
        if not key:
            raise SystemExit("znepro-calibrated is optional and needs ZNEPRO_API_KEY (not set); "
                             "run --methods raw,m3 for the free baselines")
        try:
            import znepro
        except ImportError:
            raise SystemExit("znepro-calibrated needs the optional package: pip install znepro==1.4.5")
        from importlib.metadata import version
        self.version = f"znepro {version('znepro')}"
        self._client = znepro.ZNEProClient(api_key=key)
        self._cards: dict = {}
        self.engine_versions: set[str] = set()

    def run(self, rec, context: Context) -> MethodResult:
        try:
            if rec.calibration_ref not in self._cards:
                self._cards[rec.calibration_ref] = calibration_card(rec, context.cache)
            sent = physical_observables(rec)
            res = self._client.submit_job(qasm=rec.qasm, counts=rec.counts, observable=sent[0],
                                          observables=sent, shots=rec.shots,
                                          calibration=self._cards[rec.calibration_ref], layout=None,
                                          hardware_backend=rec.znepro_backend,
                                          bit_order=rec.counts_bit_order, timeout_s=180)
            d = res.to_dict() if hasattr(res, "to_dict") else dict(res)
            if d.get("engine_version"):
                self.engine_versions.add(str(d["engine_version"]))
            by_label = {jt["pauli"]: float(jt["mitigated_expectation"]) for jt in d.get("joint_terms") or []
                        if jt.get("pauli") is not None and jt.get("mitigated_expectation") is not None}
            t, v = d.get("target_observable"), d.get("mitigated_expectation")
            if t is not None and v is not None and t not in by_label:
                by_label[t] = float(v)
            mit = {lt: by_label[st] for lt, st in zip(rec.observables, sent) if st in by_label}
            if not all(t in mit for m in rec.metrics for t in m.coeffs):
                return MethodResult(values={}, status="failed", notes="receipt missing terms")
            notes = f"gain_cap_reason={d.get('gain_cap_reason')}; calibration_applied={d.get('calibration_applied')}"
            return MethodResult(values={m.name: metric_value(mit, m.coeffs) for m in rec.metrics}, notes=notes)
        except Exception as e:  # noqa: BLE001
            return MethodResult(values={}, status="failed", notes=f"{type(e).__name__}: {str(e)[:200]}")
