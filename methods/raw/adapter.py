"""Raw baseline: unmitigated expectation values from the stored counts."""
from __future__ import annotations

from common.methods import Context, MethodResult
from common.observables import expval, metric_value


class Method:
    name = "raw"
    track = "A"
    version = "n/a"

    def run(self, rec, context: Context) -> MethodResult:
        terms = {t: expval(rec.counts, t, rec.clbit_of_logical, rec.counts_bit_order) for t in rec.observables}
        return MethodResult(values={m.name: metric_value(terms, m.coeffs) for m in rec.metrics})
