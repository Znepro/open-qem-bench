"""Fixed scoring statistics (SPEC.md section 9).

Bootstrap: 95% percentile bootstrap over records, B = 10000, seed 20261217.
The rows of a group are kept in the fixed order of results.csv (devices in
datasets/<slug>/source.yaml order, then record_id, headline metric before
parity); the per-device,
per-family and per-circuit breakdowns keep that same relative order, so every
interval reproduces exactly.

Outcomes: win / loss / tie on absolute error to the ideal, tie tolerance 1e-9.
A method that returns the raw value therefore counts as a tie.
"""
from __future__ import annotations

import numpy as np

BOOT_B = 10000
BOOT_SEED = 20261217
TIE_TOLERANCE = 1e-9


def bootstrap_mean_ci(values, B: int = BOOT_B, seed: int = BOOT_SEED) -> tuple[float, float, float]:
    """(mean, lo, hi) of the 95% percentile bootstrap of the mean."""
    arr = np.asarray(values, dtype=float)
    mean = float(arr.mean())
    if len(arr) <= 1:
        return mean, mean, mean
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(arr), size=(B, len(arr)))
    lo, hi = np.percentile(arr[idx].mean(axis=1), [2.5, 97.5])
    return mean, float(lo), float(hi)


def outcome(err_a: float, err_b: float, tol: float = TIE_TOLERANCE) -> str:
    """Outcome of method A against method B: 'win', 'loss' or 'tie'."""
    if abs(err_a - err_b) <= tol:
        return "tie"
    return "win" if err_a < err_b else "loss"


def fmt_ci(t, signed: bool = False) -> str:
    if signed:
        return f"{t[0]:+.4f} [{t[1]:+.4f}, {t[2]:+.4f}]"
    return f"{t[0]:.4f} [{t[1]:.4f}, {t[2]:.4f}]"


def fmt_wlt(c: dict) -> str:
    """'W / **L** / T' with losses in bold."""
    return f"{c.get('win', 0)} / **{c.get('loss', 0)}** / {c.get('tie', 0)}"
