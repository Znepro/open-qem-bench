"""sha256 hashes of replay inputs (recorded in every manifest)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


def canonical(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_obj(obj: Any) -> str:
    return sha256_bytes(canonical(obj))


def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def record_input_hash(rec) -> str:
    """Hash of exactly what a ticket would carry (minus the calibration card)."""
    return sha256_obj({
        "counts": rec.counts, "counts_bit_order": rec.counts_bit_order, "qasm": rec.qasm,
        "layout": rec.layout, "observables": rec.observables, "shots": rec.shots,
        "znepro_backend": rec.znepro_backend,
    })
