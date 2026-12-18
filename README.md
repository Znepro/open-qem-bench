# open-qem-bench

**A public, reproducible benchmark for quantum error mitigation (QEM) on fixed, independently published hardware data.**

> Maintained by **ZNEPro**, which also develops one of the methods compared here.
> See [Maintainer disclosure](#maintainer-disclosure).

## What this is

Error-mitigation tools are hard to compare: each paper uses its own circuits, devices, shot budgets and
metrics. `open-qem-bench` fixes the evidence. Every method is scored on the **same archived hardware counts,
circuits, calibration snapshots and ideal values** from third-party datasets pinned to a commit SHA, and every
result is regenerated from those inputs with recorded versions and hashes.

- **Track A — offline replay, zero extra shots.** Input is one stored λ = 1 histogram per circuit plus the
  archived calibration snapshot. Baselines: Raw, M3 (`mthree`), Mitiq REM / QREM where calibration allows,
  ZNEPro (calibrated and uncalibrated).
- **Track B — live or multi-scale execution.** Methods that run extra circuits (Mitiq ZNE, `qiskit-mitigation`,
  Qermit, academic methods, commercial services). Shot multiplier, calibration-shot overhead and QPU time are
  reported next to every result.

Full design: [SPEC.md](SPEC.md). How to contribute: [CONTRIBUTING.md](CONTRIBUTING.md).

## Current results: qbench, 3 QPUs, 252 circuits (Track A)

Dataset: [asif-saad/qbench](https://github.com/asif-saad/qbench) at commit
`8654de15316ad6dd59b11e60fc855f664ec60880`. 7 sessions per device, 12 circuits per session
(GHZ, Bernstein–Vazirani, Grover, QFT round-trip), 84 circuits per device.
Shots per circuit: 8192 on IBM, 2048 on IQM Garnet. The study itself applies no error mitigation.

Methods compared:

- **Raw** — unmitigated value from the stored counts.
- **M3** — `mthree` 3.0.0 readout mitigation using the archived per-job calibration snapshot.
- **Mitiq REM** — `mitiq` 1.1.0 readout error mitigation (`mitiq.rem`), direct inversion of the tensor
  product of single-qubit confusion matrices built from the same archived per-job readout error rates as M3.
- **ZNEPro (calibrated)** — ZNEPro post-processing using the same archived per-job calibration snapshot.
  IBM runs: engine 0.2.0, SDK `znepro` 1.4.2. IQM Garnet run: engine 0.2.0, SDK `znepro` 1.4.5.

All four use **0 extra shots**. Score: mean absolute error (MAE) to the ideal; lower is better.
Intervals are 95% percentile bootstrap CIs (B = 10000, seed 20261217). W/L/T = wins / **losses** / ties
on absolute error per circuit (tie tolerance 1e-9).

### Headline metric (`signed_z_mean`, `zz_mean`)

| QPU | n | Raw MAE [95% CI] | M3 MAE [95% CI] | Mitiq REM MAE [95% CI] | ZNEPro (cal) MAE [95% CI] | M3 − Raw [95% CI] | M3 vs Raw (W/**L**/T) | Mitiq REM − Raw [95% CI] | Mitiq REM vs Raw (W/**L**/T) | Mitiq REM − M3 [95% CI] | Mitiq REM vs M3 (W/**L**/T) | ZNEPro (cal) − Raw [95% CI] | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) − M3 [95% CI] | ZNEPro (cal) vs M3 (W/**L**/T) | ZNEPro (cal) − Mitiq REM [95% CI] | ZNEPro (cal) vs Mitiq REM (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ibm_kingston` | 84 | 0.2238 [0.1692, 0.2839] | 0.2064 [0.1499, 0.2680] | 0.2061 [0.1496, 0.2679] | 0.1646 [0.1123, 0.2230] | -0.0175 [-0.0205, -0.0146] | 79 / **5** / 0 | -0.0177 [-0.0208, -0.0148] | 79 / **5** / 0 | -0.0002 [-0.0003, -0.0001] | 52 / **23** / 9 | -0.0592 [-0.0697, -0.0491] | 82 / **2** / 0 | -0.0418 [-0.0529, -0.0308] | 68 / **16** / 0 | -0.0416 [-0.0527, -0.0306] | 66 / **18** / 0 |
| `ibm_marrakesh` | 84 | 0.2747 [0.2163, 0.3366] | 0.2537 [0.1938, 0.3167] | 0.2538 [0.1940, 0.3168] | 0.2058 [0.1494, 0.2661] | -0.0211 [-0.0248, -0.0175] | 81 / **3** / 0 | -0.0210 [-0.0248, -0.0174] | 81 / **3** / 0 | +0.0001 [-0.0002, +0.0004] | 66 / **16** / 2 | -0.0689 [-0.0809, -0.0576] | 83 / **1** / 0 | -0.0478 [-0.0605, -0.0360] | 71 / **13** / 0 | -0.0479 [-0.0605, -0.0361] | 71 / **13** / 0 |
| `iqm_garnet` | 84 | 0.3900 [0.3133, 0.4684] | 0.3533 [0.2729, 0.4354] | 0.3521 [0.2712, 0.4345] | 0.3120 [0.2332, 0.3951] | -0.0367 [-0.0425, -0.0310] | 79 / **5** / 0 | -0.0379 [-0.0443, -0.0317] | 79 / **5** / 0 | -0.0012 [-0.0021, -0.0004] | 64 / **19** / 1 | -0.0780 [-0.0915, -0.0649] | 78 / **6** / 0 | -0.0413 [-0.0554, -0.0280] | 66 / **18** / 0 | -0.0401 [-0.0542, -0.0267] | 66 / **18** / 0 |
| **All 3 QPUs** | 252 | 0.2962 [0.2590, 0.3356] | 0.2711 [0.2327, 0.3117] | 0.2707 [0.2323, 0.3114] | 0.2275 [0.1900, 0.2670] | -0.0251 [-0.0277, -0.0224] | 239 / **13** / 0 | -0.0255 [-0.0283, -0.0227] | 239 / **13** / 0 | -0.0004 [-0.0008, -0.0001] | 182 / **58** / 12 | -0.0687 [-0.0758, -0.0618] | 243 / **9** / 0 | -0.0436 [-0.0510, -0.0366] | 205 / **47** / 0 | -0.0432 [-0.0506, -0.0361] | 203 / **49** / 0 |

### Parity metric (`parity`)

| QPU | n | Raw MAE [95% CI] | M3 MAE [95% CI] | Mitiq REM MAE [95% CI] | ZNEPro (cal) MAE [95% CI] | M3 − Raw [95% CI] | M3 vs Raw (W/**L**/T) | Mitiq REM − Raw [95% CI] | Mitiq REM vs Raw (W/**L**/T) | Mitiq REM − M3 [95% CI] | Mitiq REM vs M3 (W/**L**/T) | ZNEPro (cal) − Raw [95% CI] | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) − M3 [95% CI] | ZNEPro (cal) vs M3 (W/**L**/T) | ZNEPro (cal) − Mitiq REM [95% CI] | ZNEPro (cal) vs Mitiq REM (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ibm_kingston` | 84 | 0.3296 [0.2692, 0.3925] | 0.2875 [0.2257, 0.3528] | 0.2875 [0.2257, 0.3528] | 0.2586 [0.2015, 0.3204] | -0.0421 [-0.0507, -0.0342] | 82 / **2** / 0 | -0.0421 [-0.0507, -0.0342] | 82 / **2** / 0 | +0.0000 [-0.0001, +0.0001] | 28 / **54** / 2 | -0.0710 [-0.0823, -0.0596] | 69 / **15** / 0 | -0.0289 [-0.0376, -0.0202] | 61 / **23** / 0 | -0.0289 [-0.0376, -0.0202] | 61 / **23** / 0 |
| `ibm_marrakesh` | 84 | 0.4173 [0.3452, 0.4893] | 0.3705 [0.2955, 0.4461] | 0.3708 [0.2955, 0.4464] | 0.3351 [0.2619, 0.4107] | -0.0468 [-0.0588, -0.0357] | 80 / **4** / 0 | -0.0465 [-0.0585, -0.0353] | 80 / **4** / 0 | +0.0003 [-0.0001, +0.0009] | 40 / **43** / 1 | -0.0822 [-0.0976, -0.0670] | 72 / **12** / 0 | -0.0354 [-0.0477, -0.0246] | 67 / **17** / 0 | -0.0357 [-0.0484, -0.0247] | 67 / **17** / 0 |
| `iqm_garnet` | 84 | 0.5086 [0.4328, 0.5827] | 0.4220 [0.3391, 0.5067] | 0.4211 [0.3378, 0.5064] | 0.3923 [0.3076, 0.4796] | -0.0865 [-0.1092, -0.0650] | 73 / **11** / 0 | -0.0875 [-0.1107, -0.0655] | 73 / **11** / 0 | -0.0010 [-0.0021, +0.0001] | 38 / **46** / 0 | -0.1163 [-0.1420, -0.0908] | 73 / **11** / 0 | -0.0298 [-0.0403, -0.0200] | 59 / **25** / 0 | -0.0288 [-0.0394, -0.0191] | 59 / **24** / 1 |
| **All 3 QPUs** | 252 | 0.4185 [0.3785, 0.4596] | 0.3600 [0.3178, 0.4041] | 0.3598 [0.3177, 0.4038] | 0.3287 [0.2871, 0.3722] | -0.0585 [-0.0677, -0.0496] | 235 / **17** / 0 | -0.0587 [-0.0681, -0.0497] | 235 / **17** / 0 | -0.0002 [-0.0006, +0.0002] | 106 / **143** / 3 | -0.0898 [-0.1008, -0.0793] | 214 / **38** / 0 | -0.0313 [-0.0375, -0.0256] | 187 / **65** / 0 | -0.0311 [-0.0374, -0.0254] | 187 / **64** / 1 |

Paired differences: negative means the first method has lower error.

### Where each method loses / caveats

These results are specific to this dataset, these devices and these software versions. Read the losses before
the averages.

**ZNEPro (calibrated) loses to Raw on 9 of 252 headline circuits:**

| Record | Raw value | M3 value | ZNEPro (cal) value | Ideal | \|err\| Raw | \|err\| ZNEPro (cal) |
|---|---|---|---|---|---|---|
| S04/`iqm_garnet`/`grover_5` | -0.0984 | -0.0989 | -0.1845 | 0.9992 | 1.0976 | 1.1837 |
| S03/`ibm_marrakesh`/`grover_5` | -0.0492 | -0.0467 | -0.1294 | 0.9992 | 1.0484 | 1.1285 |
| S03/`iqm_garnet`/`grover_5` | -0.0369 | -0.0058 | -0.1149 | 0.9992 | 1.0361 | 1.1141 |
| S03/`ibm_kingston`/`grover_5` | -0.0555 | -0.0580 | -0.1188 | 0.9992 | 1.0547 | 1.1180 |
| S02/`iqm_garnet`/`grover_5` | -0.0428 | -0.0273 | -0.0918 | 0.9992 | 1.0419 | 1.0910 |
| S05/`iqm_garnet`/`grover_5` | -0.0783 | -0.0666 | -0.1214 | 0.9992 | 1.0775 | 1.1205 |
| S07/`iqm_garnet`/`grover_5` | -0.0430 | -0.0439 | -0.0780 | 0.9992 | 1.0421 | 1.0772 |
| S01/`iqm_garnet`/`grover_5` | -0.0574 | -0.0630 | -0.0897 | 0.9992 | 1.0566 | 1.0889 |
| S02/`ibm_kingston`/`qft_7` | -0.0888 | -0.0963 | -0.1077 | 1.0000 | 1.0888 | 1.1077 |

- **`grover_5` is the weak spot.** 8 of the 9 headline losses to Raw are `grover_5`, where the raw value has the
  wrong sign (large error, above 1). On IQM Garnet, ZNEPro (calibrated) is worse than Raw on 6 of 7 `grover_5`
  sessions, and the IQM Garnet `grover` family as a whole is close to M3: 11 wins / **10 losses** vs M3,
  paired difference -0.0069 [-0.0343, 0.0192].
- **Parity losses to Raw.** ZNEPro (calibrated) loses to Raw on 38 of 252 parity values; 29 of those are GHZ
  parity, whose ideal is 0 for odd qubit counts, so rescaling the measured value cannot help and can move it
  further away. On `ibm_kingston` GHZ parity, ZNEPro (calibrated) MAE is 0.0544 vs 0.0483 for M3
  (8 wins / **13 losses** vs M3).
- **Shallow `bv` / `ghz` circuits vs M3.** Of the 47 headline losses to M3, 34 are `bv` or `ghz` circuits, and
  the largest of those gaps is +0.0108 in absolute error. On `ibm_kingston` `bv`, ZNEPro (calibrated) and M3 are
  close: 10 wins / **11 losses**, paired difference -0.0019 [-0.0043, +0.0004] (CI crosses zero).
- **M3 also loses sometimes:** 13 of 252 headline and 17 of 252 parity values are worse than Raw with M3.

**Mitiq REM compared with M3 and ZNEPro:**

- **Mitiq REM and M3 are close but not identical.** Both use the same archived single-qubit readout error
  rates. Headline MAE is 0.2707 (Mitiq REM) vs 0.2711 (M3); Mitiq REM vs M3 is 182 wins / **58 losses** /
  12 ties on headline and 106 / **143** / 3 on parity. The per-circuit gaps are small: the largest headline
  gap is 0.0170 where Mitiq REM loses and 0.0157 where it wins. On parity, M3 is ahead more often than not.
- **Mitiq REM beats ZNEPro (calibrated) on some circuits:** ZNEPro (calibrated) loses to Mitiq REM on 49 of
  252 headline values (24 of them `bv_4` or `bv_6`, 8 of them `grover_5`) and on 64 of 252 parity values
  (33 of them GHZ parity).
- **Mitiq REM also loses to Raw sometimes:** 13 of 252 headline values (8 of them `grover_5`) and 17 of 252
  parity values.
- **Unphysical values:** Mitiq REM applies the direct inverse without clipping, so 32 of its 504 mitigated
  values fall outside [-1, 1] (largest absolute value 1.3711). They are scored as returned.

**Without calibration, ZNEPro behaves very differently:**

- qbench, IBM, uncalibrated (engine 0.2.0, SDK 1.4.2): headline 39 wins, **3 losses**, 126 ties vs Raw over
  168 circuits; MAE 0.2493 (Raw) → 0.2287. On `bv` and `ghz` it returned the raw value in every case (ties).
- qbench, IQM Garnet, uncalibrated (engine 0.2.0, SDK 1.4.4): headline 22 wins, **6 losses**, 56 ties vs Raw
  over 84 circuits; MAE 0.3900 (Raw) → 0.3901. All 6 losses are `grover_5`. Against calibrated M3 it lost
  81 of 84 headline circuits (MAE 0.3533 for M3).
- `zne_fsbv` (candidate dataset, uncalibrated, **re-transpiled, may not match the executed circuits — lower
  confidence**): 101 circuits, 0 wins, 0 losses, 101 ties vs Raw; MAE 0.1034 → 0.1034. The dataset's published
  ZNE (which uses extra scaled shots) has MAE 0.0681, and 0.0687 at equal total shot budget; ZNEPro was closer
  than the equal-budget published ZNE on 18 instances and **further on 83**.

**Other caveats**

- Track A compares post-processing of the same stored shots. It says nothing about methods that spend extra
  shots or QPU time (Track B).
- M3 and Mitiq REM correct readout error only; they are strong, free baselines, not full QEM methods.
- Mitiq is GPL-3.0 licensed. It is installed as a dependency and is not vendored in this Apache-2.0 repository.
- ZNEPro is a hosted API. Re-running its arm needs an API key; Raw, M3 and Mitiq REM do not (see Quick start).
- Bootstrap CI endpoints depend on row order; the benchmark fixes and documents the order so CIs reproduce exactly.
- **IBM ZNEPro rows predate later server-side changes.** The IBM calibrated ZNEPro values come from the morning
  run of 2026-12-17 (PT). Server-side changes deployed later that day are reflected in the IQM Garnet 1.4.5 run
  but not in the IBM rows, which were not re-run.

## Quick start (Raw, M3 and Mitiq REM, no paid API keys)

```bash
git clone https://github.com/Znepro/open-qem-bench
cd open-qem-bench
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt   # numpy, scipy, PyYAML, qiskit, mthree, mitiq; Python 3.11-3.12 (mitiq needs >=3.11; mthree 3.0.0 has no wheels for 3.13)

# fetch asif-saad/qbench at the pinned commit into cache/ (git-ignored) and verify the commit
.venv/bin/python scripts/fetch_dataset.py qbench

# input gates (incl. raw-match) and the Raw, M3 and Mitiq REM baselines on all 252 circuits, locally
.venv/bin/python scripts/run_track_a.py qbench --methods raw,m3,mitiq-rem --out runs/local_qbench_A_raw-m3-mitiq-rem

# tables: MAE, 95% bootstrap CIs, W/L/T, loss lists
.venv/bin/python scripts/compare.py runs/local_qbench_A_raw-m3-mitiq-rem
```

Expected (headline, all 3 QPUs, 252 circuits): Raw MAE `0.2962 [0.2590, 0.3356]`, M3 MAE
`0.2711 [0.2327, 0.3117]`, Mitiq REM MAE `0.2707 [0.2323, 0.3114]`, M3 vs Raw `239 / 13 / 0`,
Mitiq REM vs M3 `182 / 58 / 12`. The raw-match gate reports `441/441` checks passed.

To score your Raw, M3 and Mitiq REM results against the committed ZNEPro (calibrated) derived results, add them
from the published run and compare:

```bash
.venv/bin/python scripts/run_track_a.py qbench --methods raw,m3,mitiq-rem \
    --merge-from runs/2026-12-18_qbench_A_raw-m3-mitiq-rem-znepro-calibrated --out runs/local_qbench_A_all
.venv/bin/python scripts/compare.py runs/local_qbench_A_all
```

Expected (headline, all 3 QPUs): ZNEPro (cal) MAE `0.2275 [0.1900, 0.2670]`, vs M3 `205 / 47 / 0`,
vs Mitiq REM `203 / 49 / 0`, vs Raw `243 / 9 / 0`.

Optional: to re-run the ZNEPro arm itself, install `znepro==1.4.5`, set `ZNEPRO_API_KEY` (free starter
credit is available at [znepro.com](https://www.znepro.com)) and add `znepro-calibrated` to `--methods`.
This calls the hosted API and consumes EMS credit. It is not needed for anything above.

### Published run

[`runs/2026-12-18_qbench_A_raw-m3-mitiq-rem-znepro-calibrated/`](runs/2026-12-18_qbench_A_raw-m3-mitiq-rem-znepro-calibrated/)
contains the derived per-record results for Raw, M3, Mitiq REM and ZNEPro (calibrated). The earlier run
[`runs/2026-12-17_qbench_A_raw-m3-znepro-calibrated/`](runs/2026-12-17_qbench_A_raw-m3-znepro-calibrated/)
(Raw, M3, ZNEPro) is kept for history; its Raw, M3 and ZNEPro values are identical to the new run.

- `results.csv` — one row per record × metric × method (value, ideal, absolute error, status);
- `comparison.csv` — pairwise per-record comparisons;
- `report.md` — generated tables, CIs, W/L/T and every loss listed;
- `manifest.json` — versions, input and calibration hashes, raw-match result, bootstrap settings, row order.

Check it with `.venv/bin/python scripts/check_submission.py runs/2026-12-18_qbench_A_raw-m3-mitiq-rem-znepro-calibrated --check-report`.
The ZNEPro values are the verified derived outputs of the 2026-12-17 calibrated replays (SDK `znepro` 1.4.2 on
IBM, 1.4.5 on IQM Garnet, engine 0.2.0); Raw, M3 and Mitiq REM are regenerated by the harness in this repository.

### Layout

| Path | What |
|---|---|
| `common/` | record schema, observables, fetch/verify, input gates, fixed statistics, manifest, report |
| `datasets/qbench/` | `source.yaml` (pinned commit, licenses), `adapter.py`, `published.yaml` (raw-match reference) |
| `methods/{raw,m3,mitiq-rem,znepro-calibrated}/` | `method.yaml` and `adapter.py` (SPEC.md §5 interface) |
| `scripts/` | `fetch_dataset.py`, `run_track_a.py`, `compare.py`, `check_submission.py` |
| `runs/` | published derived results and manifests |
| `cache/` | fetched upstream data (git-ignored, never committed) |

## Add a method or dataset

Open a pull request:

- **Method:** add `methods/<name>/adapter.py` and `methods/<name>/method.yaml` (track, version, inputs,
  cost model, who maintains it), run it on every record of the dataset, and commit `runs/<run>/` with
  `manifest.json`, `results.csv` and the generated `report.md`.
- **Dataset:** add `datasets/<slug>/source.yaml` (upstream repo, pinned commit SHA, licenses, citation),
  `adapter.py` and `published.yaml`. Do not commit upstream data.

Details and the CI checklist: [CONTRIBUTING.md](CONTRIBUTING.md). Authors of other mitigation tools are
welcome to submit or review the adapter for their own method.

## Maintainer disclosure

`open-qem-bench` is maintained by **ZNEPro**, the developer of the ZNEPro mitigation API, which is one of the
methods under test. Datasets are independent third-party publications pinned by commit; metrics and reporting
rules are fixed for all methods; losses are reported for every method, including ZNEPro.

## License and attribution

- Code in this repository: Apache-2.0.
- Data is not redistributed here. `qbench` data is © its authors and licensed CC BY 4.0 (code MIT);
  please cite qbench as described in its `CITATION.cff` when using results derived from it.
