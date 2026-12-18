# open-qem-bench

**A public, reproducible benchmark for quantum error mitigation (QEM) on fixed, independently published hardware data.**

> Maintained by **ZNEPro**, which also develops one of the methods compared here.
> See [Maintainer disclosure](#maintainer-disclosure).

## What this is

Error-mitigation tools are hard to compare: each paper uses its own circuits, devices, shot budgets and
metrics. \`open-qem-bench\` fixes the evidence. Every method is scored on the **same archived hardware counts,
circuits, calibration snapshots and ideal values** from third-party datasets pinned to a commit SHA, and every
result is regenerated from those inputs with recorded versions and hashes.

- **Track A — offline replay, zero extra shots.** Input is one stored λ = 1 histogram per circuit plus the
  archived calibration snapshot. Baselines: Raw, M3 (\`mthree\`), Mitiq REM / QREM where calibration allows,
  ZNEPro (calibrated and uncalibrated).
- **Track B — live or multi-scale execution.** Methods that run extra circuits (Mitiq ZNE, \`qiskit-mitigation\`,
  Qermit, academic methods, commercial services). Shot multiplier, calibration-shot overhead and QPU time are
  reported next to every result.

Full design: [SPEC.md](SPEC.md). How to contribute: [CONTRIBUTING.md](CONTRIBUTING.md).

## Current results: qbench, 3 QPUs, 252 circuits (Track A)

Dataset: [asif-saad/qbench](https://github.com/asif-saad/qbench) at commit
\`8654de15316ad6dd59b11e60fc855f664ec60880\`. 7 sessions per device, 12 circuits per session
(GHZ, Bernstein–Vazirani, Grover, QFT round-trip), 84 circuits per device.
Shots per circuit: 8192 on IBM, 2048 on IQM Garnet. The study itself applies no error mitigation.

Methods compared:

- **Raw** — unmitigated value from the stored counts.
- **M3** — \`mthree\` 3.0.0 readout mitigation using the archived per-job calibration snapshot.
- **ZNEPro (calibrated)** — ZNEPro post-processing using the same archived per-job calibration snapshot.
  IBM runs: engine 0.2.0, SDK \`znepro\` 1.4.2. IQM Garnet run: engine 0.2.0, SDK \`znepro\` 1.4.5.

All three use **0 extra shots**. Score: mean absolute error (MAE) to the ideal; lower is better.
Intervals are 95% percentile bootstrap CIs (B = 10000, seed 20261217). W/L/T = wins / **losses** / ties
on absolute error per circuit (tie tolerance 1e-9).

### Headline metric (\`signed_z_mean\`, \`zz_mean\`)

| QPU | n | Raw MAE [95% CI] | M3 MAE [95% CI] | ZNEPro (cal) MAE [95% CI] | ZNEPro (cal) − M3 [95% CI] | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) vs M3 (W/**L**/T) | M3 vs Raw (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|
| \`ibm_kingston\` | 84 | 0.2238 [0.1692, 0.2839] | 0.2064 [0.1499, 0.2680] | 0.1646 [0.1123, 0.2230] | -0.0418 [-0.0529, -0.0308] | 82 / **2** / 0 | 68 / **16** / 0 | 79 / **5** / 0 |
| \`ibm_marrakesh\` | 84 | 0.2747 [0.2163, 0.3366] | 0.2537 [0.1938, 0.3167] | 0.2058 [0.1494, 0.2661] | -0.0478 [-0.0605, -0.0360] | 83 / **1** / 0 | 71 / **13** / 0 | 81 / **3** / 0 |
| \`iqm_garnet\` | 84 | 0.3900 [0.3133, 0.4684] | 0.3533 [0.2729, 0.4354] | 0.3120 [0.2332, 0.3951] | -0.0413 [-0.0554, -0.0280] | 78 / **6** / 0 | 66 / **18** / 0 | 79 / **5** / 0 |
| **All 3 QPUs** | 252 | 0.2962 [0.2590, 0.3356] | 0.2711 [0.2327, 0.3117] | 0.2275 [0.1900, 0.2670] | -0.0436 [-0.0510, -0.0366] | 243 / **9** / 0 | 205 / **47** / 0 | 239 / **13** / 0 |

### Parity metric (\`parity\`)

| QPU | n | Raw MAE [95% CI] | M3 MAE [95% CI] | ZNEPro (cal) MAE [95% CI] | ZNEPro (cal) − M3 [95% CI] | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) vs M3 (W/**L**/T) | M3 vs Raw (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|
| \`ibm_kingston\` | 84 | 0.3296 [0.2692, 0.3925] | 0.2875 [0.2257, 0.3528] | 0.2586 [0.2015, 0.3204] | -0.0289 [-0.0376, -0.0202] | 69 / **15** / 0 | 61 / **23** / 0 | 82 / **2** / 0 |
| \`ibm_marrakesh\` | 84 | 0.4173 [0.3452, 0.4893] | 0.3705 [0.2955, 0.4461] | 0.3351 [0.2619, 0.4107] | -0.0354 [-0.0477, -0.0246] | 72 / **12** / 0 | 67 / **17** / 0 | 80 / **4** / 0 |
| \`iqm_garnet\` | 84 | 0.5086 [0.4328, 0.5827] | 0.4220 [0.3391, 0.5067] | 0.3923 [0.3076, 0.4796] | -0.0298 [-0.0403, -0.0200] | 73 / **11** / 0 | 59 / **25** / 0 | 73 / **11** / 0 |
| **All 3 QPUs** | 252 | 0.4185 [0.3785, 0.4596] | 0.3600 [0.3178, 0.4041] | 0.3287 [0.2871, 0.3722] | -0.0313 [-0.0375, -0.0256] | 214 / **38** / 0 | 187 / **65** / 0 | 235 / **17** / 0 |

Paired differences: negative means the first method has lower error.

### Where each method loses / caveats

These results are specific to this dataset, these devices and these software versions. Read the losses before
the averages.

**ZNEPro (calibrated) loses to Raw on 9 of 252 headline circuits:**

| Record | Raw value | M3 value | ZNEPro (cal) value | Ideal | \|err\| Raw | \|err\| ZNEPro (cal) |
|---|---|---|---|---|---|---|
| S04/\`iqm_garnet\`/\`grover_5\` | -0.0984 | -0.0989 | -0.1845 | 0.9992 | 1.0976 | 1.1837 |
| S03/\`ibm_marrakesh\`/\`grover_5\` | -0.0492 | -0.0467 | -0.1294 | 0.9992 | 1.0484 | 1.1285 |
| S03/\`iqm_garnet\`/\`grover_5\` | -0.0369 | -0.0058 | -0.1149 | 0.9992 | 1.0361 | 1.1141 |
| S03/\`ibm_kingston\`/\`grover_5\` | -0.0555 | -0.0580 | -0.1188 | 0.9992 | 1.0547 | 1.1180 |
| S02/\`iqm_garnet\`/\`grover_5\` | -0.0428 | -0.0273 | -0.0918 | 0.9992 | 1.0419 | 1.0910 |
| S05/\`iqm_garnet\`/\`grover_5\` | -0.0783 | -0.0666 | -0.1214 | 0.9992 | 1.0775 | 1.1205 |
| S07/\`iqm_garnet\`/\`grover_5\` | -0.0430 | -0.0439 | -0.0780 | 0.9992 | 1.0421 | 1.0772 |
| S01/\`iqm_garnet\`/\`grover_5\` | -0.0574 | -0.0630 | -0.0897 | 0.9992 | 1.0566 | 1.0889 |
| S02/\`ibm_kingston\`/\`qft_7\` | -0.0888 | -0.0963 | -0.1077 | 1.0000 | 1.0888 | 1.1077 |

- **\`grover_5\` is the weak spot.** 8 of the 9 headline losses to Raw are \`grover_5\`, where the raw value has the
  wrong sign (large error, above 1). On IQM Garnet, ZNEPro (calibrated) is worse than Raw on 6 of 7 \`grover_5\`
  sessions, and the IQM Garnet \`grover\` family as a whole is close to M3: 11 wins / **10 losses** vs M3,
  paired difference -0.0069 [-0.0343, 0.0192].
- **Parity losses to Raw.** ZNEPro (calibrated) loses to Raw on 38 of 252 parity values; 29 of those are GHZ
  parity, whose ideal is 0 for odd qubit counts, so rescaling the measured value cannot help and can move it
  further away. On \`ibm_kingston\` GHZ parity, ZNEPro (calibrated) MAE is 0.0544 vs 0.0483 for M3
  (8 wins / **13 losses** vs M3).
- **Shallow \`bv\` / \`ghz\` circuits vs M3.** Of the 47 headline losses to M3, 34 are \`bv\` or \`ghz\` circuits, and
  the largest of those gaps is +0.0108 in absolute error. On \`ibm_kingston\` \`bv\`, ZNEPro (calibrated) and M3 are
  close: 10 wins / **11 losses**, paired difference -0.0019 [-0.0043, +0.0004] (CI crosses zero).
- **M3 also loses sometimes:** 13 of 252 headline and 17 of 252 parity values are worse than Raw with M3.

**Without calibration, ZNEPro behaves very differently:**

- qbench, IBM, uncalibrated (engine 0.2.0, SDK 1.4.2): headline 39 wins, **3 losses**, 126 ties vs Raw over
  168 circuits; MAE 0.2493 (Raw) → 0.2287. On \`bv\` and \`ghz\` it returned the raw value in every case (ties).
- qbench, IQM Garnet, uncalibrated (engine 0.2.0, SDK 1.4.4): headline 22 wins, **6 losses**, 56 ties vs Raw
  over 84 circuits; MAE 0.3900 (Raw) → 0.3901. All 6 losses are \`grover_5\`. Against calibrated M3 it lost
  81 of 84 headline circuits (MAE 0.3533 for M3).
- \`zne_fsbv\` (candidate dataset, uncalibrated, **re-transpiled, may not match the executed circuits — lower
  confidence**): 101 circuits, 0 wins, 0 losses, 101 ties vs Raw; MAE 0.1034 → 0.1034. The dataset's published
  ZNE (which uses extra scaled shots) has MAE 0.0681, and 0.0687 at equal total shot budget; ZNEPro was closer
  than the equal-budget published ZNE on 18 instances and **further on 83**.

**Other caveats**

- Track A compares post-processing of the same stored shots. It says nothing about methods that spend extra
  shots or QPU time (Track B).
- M3 corrects readout error only; it is a strong, free baseline, not a full QEM method.
- ZNEPro is a hosted API. Re-running its arm needs an API key; Raw and M3 do not (see Quick start).
- Bootstrap CI endpoints depend on row order; the benchmark fixes and documents the order so CIs reproduce exactly.
- **IBM ZNEPro rows predate later server-side changes.** The IBM calibrated ZNEPro values come from the morning
  run of 2026-12-17 (PT). Server-side changes deployed later that day are reflected in the IQM Garnet 1.4.5 run
  but not in the IBM rows, which were not re-run.

## Quick start (Raw and M3, no paid API keys)

```bash
git clone https://github.com/Znepro/open-qem-bench
cd open-qem-bench
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt   # numpy, scipy, PyYAML, qiskit, mthree; Python 3.10-3.12 (mthree 3.0.0 has no wheels for 3.13)

# fetch asif-saad/qbench at the pinned commit into cache/ (git-ignored) and verify the commit
.venv/bin/python scripts/fetch_dataset.py qbench

# input gates (incl. raw-match) and the Raw and M3 baselines on all 252 circuits, locally
.venv/bin/python scripts/run_track_a.py qbench --methods raw,m3 --out runs/local_qbench_A_raw-m3

# tables: MAE, 95% bootstrap CIs, W/L/T, loss lists
.venv/bin/python scripts/compare.py runs/local_qbench_A_raw-m3
```

Expected (headline, all 3 QPUs, 252 circuits): Raw MAE `0.2962 [0.2590, 0.3356]`, M3 MAE
`0.2711 [0.2327, 0.3117]`, M3 vs Raw `239 / 13 / 0`. The raw-match gate reports `441/441` checks passed.

To score your Raw and M3 results against the committed ZNEPro (calibrated) derived results, add them
from the published run and compare:

```bash
.venv/bin/python scripts/run_track_a.py qbench --methods raw,m3 \
    --merge-from runs/2026-12-17_qbench_A_raw-m3-znepro-calibrated --out runs/local_qbench_A_raw-m3-znepro
.venv/bin/python scripts/compare.py runs/local_qbench_A_raw-m3-znepro
```

Expected (headline, all 3 QPUs): ZNEPro (cal) MAE `0.2275 [0.1900, 0.2670]`, vs M3 `205 / 47 / 0`,
vs Raw `243 / 9 / 0`.

Optional: to re-run the ZNEPro arm itself, install `znepro==1.4.5`, set `ZNEPRO_API_KEY` (free starter
credit is available at [znepro.com](https://www.znepro.com)) and add `znepro-calibrated` to `--methods`.
This calls the hosted API and consumes EMS credit. It is not needed for anything above.

### Published run

[`runs/2026-12-17_qbench_A_raw-m3-znepro-calibrated/`](runs/2026-12-17_qbench_A_raw-m3-znepro-calibrated/)
contains the derived per-record results for Raw, M3 and ZNEPro (calibrated):

- `results.csv` — one row per record × metric × method (value, ideal, absolute error, status);
- `comparison.csv` — pairwise per-record comparisons;
- `report.md` — generated tables, CIs, W/L/T and every loss listed;
- `manifest.json` — versions, input and calibration hashes, raw-match result, bootstrap settings, row order.

Check it with `.venv/bin/python scripts/check_submission.py runs/2026-12-17_qbench_A_raw-m3-znepro-calibrated --check-report`.
The ZNEPro values are the verified derived outputs of the 2026-12-17 calibrated replays (SDK `znepro` 1.4.2 on
IBM, 1.4.5 on IQM Garnet, engine 0.2.0); Raw and M3 are regenerated by the harness in this repository.

### Layout

| Path | What |
|---|---|
| `common/` | record schema, observables, fetch/verify, input gates, fixed statistics, manifest, report |
| `datasets/qbench/` | `source.yaml` (pinned commit, licenses), `adapter.py`, `published.yaml` (raw-match reference) |
| `methods/{raw,m3,znepro-calibrated}/` | `method.yaml` and `adapter.py` (SPEC.md §5 interface) |
| `scripts/` | `fetch_dataset.py`, `run_track_a.py`, `compare.py`, `check_submission.py` |
| `runs/` | published derived results and manifests |
| `cache/` | fetched upstream data (git-ignored, never committed) |

## Add a method or dataset

Open a pull request:

- **Method:** add \`methods/<name>/adapter.py\` and \`methods/<name>/method.yaml\` (track, version, inputs,
  cost model, who maintains it), run it on every record of the dataset, and commit \`runs/<run>/\` with
  \`manifest.json\`, \`results.csv\` and the generated \`report.md\`.
- **Dataset:** add \`datasets/<slug>/source.yaml\` (upstream repo, pinned commit SHA, licenses, citation),
  \`adapter.py\` and \`published.yaml\`. Do not commit upstream data.

Details and the CI checklist: [CONTRIBUTING.md](CONTRIBUTING.md). Authors of other mitigation tools are
welcome to submit or review the adapter for their own method.

## Maintainer disclosure

\`open-qem-bench\` is maintained by **ZNEPro**, the developer of the ZNEPro mitigation API, which is one of the
methods under test. Datasets are independent third-party publications pinned by commit; metrics and reporting
rules are fixed for all methods; losses are reported for every method, including ZNEPro.

## License and attribution

- Code in this repository: Apache-2.0.
- Data is not redistributed here. \`qbench\` data is © its authors and licensed CC BY 4.0 (code MIT);
  please cite qbench as described in its \`CITATION.cff\` when using results derived from it.
