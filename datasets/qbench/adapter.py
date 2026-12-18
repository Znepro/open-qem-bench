"""qbench adapter: upstream raw records (at the pinned SHA) -> common CircuitRecord.

Observables (all Z-diagonal, so each circuit is one histogram = one ticket):

ghz_n            terms  Z_i Z_{i+1} (i = 0..n-2)  and the full parity Z_0..Z_{n-1}
                 metric "zz_mean"  = mean of the nearest-neighbour ZZ terms   ideal 1
                 metric "parity"   = <Z_0..Z_{n-1}>                           ideal 1 (n even) / 0 (n odd)
bv, grover,      terms  Z_i on every measured logical qubit, and their full parity
qft_roundtrip    metric "signed_z_mean" = mean_i s_i <Z_i>, s_i = +1 if target bit i is 0 else -1
                        (ideal 1 for bv and qft_roundtrip; < 1 for grover, from the statevector)
                 metric "parity"   = <Z...Z> over measured qubits, ideal from the statevector

The signed mean is the Z-string analogue of "is the answer right"; the parity
is the highest-weight term, where noise (and therefore mitigation) matters most.
"""
from __future__ import annotations

import base64
import csv
import io
import json
import re
import sys
from pathlib import Path

from common.schema import CircuitRecord, Metric
from common.observables import expval

SLUG = "qbench"
ZNEPRO_BACKEND = {"ibm_kingston": "ibm_kingston", "ibm_marrakesh": "ibm_marrakesh",
                  # znepro.com/docs lists the IQM Resonance Garnet device id as "Garnet"
                  "iqm_garnet": "Garnet"}
_MEAS = re.compile(r"^measure\s+q\[(\d+)\]\s*->\s*c\[(\d+)\];")


class UnsupportedCalibration(Exception):
    pass


def _upstream(cache: Path):
    p = str(cache / "src")
    if p not in sys.path:
        sys.path.insert(0, p)
    from qbench import circuits as qc_mod, metrics as m_mod   # upstream code at the pinned SHA
    return qc_mod, m_mod


def _published_table(cache: Path) -> dict[tuple[str, str, str], dict]:
    out = {}
    with open(cache / "data/processed/results.csv", newline="") as f:
        for row in csv.DictReader(f):
            out[(row["session_id"], row["device_id"], row["circuit_id"])] = row
    return out


def _f(x):
    return None if x in (None, "") else float(x)


def raw_files(cache: Path) -> list[Path]:
    return sorted(p for p in (cache / "data/raw").glob("S*__*__*.json"))


def load(cache: Path) -> list[CircuitRecord]:
    from qiskit import qpy, qasm2
    qc_mod, _ = _upstream(cache)
    pub = _published_table(cache)
    recs: list[CircuitRecord] = []
    for path in raw_files(cache):
        d = json.loads(path.read_text())
        if d.get("is_mock"):
            continue
        dev = d["device_id"]
        for c in d["circuits"]:
            circ = qpy.load(io.BytesIO(base64.b64decode(c["transpiled_qpy_b64"])))[0]
            qasm = qasm2.dumps(circ)
            phys_to_clbit = {}
            for line in qasm.splitlines():
                m = _MEAS.match(line.strip())
                if m:
                    phys_to_clbit[int(m.group(1))] = int(m.group(2))
            layout = list(c["layout"])
            clbit_of_logical = {v: phys_to_clbit[p] for v, p in enumerate(layout) if p in phys_to_clbit}
            logical = qc_mod.from_params(c["family"], c["n_qubits"], c.get("params") or {})
            ideal_dist = qc_mod.ideal_distribution(logical.circuit)
            measured_logical = sorted(clbit_of_logical)
            fam = c["family"]
            if fam == "ghz":
                n = len(measured_logical)
                pairs = [f"Z{measured_logical[i]} Z{measured_logical[i+1]}" for i in range(n - 1)]
                parity = " ".join(f"Z{v}" for v in measured_logical)
                obs = pairs + [parity]
            else:
                singles = [f"Z{v}" for v in measured_logical]
                parity = " ".join(f"Z{v}" for v in measured_logical)
                obs = singles + ([parity] if len(singles) > 1 else [])
            ideal_terms = {t: expval(ideal_dist, t, clbit_of_logical, "qiskit") for t in obs}
            if fam == "ghz":
                coeffs = {t: 1.0 / len(pairs) for t in pairs}
                metrics = [Metric("zz_mean", coeffs, sum(ideal_terms[t] * w for t, w in coeffs.items()),
                                  "mean nearest-neighbour <Z_i Z_i+1>"),
                           Metric("parity", {parity: 1.0}, ideal_terms[parity], "full Z parity")]
            else:
                target = c["target"]
                coeffs = {}
                for v in measured_logical:
                    bit = target[len(target) - 1 - clbit_of_logical[v]]
                    coeffs[f"Z{v}"] = (1.0 if bit == "0" else -1.0) / len(measured_logical)
                metrics = [Metric("signed_z_mean", coeffs, sum(ideal_terms[t] * w for t, w in coeffs.items()),
                                  "mean of s_i <Z_i>, s_i = sign of the target bit")]
                if len(singles) > 1:
                    metrics.append(Metric("parity", {parity: 1.0}, ideal_terms[parity], "full Z parity over measured qubits"))
            row = pub.get((d["session_id"], dev, c["circuit_id"]), {})
            recs.append(CircuitRecord(
                dataset=SLUG,
                record_id=f"{d['session_id']}/{dev}/{c['circuit_id']}",
                provider=d["provider"], backend=dev, znepro_backend=ZNEPRO_BACKEND[dev],
                session=d["session_id"], job_id=d["job_id"], circuit_id=c["circuit_id"], family=fam,
                n_logical=c["n_qubits"], shots=int(sum(c["counts"].values())), counts=dict(c["counts"]),
                counts_bit_order="qiskit", qasm=qasm, layout=layout, measured_qubits=list(c["measured_qubits"]),
                clbit_of_logical=clbit_of_logical, observables=obs, ideal_terms=ideal_terms, metrics=metrics,
                calibration_format=(d.get("calibration_snapshot") or {}).get("format"),
                calibration_ref=str(path.relative_to(cache)),
                published={"hw_fidelity": _f(row.get("hw_fidelity")), "hw_success_prob": _f(row.get("hw_success_prob")),
                           "published_zne": None, "row_found": bool(row)},
                extra={"declared_shots": d["shots"], "target": c.get("target"), "n_qubits_used": c.get("n_qubits_used"),
                       "ideal_dist": ideal_dist, "upstream_file": str(path.relative_to(cache))},
            ))
    return recs


def raw_match(rec: CircuitRecord, cache: Path) -> list[tuple[str, float | None, float | None, float]]:
    """(name, published, recomputed, tolerance) for every published raw number of this record."""
    _, m_mod = _upstream(cache)
    tol = 1e-9
    out = [("hw_fidelity", rec.published.get("hw_fidelity"),
            m_mod.hellinger_fidelity(rec.counts, rec.extra["ideal_dist"]), tol)]
    if rec.extra.get("target"):
        out.append(("hw_success_prob", rec.published.get("hw_success_prob"),
                    m_mod.success_probability(rec.counts, rec.extra["target"]), tol))
    return out


def calibration_card(rec: CircuitRecord, cache: Path):
    """Device-wide ZNEPro card from the snapshot taken just before submission.
    The SDK remaps it onto the compacted wires inside submit_job."""
    from znepro import extract_from_qiskit, auto_extract_calibration
    snap = json.loads((cache / rec.calibration_ref).read_text())["calibration_snapshot"]
    fmt = snap.get("format")
    if fmt == "ibm_backend_properties":
        return extract_from_qiskit(snap["properties"])
    # IQM quality-metric sets: no SDK extractor. auto_extract returns an empty card
    # (0 qubits) instead of raising, so treat an empty card as unsupported.
    card = auto_extract_calibration(snap)
    if card.qubit_count() == 0:
        raise UnsupportedCalibration(f"znepro {fmt!r}: auto_extract_calibration returned an empty card (0 qubits)")
    return card
