"""Local evaluation of Z-diagonal Pauli observables from a histogram."""
from __future__ import annotations

import re
from collections.abc import Mapping

_TERM = re.compile(r"^([IZ])(\d+)$")


def parse_z_term(term: str) -> list[int]:
    """'Z0 Z3' -> [0, 3] (logical qubits). Only I/Z factors are allowed."""
    qs = []
    for tok in term.split():
        m = _TERM.match(tok)
        if not m:
            raise ValueError(f"not a Z-diagonal indexed Pauli: {term!r}")
        if m.group(1) == "Z":
            qs.append(int(m.group(2)))
    return qs


def bit_of(key: str, clbit: int, bit_order: str) -> int:
    k = key.replace(" ", "")
    if bit_order in ("qiskit", "q0_right"):
        return int(k[len(k) - 1 - clbit])
    return int(k[clbit])


def z_eigen(key: str, logical: list[int], clbit_of_logical: Mapping[int, int], bit_order: str) -> int:
    par = 0
    for q in logical:
        par ^= bit_of(key, clbit_of_logical[q], bit_order)
    return -1 if par else 1


def expval(counts: Mapping[str, float], term: str, clbit_of_logical: Mapping[int, int], bit_order: str) -> float:
    qs = parse_z_term(term)
    tot = sum(counts.values())
    return sum(v * z_eigen(k, qs, clbit_of_logical, bit_order) for k, v in counts.items()) / tot


def metric_value(term_values: Mapping[str, float], coeffs: Mapping[str, float]) -> float:
    return sum(c * term_values[t] for t, c in coeffs.items())
