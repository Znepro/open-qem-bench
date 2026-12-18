# open-qem-bench — Specification

> Repository: \`Znepro/open-qem-bench\`. License: Apache-2.0 for all code in this repository.
> Third-party datasets are **never** copied into this repository. They are fetched at a pinned commit SHA
> and used under their original license, with the original attribution (see [Data and licensing](#7-data-licensing-and-attribution)).

## 1. Purpose

\`open-qem-bench\` is a public, reproducible benchmark for **quantum error mitigation (QEM)** methods on
**fixed, independently published hardware data**. Every method is scored on the same archived circuits,
counts, calibration snapshots and ideal values, so results can be re-run and checked by anyone.

Design goals:

1. **Fixed evidence.** Inputs are pinned third-party datasets. No method may add, drop or replace records.
2. **Reproducibility.** Every published number can be regenerated from the pinned data, the method adapter,
   and the recorded versions and hashes.
3. **Honest reporting.** Wins, losses and ties are all reported. Losses are never hidden or averaged away.
4. **Low barrier.** The reference baselines (Raw, M3) run locally with free, open-source tools and no paid API keys.
5. **Open participation.** Any team can add a method or dataset through a pull request.

## 2. Maintainer disclosure

This repository is maintained by **ZNEPro**, which also develops one of the methods under test (ZNEPro).
This is disclosed in the README, in every report, and in \`MAINTAINERS.md\`. To limit the effect of that
conflict of interest:

- Datasets come from **independent third parties** only (see §6).
- Metrics, tie tolerance, bootstrap settings and table formats are fixed in \`common/\` **before** a method is run,
  and apply identically to every method.
- Method authors are invited to submit or review their own method's adapter and settings (§9).
- Results of the maintainer's method are reported with the same loss tables as every other method.
- Governance proposal (open choice): invite at least one external reviewer/maintainer not affiliated with any
  participating method.

## 3. Repository layout

\`\`\`
open-qem-bench/
├── README.md
├── SPEC.md
├── CONTRIBUTING.md
├── MAINTAINERS.md            # maintainer disclosure and governance
├── LICENSE                   # Apache-2.0 (code in this repository)
├── NOTICE                    # attribution notices for derived results
├── CITATION.cff
├── requirements.txt          # pinned versions (numpy, pyyaml, qiskit, mthree, ...)
├── common/                   # shared, method-independent code
│   ├── schema.py             # record schema: counts, circuit, layout, calibration ref, observables
│   ├── observables.py        # expectation values and metrics from counts
│   ├── fetch.py              # clone upstream at pinned SHA into cache/ and verify the commit
│   ├── gates.py              # input validation incl. mandatory raw-match check
│   ├── stats.py              # MAE, paired differences, 95% paired bootstrap CIs, W/L/T
│   ├── manifest.py           # manifest writer/validator (versions, hashes)
│   └── report.py             # results.csv -> report.md (tables + loss lists)
├── datasets/
│   └── <slug>/
│       ├── source.yaml       # upstream repo, pinned commit SHA, licenses, citation, devices
│       ├── adapter.py        # upstream files -> common record schema
│       └── published.yaml    # where the upstream published raw numbers live (raw-match reference)
├── methods/
│   └── <method>/
│       ├── method.yaml       # track (A/B), version, inputs required, cost model, maintainer, disclosure
│       └── adapter.py        # implements the method interface (§5)
├── runs/
│   └── <YYYY-MM-DD>_<dataset>_<track>_<methods>/
│       ├── manifest.json     # required fields in §8
│       ├── results.csv       # one row per record x metric x method
│       ├── comparison.csv    # pairwise per-record comparisons
│       └── report.md         # generated tables, CIs, W/L/T, explicit loss lists
├── scripts/
│   ├── fetch_dataset.py
│   ├── run_track_a.py
│   ├── run_track_b.py
│   ├── compare.py
│   └── check_submission.py   # CI entry point
└── cache/                    # git-ignored; fetched upstream data lives here only
\`\`\`

\`cache/\` is git-ignored. CI fails if any file under \`datasets/\` or \`runs/\` contains upstream raw data
(counts files, calibration snapshots, notebooks with embedded data). Derived per-record outputs
(expectation values, errors) may be committed with attribution.

## 4. Two-track design

Methods differ in what they consume. Comparing a method that only post-processes one stored histogram
against a method that runs extra circuits on the QPU is only fair if the extra cost is explicit.
The benchmark therefore has two tracks, reported separately.

### Track A — Offline replay, zero extra shots

**Inputs:** the fixed λ = 1 counts of each record, the archived calibration snapshot taken with that job
(if the dataset has one), the compiled circuit and layout.
**Budget:** 0 extra shots, 0 extra circuits, 0 QPU time. Classical compute time is recorded but not scored.

| Method | Type | Calibration needed | Notes |
|---|---|---|---|
| Raw | baseline | no | unmitigated value from the stored counts |
| M3 (\`mthree\`) | readout mitigation | yes (readout) | free, open source; runs locally |
| Mitiq REM | readout mitigation | yes (readout calibration circuits/matrices) | only where the dataset archives the needed calibration |
| QREM | readout mitigation | yes (readout) | only where the dataset archives the needed calibration |
| ZNEPro (calibrated) | post-processing mitigation | yes (archived snapshot) | hosted API; pinned SDK and engine version recorded |
| ZNEPro (uncalibrated) | post-processing mitigation | no | reported as a separate arm |

Rules for Track A:

- A method may use only information archived with the record (counts, circuit, layout, that job's calibration snapshot).
- A method must not use the ideal value, other sessions' results, or any λ > 1 data.
- If a dataset has no calibration, only calibration-free arms are run, and the report says so.
- Methods that need a hosted service record the service version/engine version returned by the service.

### Track B — Live or multi-scale execution

**Inputs:** the circuit definition; the method may run additional circuits (noise-scaled circuits, calibration
circuits, noise-learning circuits) on a simulator or QPU.
**Budget (mandatory reporting):**

- **shot multiplier**: total shots used by the method divided by the baseline shots of the unmitigated run;
- **calibration-shot overhead**: shots spent on calibration/characterization circuits;
- **QPU-time budget**: QPU seconds (or provider billing units) where available, otherwise "not reported";
- number of distinct circuit executions.

| Method | Type | Notes |
|---|---|---|
| Mitiq ZNE | multi-scale ZNE | folding + extrapolation; runs on noisy simulator or QPU |
| \`qiskit-mitigation\` | ZNE, TREX, PEC, post-selection | IBM/Qiskit; some techniques need extra circuits |
| Qermit | ZNE, PEC (TKET) | Quantinuum |
| Academic methods | via PR | any published method with an adapter |
| Commercial services (e.g. Qedma QESEM, Q-CTRL Fire Opal, Algorithmiq TEM) | via PR, submitted by the vendor or a user with access | typically need live QPU access and credentials; results must include the budget fields above |

Rules for Track B:

- Track B results are never placed in the same ranking table as Track A results without the budget columns.
- Where a dataset already stores multi-scale data (e.g. λ = 1 and folded circuits), a Track B method may be
  replayed on those stored scaled counts; the report labels this "replayed multi-scale" and still reports the shot multiplier.
- Noisy-simulator Track B runs fix the noise model and seed in the manifest.

## 5. Method adapter interface

Each \`methods/<method>/adapter.py\` implements:

\`\`\`python
class Method:
    name: str            # e.g. "m3"
    track: str           # "A" or "B"
    version: str         # package version(s)

    def run(self, record: Record, context: Context) -> MethodResult:
        """Return mitigated values for every metric of the record, plus cost info."""
\`\`\`

\`MethodResult\` fields:

| field | meaning |
|---|---|
| \`values\` | \`{metric_name: mitigated_value}\` for every metric defined by the dataset adapter |
| \`extra_shots\` | 0 for Track A |
| \`shot_multiplier\` | 1.0 for Track A |
| \`calibration_shots\` | 0 if the archived snapshot is reused without new circuits |
| \`qpu_seconds\` | optional |
| \`status\` | \`ok\`, \`returned_raw\` (method declined to change the value), \`failed\` |
| \`notes\` | free text, e.g. internal method flags |

A failed record is reported as failed, never silently dropped. \`returned_raw\` counts as a tie.

## 6. Datasets

| slug | upstream | pinned commit | license (code / data) | devices | role |
|---|---|---|---|---|---|
| \`qbench\` | [asif-saad/qbench](https://github.com/asif-saad/qbench) | \`8654de15316ad6dd59b11e60fc855f664ec60880\` | MIT / CC BY 4.0 | \`ibm_kingston\`, \`ibm_marrakesh\`, \`iqm_garnet\` | v1 primary dataset; executed circuits archived; per-job calibration snapshots archived |
| \`zne_fsbv\` | [vicenzoscavino1999/zne-finite-shot-boundary-validation](https://github.com/vicenzoscavino1999/zne-finite-shot-boundary-validation) | \`4ce700adf5a53984f8e2e466233feb92a6785e7c\` | MIT / MIT | \`ibm_fez\`, \`ibm_kingston\`, \`ibm_marrakesh\` | candidate; **re-transpiled, may not match the executed circuits — lower confidence**; no calibration snapshots archived; stores multi-scale data (Track B replay possible) |

Dataset acceptance criteria:

1. Published by an independent third party (not by a participating method's vendor).
2. Hardware counts (not only simulator output) with shot counts.
3. Enough information to recompute the unmitigated ("raw") values and exact or published ideal values.
4. A license that permits reuse with attribution.
5. A confidence label: \`executed circuits replayed as archived\` or \`re-transpiled, may not match the executed circuits\`.

## 7. Data, licensing and attribution

- Code in this repository: Apache-2.0.
- Upstream data is fetched by \`scripts/fetch_dataset.py <slug>\` into \`cache/<slug>@<sha12>/\`, and the checkout
  is verified to be exactly the pinned commit. Upstream data is never committed.
- Derived results credit the upstream authors as their license requires. For CC BY 4.0 data, reports include
  the upstream title, authors, repository URL, pinned commit and license link.
- Updating a pinned SHA is a separate PR that re-runs every method and explains what changed upstream.

## 8. Manifest (required for every run)

\`runs/<run>/manifest.json\` must contain:

| field | description |
|---|---|
| \`dataset\`, \`upstream_repo\`, \`pinned_commit\` | dataset identity |
| \`dataset_confidence\` | confidence label |
| \`track\` | \`A\` or \`B\` |
| \`methods\` | list of \`{name, version, track, calibration_used}\` |
| \`engine_versions\` | engine/service versions for hosted methods (e.g. ZNEPro engine version) |
| \`python_version\`, \`package_versions\` | full environment pins |
| \`input_hashes\` | sha256 of every input record (counts, circuit, layout) |
| \`calibration_file_hashes\` | sha256 of every calibration snapshot used |
| \`raw_match\` | result of the raw-match gate: number checked, max abs difference, tolerance |
| \`excluded\` | excluded records with the gate that excluded them |
| \`bootstrap\` | \`B\`, \`seed\`, CI type |
| \`tie_tolerance\` | outcome tie tolerance |
| \`budget\` | per method: extra shots, shot multiplier, calibration shots, QPU time |
| \`created\` | timestamp with UTC offset |
| \`maintainer_disclosure\` | fixed text naming the maintainer |

## 9. Fairness and anti-bias rules

1. **Independent upstream data only.** No dataset produced by a participating method's vendor.
2. **Pinned commit SHA** for every dataset; verified at fetch time.
3. **Mandatory raw-match check.** Before any method runs, the unmitigated values and the upstream published raw
   numbers are recomputed from the stored counts and must agree within the dataset tolerance (qbench: 1e-9).
   Records that fail are excluded and listed in the manifest.
4. **Same inputs for all methods** within a track; same records, same metrics, same ideals.
5. **95% paired bootstrap CIs** for MAE and for paired differences (percentile bootstrap, fixed \`B\` and seed,
   recorded in the manifest). Row ordering used for the bootstrap is fixed and documented so CIs reproduce exactly.
6. **Win / loss / tie** per record and metric on absolute error to the ideal, with a fixed tie tolerance.
   Ties are reported separately, never counted as wins.
7. **Explicit loss reporting.** Every report contains a "Where each method loses" section listing losses
   against Raw and against each baseline, by device, family and circuit. Summary tables show losses in bold.
8. **Mandatory manifest** with versions, engine versions and input hashes (§8).
9. **Budget transparency.** Track B reports shot multiplier, calibration-shot overhead and QPU time.
10. **Maintainer disclosure** in README, reports and \`MAINTAINERS.md\`.
11. **No cherry-picking.** A submission covers every record of the dataset (or lists exclusions with reasons).
12. **Method authors' settings.** A method is first run with its documented default settings; author-tuned
    settings may be added as a separate, labelled variant.

## 10. Metrics

- Primary score: **mean absolute error (MAE)** to the ideal, per metric group.
- qbench metric groups: **headline** (\`signed_z_mean\` for BV, Grover, QFT round-trip; \`zz_mean\` for GHZ) and
  **parity** (\`parity\`).
- Paired difference of absolute errors between two methods, with 95% CI.
- W/L/T counts per comparison.
- Breakdowns by device, family and circuit.

## 11. Continuous integration

On every PR, CI:

1. checks that no upstream raw data is committed;
2. fetches each referenced dataset at its pinned SHA and verifies the commit;
3. runs the input gates including raw-match;
4. runs Raw and M3 on Track A datasets (no secrets needed);
5. regenerates \`report.md\` from \`results.csv\` and checks it matches the committed report;
6. validates the manifest schema;
7. checks the disclosure text is present.

Methods that need credentials (hosted APIs, live QPU) are run by the submitter; CI checks their committed
derived outputs, manifest and hashes, and maintainers may re-run them.

## 12. Roadmap (proposal)

- v1: Track A on \`qbench\` (3 QPUs, 252 circuits): Raw, M3, ZNEPro (calibrated), ZNEPro (uncalibrated).
- v1.x: add Mitiq REM / QREM where calibration allows.
- v2: Track B on noisy simulators with equal shot budgets; optional \`zne_fsbv\` replay (with its confidence label).
- Later: external datasets contributed by the community; external maintainers.
