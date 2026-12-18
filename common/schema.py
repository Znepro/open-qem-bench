"""Common dataset record for replaying a real-QPU run through ZNEPro.

One CircuitRecord = one compiled circuit executed once on hardware at lambda = 1
(no folding), with its measured histogram. Everything ZNEPro needs is here; the
ideal values are for scoring only and are never sent to the API.

Conventions
-----------
* counts: the histogram exactly as the dataset stores it. counts_bit_order says
  how to read the keys ("qiskit": rightmost character is classical bit 0).
* qasm: the compiled (hardware-transpiled) circuit as OpenQASM 2.0, at full
  device width. The SDK compacts idle wires before upload.
* layout: layout[v] = physical qubit of logical qubit v (includes unmeasured
  ancillas). Observables are written on logical qubits ("Z0 Z1") and the SDK
  maps them through this layout.
* clbit_of_logical: logical qubit -> classical bit that records it. Used to
  evaluate observables locally from counts.
* observables: Z-diagonal Pauli terms in ZNEPro's indexed form, all commuting
  and measured in the computational basis, so one histogram = one ticket.
* metrics: named scalar scores built from the terms (linear combinations),
  with their ideal values. These are what the report compares.
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any


@dataclass
class Metric:
    name: str
    coeffs: dict[str, float]          # observable term -> coefficient
    ideal: float
    description: str = ""


@dataclass
class CircuitRecord:
    dataset: str
    record_id: str                     # stable id, e.g. S01/ibm_kingston/ghz_8
    provider: str                      # ibm | iqm | ...
    backend: str                       # device name as the dataset records it
    znepro_backend: str                # hardware_backend string sent to ZNEPro
    session: str
    job_id: str
    circuit_id: str
    family: str
    n_logical: int
    shots: int
    counts: dict[str, int]
    counts_bit_order: str
    qasm: str
    layout: list[int]
    measured_qubits: list[int]
    clbit_of_logical: dict[int, int]
    observables: list[str]
    ideal_terms: dict[str, float]
    metrics: list[Metric]
    calibration_format: str | None = None
    calibration_ref: str | None = None   # path inside the fetched cache (not copied)
    published: dict[str, Any] = field(default_factory=dict)
    extra: dict[str, Any] = field(default_factory=dict)

    def to_json(self) -> dict[str, Any]:
        d = asdict(self)
        d["clbit_of_logical"] = {str(k): v for k, v in self.clbit_of_logical.items()}
        return d


@dataclass
class GateResult:
    name: str
    ok: bool
    detail: str = ""


ARMS = ("uncalibrated", "calibrated")
