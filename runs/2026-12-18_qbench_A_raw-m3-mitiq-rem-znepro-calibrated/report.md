# 2026-12-18_qbench_A_raw-m3-mitiq-rem-znepro-calibrated

> open-qem-bench is maintained by ZNEPro, the developer of the ZNEPro mitigation API, which is one of the methods under test. Datasets are independent third-party publications pinned by commit; metrics and reporting rules are fixed for all methods; losses are reported for every method, including ZNEPro.

Dataset `qbench` from https://github.com/asif-saad/qbench at pinned commit `8654de15316ad6dd59b11e60fc855f664ec60880`. Confidence: executed circuits replayed as archived. Track A (offline replay, 0 extra shots).

Raw-match gate: 441/441 published raw numbers recomputed within 1e-09; excluded records: 0.
Failed method results: 0.

Score: mean absolute error (MAE) to the ideal; lower is better. Intervals are 95% percentile bootstrap CIs (B = 10000, seed 20261217). W/L/T = wins / **losses** / ties on absolute error per circuit (tie tolerance 1e-9). Paired differences: negative means the first method has lower error.

## Headline metric

| QPU | n | Raw MAE [95% CI] | M3 MAE [95% CI] | Mitiq REM MAE [95% CI] | ZNEPro (cal) MAE [95% CI] | M3 − Raw [95% CI] | M3 vs Raw (W/**L**/T) | Mitiq REM − Raw [95% CI] | Mitiq REM vs Raw (W/**L**/T) | Mitiq REM − M3 [95% CI] | Mitiq REM vs M3 (W/**L**/T) | ZNEPro (cal) − Raw [95% CI] | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) − M3 [95% CI] | ZNEPro (cal) vs M3 (W/**L**/T) | ZNEPro (cal) − Mitiq REM [95% CI] | ZNEPro (cal) vs Mitiq REM (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ibm_kingston` | 84 | 0.2238 [0.1692, 0.2839] | 0.2064 [0.1499, 0.2680] | 0.2061 [0.1496, 0.2679] | 0.1646 [0.1123, 0.2230] | -0.0175 [-0.0205, -0.0146] | 79 / **5** / 0 | -0.0177 [-0.0208, -0.0148] | 79 / **5** / 0 | -0.0002 [-0.0003, -0.0001] | 52 / **23** / 9 | -0.0592 [-0.0697, -0.0491] | 82 / **2** / 0 | -0.0418 [-0.0529, -0.0308] | 68 / **16** / 0 | -0.0416 [-0.0527, -0.0306] | 66 / **18** / 0 |
| `ibm_marrakesh` | 84 | 0.2747 [0.2163, 0.3366] | 0.2537 [0.1938, 0.3167] | 0.2538 [0.1940, 0.3168] | 0.2058 [0.1494, 0.2661] | -0.0211 [-0.0248, -0.0175] | 81 / **3** / 0 | -0.0210 [-0.0248, -0.0174] | 81 / **3** / 0 | +0.0001 [-0.0002, +0.0004] | 66 / **16** / 2 | -0.0689 [-0.0809, -0.0576] | 83 / **1** / 0 | -0.0478 [-0.0605, -0.0360] | 71 / **13** / 0 | -0.0479 [-0.0605, -0.0361] | 71 / **13** / 0 |
| `iqm_garnet` | 84 | 0.3900 [0.3133, 0.4684] | 0.3533 [0.2729, 0.4354] | 0.3521 [0.2712, 0.4345] | 0.3120 [0.2332, 0.3951] | -0.0367 [-0.0425, -0.0310] | 79 / **5** / 0 | -0.0379 [-0.0443, -0.0317] | 79 / **5** / 0 | -0.0012 [-0.0021, -0.0004] | 64 / **19** / 1 | -0.0780 [-0.0915, -0.0649] | 78 / **6** / 0 | -0.0413 [-0.0554, -0.0280] | 66 / **18** / 0 | -0.0401 [-0.0542, -0.0267] | 66 / **18** / 0 |
| **all (3 QPUs)** | 252 | 0.2962 [0.2590, 0.3356] | 0.2711 [0.2327, 0.3117] | 0.2707 [0.2323, 0.3114] | 0.2275 [0.1900, 0.2670] | -0.0251 [-0.0277, -0.0224] | 239 / **13** / 0 | -0.0255 [-0.0283, -0.0227] | 239 / **13** / 0 | -0.0004 [-0.0008, -0.0001] | 182 / **58** / 12 | -0.0687 [-0.0758, -0.0618] | 243 / **9** / 0 | -0.0436 [-0.0510, -0.0366] | 205 / **47** / 0 | -0.0432 [-0.0506, -0.0361] | 203 / **49** / 0 |

### Headline: by QPU and family

| QPU | family | n | Raw MAE | M3 MAE | Mitiq REM MAE | ZNEPro (cal) MAE | M3 vs Raw (W/**L**/T) | Mitiq REM vs Raw (W/**L**/T) | Mitiq REM vs M3 (W/**L**/T) | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) vs M3 (W/**L**/T) | ZNEPro (cal) vs Mitiq REM (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ibm_kingston` | bv | 21 | 0.0443 | 0.0324 | 0.0323 | 0.0305 | 21 / **0** / 0 | 21 / **0** / 0 | 20 / **0** / 1 | 21 / **0** / 0 | 10 / **11** / 0 | 9 / **12** / 0 |
| `ibm_kingston` | ghz | 21 | 0.0541 | 0.0149 | 0.0141 | 0.0132 | 21 / **0** / 0 | 21 / **0** / 0 | 13 / **4** / 4 | 21 / **0** / 0 | 18 / **3** / 0 | 17 / **4** / 0 |
| `ibm_kingston` | grover | 21 | 0.5021 | 0.4949 | 0.4949 | 0.4191 | 17 / **4** / 0 | 17 / **4** / 0 | 7 / **12** / 2 | 20 / **1** / 0 | 20 / **1** / 0 | 20 / **1** / 0 |
| `ibm_kingston` | qft_roundtrip | 21 | 0.2947 | 0.2831 | 0.2831 | 0.1954 | 20 / **1** / 0 | 20 / **1** / 0 | 12 / **7** / 2 | 20 / **1** / 0 | 20 / **1** / 0 | 20 / **1** / 0 |
| `ibm_marrakesh` | bv | 21 | 0.0665 | 0.0492 | 0.0490 | 0.0443 | 21 / **0** / 0 | 21 / **0** / 0 | 21 / **0** / 0 | 21 / **0** / 0 | 14 / **7** / 0 | 14 / **7** / 0 |
| `ibm_marrakesh` | ghz | 21 | 0.0807 | 0.0412 | 0.0417 | 0.0243 | 19 / **2** / 0 | 19 / **2** / 0 | 12 / **9** / 0 | 21 / **0** / 0 | 16 / **5** / 0 | 16 / **5** / 0 |
| `ibm_marrakesh` | grover | 21 | 0.5956 | 0.5849 | 0.5849 | 0.5153 | 20 / **1** / 0 | 20 / **1** / 0 | 16 / **5** / 0 | 20 / **1** / 0 | 20 / **1** / 0 | 20 / **1** / 0 |
| `ibm_marrakesh` | qft_roundtrip | 21 | 0.3561 | 0.3395 | 0.3395 | 0.2395 | 21 / **0** / 0 | 21 / **0** / 0 | 17 / **2** / 2 | 21 / **0** / 0 | 21 / **0** / 0 | 21 / **0** / 0 |
| `iqm_garnet` | bv | 21 | 0.1063 | 0.0592 | 0.0583 | 0.0482 | 21 / **0** / 0 | 21 / **0** / 0 | 17 / **4** / 0 | 21 / **0** / 0 | 16 / **5** / 0 | 16 / **5** / 0 |
| `iqm_garnet` | ghz | 21 | 0.0883 | 0.0281 | 0.0241 | 0.0079 | 20 / **1** / 0 | 20 / **1** / 0 | 17 / **3** / 1 | 21 / **0** / 0 | 18 / **3** / 0 | 18 / **3** / 0 |
| `iqm_garnet` | grover | 21 | 0.8157 | 0.7982 | 0.7982 | 0.7913 | 18 / **3** / 0 | 18 / **3** / 0 | 14 / **7** / 0 | 15 / **6** / 0 | 11 / **10** / 0 | 11 / **10** / 0 |
| `iqm_garnet` | qft_roundtrip | 21 | 0.5495 | 0.5278 | 0.5278 | 0.4006 | 20 / **1** / 0 | 20 / **1** / 0 | 16 / **5** / 0 | 21 / **0** / 0 | 21 / **0** / 0 | 21 / **0** / 0 |

## Parity metric

| QPU | n | Raw MAE [95% CI] | M3 MAE [95% CI] | Mitiq REM MAE [95% CI] | ZNEPro (cal) MAE [95% CI] | M3 − Raw [95% CI] | M3 vs Raw (W/**L**/T) | Mitiq REM − Raw [95% CI] | Mitiq REM vs Raw (W/**L**/T) | Mitiq REM − M3 [95% CI] | Mitiq REM vs M3 (W/**L**/T) | ZNEPro (cal) − Raw [95% CI] | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) − M3 [95% CI] | ZNEPro (cal) vs M3 (W/**L**/T) | ZNEPro (cal) − Mitiq REM [95% CI] | ZNEPro (cal) vs Mitiq REM (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ibm_kingston` | 84 | 0.3296 [0.2692, 0.3925] | 0.2875 [0.2257, 0.3528] | 0.2875 [0.2257, 0.3528] | 0.2586 [0.2015, 0.3204] | -0.0421 [-0.0507, -0.0342] | 82 / **2** / 0 | -0.0421 [-0.0507, -0.0342] | 82 / **2** / 0 | +0.0000 [-0.0001, +0.0001] | 28 / **54** / 2 | -0.0710 [-0.0823, -0.0596] | 69 / **15** / 0 | -0.0289 [-0.0376, -0.0202] | 61 / **23** / 0 | -0.0289 [-0.0376, -0.0202] | 61 / **23** / 0 |
| `ibm_marrakesh` | 84 | 0.4173 [0.3452, 0.4893] | 0.3705 [0.2955, 0.4461] | 0.3708 [0.2955, 0.4464] | 0.3351 [0.2619, 0.4107] | -0.0468 [-0.0588, -0.0357] | 80 / **4** / 0 | -0.0465 [-0.0585, -0.0353] | 80 / **4** / 0 | +0.0003 [-0.0001, +0.0009] | 40 / **43** / 1 | -0.0822 [-0.0976, -0.0670] | 72 / **12** / 0 | -0.0354 [-0.0477, -0.0246] | 67 / **17** / 0 | -0.0357 [-0.0484, -0.0247] | 67 / **17** / 0 |
| `iqm_garnet` | 84 | 0.5086 [0.4328, 0.5827] | 0.4220 [0.3391, 0.5067] | 0.4211 [0.3378, 0.5064] | 0.3923 [0.3076, 0.4796] | -0.0865 [-0.1092, -0.0650] | 73 / **11** / 0 | -0.0875 [-0.1107, -0.0655] | 73 / **11** / 0 | -0.0010 [-0.0021, +0.0001] | 38 / **46** / 0 | -0.1163 [-0.1420, -0.0908] | 73 / **11** / 0 | -0.0298 [-0.0403, -0.0200] | 59 / **25** / 0 | -0.0288 [-0.0394, -0.0191] | 59 / **24** / 1 |
| **all (3 QPUs)** | 252 | 0.4185 [0.3785, 0.4596] | 0.3600 [0.3178, 0.4041] | 0.3598 [0.3177, 0.4038] | 0.3287 [0.2871, 0.3722] | -0.0585 [-0.0677, -0.0496] | 235 / **17** / 0 | -0.0587 [-0.0681, -0.0497] | 235 / **17** / 0 | -0.0002 [-0.0006, +0.0002] | 106 / **143** / 3 | -0.0898 [-0.1008, -0.0793] | 214 / **38** / 0 | -0.0313 [-0.0375, -0.0256] | 187 / **65** / 0 | -0.0311 [-0.0374, -0.0254] | 187 / **64** / 1 |

### Parity: by QPU and family

| QPU | family | n | Raw MAE | M3 MAE | Mitiq REM MAE | ZNEPro (cal) MAE | M3 vs Raw (W/**L**/T) | Mitiq REM vs Raw (W/**L**/T) | Mitiq REM vs M3 (W/**L**/T) | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) vs M3 (W/**L**/T) | ZNEPro (cal) vs Mitiq REM (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `ibm_kingston` | bv | 21 | 0.1555 | 0.1008 | 0.1008 | 0.0984 | 21 / **0** / 0 | 21 / **0** / 0 | 4 / **16** / 1 | 21 / **0** / 0 | 12 / **9** / 0 | 12 / **9** / 0 |
| `ibm_kingston` | ghz | 21 | 0.1059 | 0.0483 | 0.0483 | 0.0544 | 19 / **2** / 0 | 19 / **2** / 0 | 10 / **11** / 0 | 7 / **14** / 0 | 8 / **13** / 0 | 8 / **13** / 0 |
| `ibm_kingston` | grover | 21 | 0.5463 | 0.5253 | 0.5253 | 0.4550 | 21 / **0** / 0 | 21 / **0** / 0 | 6 / **15** / 0 | 20 / **1** / 0 | 20 / **1** / 0 | 20 / **1** / 0 |
| `ibm_kingston` | qft_roundtrip | 21 | 0.5110 | 0.4758 | 0.4758 | 0.4267 | 21 / **0** / 0 | 21 / **0** / 0 | 8 / **12** / 1 | 21 / **0** / 0 | 21 / **0** / 0 | 21 / **0** / 0 |
| `ibm_marrakesh` | bv | 21 | 0.2239 | 0.1457 | 0.1458 | 0.1218 | 21 / **0** / 0 | 21 / **0** / 0 | 7 / **14** / 0 | 21 / **0** / 0 | 17 / **4** / 0 | 17 / **4** / 0 |
| `ibm_marrakesh` | ghz | 21 | 0.1311 | 0.0799 | 0.0811 | 0.0613 | 18 / **3** / 0 | 18 / **3** / 0 | 14 / **7** / 0 | 10 / **11** / 0 | 10 / **11** / 0 | 10 / **11** / 0 |
| `ibm_marrakesh` | grover | 21 | 0.6436 | 0.6167 | 0.6167 | 0.5500 | 21 / **0** / 0 | 21 / **0** / 0 | 13 / **8** / 0 | 21 / **0** / 0 | 20 / **1** / 0 | 20 / **1** / 0 |
| `ibm_marrakesh` | qft_roundtrip | 21 | 0.6704 | 0.6396 | 0.6396 | 0.6070 | 20 / **1** / 0 | 20 / **1** / 0 | 6 / **14** / 1 | 20 / **1** / 0 | 20 / **1** / 0 | 20 / **1** / 0 |
| `iqm_garnet` | bv | 21 | 0.3163 | 0.1400 | 0.1406 | 0.1096 | 20 / **1** / 0 | 20 / **1** / 0 | 9 / **12** / 0 | 21 / **0** / 0 | 18 / **3** / 0 | 18 / **2** / 1 |
| `iqm_garnet` | ghz | 21 | 0.1683 | 0.0670 | 0.0625 | 0.0499 | 17 / **4** / 0 | 17 / **4** / 0 | 15 / **6** / 0 | 17 / **4** / 0 | 13 / **8** / 0 | 12 / **9** / 0 |
| `iqm_garnet` | grover | 21 | 0.8089 | 0.7831 | 0.7831 | 0.7574 | 18 / **3** / 0 | 18 / **3** / 0 | 8 / **13** / 0 | 17 / **4** / 0 | 12 / **9** / 0 | 12 / **9** / 0 |
| `iqm_garnet` | qft_roundtrip | 21 | 0.7408 | 0.6980 | 0.6981 | 0.6522 | 18 / **3** / 0 | 18 / **3** / 0 | 6 / **15** / 0 | 18 / **3** / 0 | 16 / **5** / 0 | 17 / **4** / 0 |

## Where each method loses

### M3 loses to Raw: 13 of 252 headline values

By QPU/family: `ibm_kingston`/grover 4, `ibm_kingston`/qft_roundtrip 1, `ibm_marrakesh`/ghz 2, `ibm_marrakesh`/grover 1, `iqm_garnet`/ghz 1, `iqm_garnet`/grover 3, `iqm_garnet`/qft_roundtrip 1.
By circuit: `ghz_3` 1, `ghz_5` 1, `ghz_8` 1, `grover_5` 8, `qft_7` 2.

| Record | Metric | Ideal | Raw | M3 | \|err\| Raw | \|err\| M3 |
|---|---|---|---|---|---|---|
| S07/iqm_garnet/ghz_3 | zz_mean | 1.0000 | 0.9531 | 1.0857 | 0.0469 | 0.0857 |
| S03/ibm_marrakesh/ghz_8 | zz_mean | 1.0000 | 0.9276 | 1.0973 | 0.0724 | 0.0973 |
| S07/iqm_garnet/qft_7 | signed_z_mean | 1.0000 | 0.1546 | 0.1468 | 0.8454 | 0.8532 |
| S02/ibm_kingston/qft_7 | signed_z_mean | 1.0000 | -0.0888 | -0.0963 | 1.0888 | 1.0963 |
| S01/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0574 | -0.0630 | 1.0566 | 1.0622 |
| S06/ibm_marrakesh/ghz_5 | zz_mean | 1.0000 | 0.9424 | 1.0620 | 0.0576 | 0.0620 |
| S03/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | -0.0555 | -0.0580 | 1.0547 | 1.0571 |
| S07/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | 0.0407 | 0.0394 | 0.9584 | 0.9598 |
| S07/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0430 | -0.0439 | 1.0421 | 1.0431 |
| S01/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | 0.0695 | 0.0688 | 0.9297 | 0.9303 |
| S04/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | 0.0273 | 0.0268 | 0.9719 | 0.9724 |
| S04/ibm_marrakesh/grover_5 | signed_z_mean | 0.9992 | 0.0261 | 0.0256 | 0.9731 | 0.9736 |
| S04/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0984 | -0.0989 | 1.0976 | 1.0980 |

### Mitiq REM loses to Raw: 13 of 252 headline values

By QPU/family: `ibm_kingston`/grover 4, `ibm_kingston`/qft_roundtrip 1, `ibm_marrakesh`/ghz 2, `ibm_marrakesh`/grover 1, `iqm_garnet`/ghz 1, `iqm_garnet`/grover 3, `iqm_garnet`/qft_roundtrip 1.
By circuit: `ghz_3` 1, `ghz_5` 1, `ghz_8` 1, `grover_5` 8, `qft_7` 2.

| Record | Metric | Ideal | Raw | Mitiq REM | \|err\| Raw | \|err\| Mitiq REM |
|---|---|---|---|---|---|---|
| S07/iqm_garnet/ghz_3 | zz_mean | 1.0000 | 0.9531 | 1.0857 | 0.0469 | 0.0857 |
| S03/ibm_marrakesh/ghz_8 | zz_mean | 1.0000 | 0.9276 | 1.1070 | 0.0724 | 0.1070 |
| S07/iqm_garnet/qft_7 | signed_z_mean | 1.0000 | 0.1546 | 0.1468 | 0.8454 | 0.8532 |
| S02/ibm_kingston/qft_7 | signed_z_mean | 1.0000 | -0.0888 | -0.0964 | 1.0888 | 1.0964 |
| S01/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0574 | -0.0630 | 1.0566 | 1.0622 |
| S06/ibm_marrakesh/ghz_5 | zz_mean | 1.0000 | 0.9424 | 1.0628 | 0.0576 | 0.0628 |
| S03/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | -0.0555 | -0.0580 | 1.0547 | 1.0571 |
| S07/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | 0.0407 | 0.0394 | 0.9584 | 0.9598 |
| S07/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0430 | -0.0439 | 1.0421 | 1.0431 |
| S01/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | 0.0695 | 0.0688 | 0.9297 | 0.9303 |
| S04/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | 0.0273 | 0.0268 | 0.9719 | 0.9724 |
| S04/ibm_marrakesh/grover_5 | signed_z_mean | 0.9992 | 0.0261 | 0.0256 | 0.9731 | 0.9736 |
| S04/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0984 | -0.0989 | 1.0976 | 1.0980 |

### Mitiq REM loses to M3: 58 of 252 headline values

By QPU/family: `ibm_kingston`/ghz 4, `ibm_kingston`/grover 12, `ibm_kingston`/qft_roundtrip 7, `ibm_marrakesh`/ghz 9, `ibm_marrakesh`/grover 5, `ibm_marrakesh`/qft_roundtrip 2, `iqm_garnet`/bv 4, `iqm_garnet`/ghz 3, `iqm_garnet`/grover 7, `iqm_garnet`/qft_roundtrip 5.
By circuit: `bv_4` 2, `bv_6` 2, `ghz_3` 6, `ghz_5` 7, `ghz_8` 3, `grover_3` 10, `grover_4` 8, `grover_5` 6, `qft_3` 11, `qft_5` 2, `qft_7` 1.

| Record | Metric | Ideal | M3 | Mitiq REM | \|err\| M3 | \|err\| Mitiq REM |
|---|---|---|---|---|---|---|
| S07/iqm_garnet/ghz_5 | zz_mean | 1.0000 | 1.0472 | 1.0642 | 0.0472 | 0.0642 |
| S03/ibm_marrakesh/ghz_8 | zz_mean | 1.0000 | 1.0973 | 1.1070 | 0.0973 | 0.1070 |
| S06/ibm_marrakesh/ghz_8 | zz_mean | 1.0000 | 1.0306 | 1.0347 | 0.0306 | 0.0347 |
| S01/ibm_marrakesh/ghz_8 | zz_mean | 1.0000 | 1.0136 | 1.0171 | 0.0136 | 0.0171 |
| S07/iqm_garnet/bv_6 | signed_z_mean | 1.0000 | 1.0380 | 1.0398 | 0.0380 | 0.0398 |
| S03/ibm_marrakesh/ghz_5 | zz_mean | 1.0000 | 1.0317 | 1.0332 | 0.0317 | 0.0332 |
| S03/iqm_garnet/ghz_5 | zz_mean | 1.0000 | 1.0063 | 1.0075 | 0.0063 | 0.0075 |
| S01/ibm_marrakesh/ghz_5 | zz_mean | 1.0000 | 1.0061 | 1.0073 | 0.0061 | 0.0073 |
| S06/ibm_marrakesh/ghz_5 | zz_mean | 1.0000 | 1.0620 | 1.0628 | 0.0620 | 0.0628 |
| S04/ibm_kingston/ghz_5 | zz_mean | 1.0000 | 1.0053 | 1.0061 | 0.0053 | 0.0061 |
| S04/ibm_marrakesh/ghz_5 | zz_mean | 1.0000 | 1.0070 | 1.0077 | 0.0070 | 0.0077 |
| S06/iqm_garnet/bv_6 | signed_z_mean | 1.0000 | 1.0053 | 1.0058 | 0.0053 | 0.0058 |
| S02/ibm_kingston/qft_7 | signed_z_mean | 1.0000 | -0.0963 | -0.0964 | 1.0963 | 1.0964 |
| S01/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0630 | -0.0630 | 1.0622 | 1.0622 |
| S07/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0439 | -0.0439 | 1.0431 | 1.0431 |
| S04/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0989 | -0.0989 | 1.0980 | 1.0980 |
| S06/ibm_marrakesh/grover_4 | signed_z_mean | 0.9587 | 0.3405 | 0.3405 | 0.6182 | 0.6182 |
| S01/ibm_kingston/grover_4 | signed_z_mean | 0.9587 | 0.6093 | 0.6093 | 0.3494 | 0.3494 |
| S06/ibm_kingston/grover_4 | signed_z_mean | 0.9587 | 0.6281 | 0.6281 | 0.3306 | 0.3306 |
| S01/iqm_garnet/grover_3 | signed_z_mean | 0.9375 | 0.5438 | 0.5438 | 0.3937 | 0.3937 |
| S07/ibm_kingston/grover_4 | signed_z_mean | 0.9587 | 0.4648 | 0.4648 | 0.4940 | 0.4940 |
| S05/ibm_kingston/qft_5 | signed_z_mean | 1.0000 | 0.7860 | 0.7860 | 0.2140 | 0.2140 |
| S02/iqm_garnet/grover_3 | signed_z_mean | 0.9375 | 0.5428 | 0.5428 | 0.3947 | 0.3947 |
| S05/iqm_garnet/grover_3 | signed_z_mean | 0.9375 | 0.0572 | 0.0572 | 0.8803 | 0.8803 |
| S02/iqm_garnet/qft_3 | signed_z_mean | 1.0000 | 0.7548 | 0.7548 | 0.2452 | 0.2452 |
| S05/ibm_kingston/grover_4 | signed_z_mean | 0.9587 | 0.5493 | 0.5493 | 0.4095 | 0.4095 |
| S03/ibm_kingston/grover_4 | signed_z_mean | 0.9587 | 0.6192 | 0.6192 | 0.3396 | 0.3396 |
| S01/ibm_kingston/qft_3 | signed_z_mean | 1.0000 | 0.9156 | 0.9156 | 0.0844 | 0.0844 |
| S02/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | 0.1319 | 0.1319 | 0.8672 | 0.8672 |
| S03/ibm_kingston/grover_3 | signed_z_mean | 0.9375 | 0.7768 | 0.7768 | 0.1607 | 0.1607 |
| S05/ibm_marrakesh/qft_3 | signed_z_mean | 1.0000 | 0.8750 | 0.8750 | 0.1250 | 0.1250 |
| S04/iqm_garnet/qft_3 | signed_z_mean | 1.0000 | 0.6831 | 0.6831 | 0.3169 | 0.3169 |
| S07/ibm_marrakesh/grover_5 | signed_z_mean | 0.9992 | 0.0057 | 0.0057 | 0.9934 | 0.9934 |
| S07/ibm_kingston/qft_5 | signed_z_mean | 1.0000 | 0.7094 | 0.7094 | 0.2906 | 0.2906 |
| S04/ibm_kingston/grover_4 | signed_z_mean | 0.9587 | 0.4014 | 0.4014 | 0.5573 | 0.5573 |
| S05/iqm_garnet/bv_4 | signed_z_mean | 1.0000 | 0.7365 | 0.7365 | 0.2635 | 0.2635 |
| S06/ibm_marrakesh/grover_3 | signed_z_mean | 0.9375 | 0.7647 | 0.7647 | 0.1728 | 0.1728 |
| S04/iqm_garnet/grover_3 | signed_z_mean | 0.9375 | 0.5021 | 0.5021 | 0.4354 | 0.4354 |
| S01/ibm_marrakesh/qft_3 | signed_z_mean | 1.0000 | 0.8895 | 0.8895 | 0.1105 | 0.1105 |
| S03/ibm_kingston/qft_3 | signed_z_mean | 1.0000 | 0.6370 | 0.6370 | 0.3630 | 0.3630 |
| S01/iqm_garnet/ghz_3 | zz_mean | 1.0000 | 0.9959 | 0.9959 | 0.0041 | 0.0041 |
| S05/ibm_kingston/qft_3 | signed_z_mean | 1.0000 | 0.9106 | 0.9106 | 0.0894 | 0.0894 |
| S04/ibm_marrakesh/grover_3 | signed_z_mean | 0.9375 | 0.8419 | 0.8419 | 0.0956 | 0.0956 |
| S05/ibm_kingston/grover_3 | signed_z_mean | 0.9375 | 0.8231 | 0.8231 | 0.1144 | 0.1144 |
| S03/ibm_marrakesh/grover_4 | signed_z_mean | 0.9587 | 0.3222 | 0.3222 | 0.6366 | 0.6366 |
| S07/iqm_garnet/qft_3 | signed_z_mean | 1.0000 | 0.8420 | 0.8420 | 0.1580 | 0.1580 |
| S02/iqm_garnet/bv_4 | signed_z_mean | 1.0000 | 0.9751 | 0.9751 | 0.0249 | 0.0249 |
| S03/ibm_kingston/ghz_3 | zz_mean | 1.0000 | 0.9838 | 0.9838 | 0.0162 | 0.0162 |
| S07/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | 0.0394 | 0.0394 | 0.9598 | 0.9598 |
| S04/ibm_kingston/ghz_3 | zz_mean | 1.0000 | 1.0070 | 1.0070 | 0.0070 | 0.0070 |
| S06/ibm_marrakesh/ghz_3 | zz_mean | 1.0000 | 1.0100 | 1.0100 | 0.0100 | 0.0100 |
| S07/ibm_kingston/qft_3 | signed_z_mean | 1.0000 | 0.8902 | 0.8902 | 0.1098 | 0.1098 |
| S06/iqm_garnet/qft_3 | signed_z_mean | 1.0000 | 0.8009 | 0.8009 | 0.1991 | 0.1991 |
| S06/ibm_kingston/ghz_3 | zz_mean | 1.0000 | 0.9745 | 0.9745 | 0.0255 | 0.0255 |
| S04/ibm_kingston/grover_3 | signed_z_mean | 0.9375 | 0.7678 | 0.7678 | 0.1697 | 0.1697 |
| S02/ibm_marrakesh/ghz_3 | zz_mean | 1.0000 | 0.9058 | 0.9058 | 0.0942 | 0.0942 |
| S01/ibm_kingston/grover_3 | signed_z_mean | 0.9375 | 0.7920 | 0.7920 | 0.1455 | 0.1455 |
| S03/iqm_garnet/qft_3 | signed_z_mean | 1.0000 | 0.8020 | 0.8020 | 0.1980 | 0.1980 |

### ZNEPro (cal) loses to Raw: 9 of 252 headline values

By QPU/family: `ibm_kingston`/grover 1, `ibm_kingston`/qft_roundtrip 1, `ibm_marrakesh`/grover 1, `iqm_garnet`/grover 6.
By circuit: `grover_5` 8, `qft_7` 1.

| Record | Metric | Ideal | Raw | ZNEPro (cal) | \|err\| Raw | \|err\| ZNEPro (cal) |
|---|---|---|---|---|---|---|
| S04/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0984 | -0.1845 | 1.0976 | 1.1837 |
| S03/ibm_marrakesh/grover_5 | signed_z_mean | 0.9992 | -0.0492 | -0.1294 | 1.0484 | 1.1285 |
| S03/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0369 | -0.1149 | 1.0361 | 1.1141 |
| S03/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | -0.0555 | -0.1188 | 1.0547 | 1.1180 |
| S02/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0428 | -0.0918 | 1.0419 | 1.0910 |
| S05/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0783 | -0.1214 | 1.0775 | 1.1205 |
| S07/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0430 | -0.0780 | 1.0421 | 1.0772 |
| S01/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0574 | -0.0897 | 1.0566 | 1.0889 |
| S02/ibm_kingston/qft_7 | signed_z_mean | 1.0000 | -0.0888 | -0.1077 | 1.0888 | 1.1077 |

### ZNEPro (cal) loses to M3: 47 of 252 headline values

By QPU/family: `ibm_kingston`/bv 11, `ibm_kingston`/ghz 3, `ibm_kingston`/grover 1, `ibm_kingston`/qft_roundtrip 1, `ibm_marrakesh`/bv 7, `ibm_marrakesh`/ghz 5, `ibm_marrakesh`/grover 1, `iqm_garnet`/bv 5, `iqm_garnet`/ghz 3, `iqm_garnet`/grover 10.
By circuit: `bv_4` 13, `bv_6` 10, `ghz_3` 3, `ghz_5` 6, `ghz_8` 2, `grover_3` 1, `grover_4` 3, `grover_5` 8, `qft_7` 1.

| Record | Metric | Ideal | M3 | ZNEPro (cal) | \|err\| M3 | \|err\| ZNEPro (cal) |
|---|---|---|---|---|---|---|
| S03/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0058 | -0.1149 | 1.0050 | 1.1141 |
| S04/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0989 | -0.1845 | 1.0980 | 1.1837 |
| S03/ibm_marrakesh/grover_5 | signed_z_mean | 0.9992 | -0.0467 | -0.1294 | 1.0459 | 1.1285 |
| S02/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0273 | -0.0918 | 1.0265 | 1.0910 |
| S03/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | -0.0580 | -0.1188 | 1.0571 | 1.1180 |
| S05/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0666 | -0.1214 | 1.0658 | 1.1205 |
| S05/iqm_garnet/grover_3 | signed_z_mean | 0.9375 | 0.0572 | 0.0087 | 0.8803 | 0.9288 |
| S07/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0439 | -0.0780 | 1.0431 | 1.0772 |
| S01/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0630 | -0.0897 | 1.0622 | 1.0889 |
| S02/ibm_kingston/qft_7 | signed_z_mean | 1.0000 | -0.0963 | -0.1077 | 1.0963 | 1.1077 |
| S05/iqm_garnet/bv_6 | signed_z_mean | 1.0000 | 0.9598 | 0.9489 | 0.0402 | 0.0511 |
| S01/ibm_marrakesh/ghz_5 | zz_mean | 1.0000 | 1.0061 | 0.9831 | 0.0061 | 0.0169 |
| S01/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9805 | 0.9703 | 0.0195 | 0.0297 |
| S03/iqm_garnet/bv_6 | signed_z_mean | 1.0000 | 0.9859 | 0.9781 | 0.0141 | 0.0219 |
| S06/iqm_garnet/bv_6 | signed_z_mean | 1.0000 | 1.0053 | 0.9874 | 0.0053 | 0.0126 |
| S04/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9807 | 0.9746 | 0.0193 | 0.0254 |
| S07/ibm_marrakesh/ghz_3 | zz_mean | 1.0000 | 0.9844 | 0.9784 | 0.0156 | 0.0216 |
| S02/ibm_kingston/ghz_5 | zz_mean | 1.0000 | 0.9975 | 0.9916 | 0.0025 | 0.0084 |
| S02/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9757 | 0.9706 | 0.0243 | 0.0294 |
| S01/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9848 | 0.9801 | 0.0152 | 0.0199 |
| S07/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9586 | 0.9553 | 0.0414 | 0.0447 |
| S06/iqm_garnet/bv_4 | signed_z_mean | 1.0000 | 0.9954 | 0.9922 | 0.0046 | 0.0078 |
| S05/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9739 | 0.9707 | 0.0261 | 0.0293 |
| S02/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9153 | 0.9122 | 0.0847 | 0.0878 |
| S05/ibm_kingston/ghz_5 | zz_mean | 1.0000 | 0.9925 | 0.9898 | 0.0075 | 0.0102 |
| S06/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9816 | 0.9788 | 0.0184 | 0.0212 |
| S05/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9767 | 0.9744 | 0.0233 | 0.0256 |
| S02/ibm_kingston/ghz_8 | zz_mean | 1.0000 | 0.9948 | 0.9925 | 0.0052 | 0.0075 |
| S06/ibm_marrakesh/bv_6 | signed_z_mean | 1.0000 | 0.9731 | 0.9708 | 0.0269 | 0.0292 |
| S05/iqm_garnet/ghz_3 | zz_mean | 1.0000 | 0.9944 | 0.9924 | 0.0056 | 0.0076 |
| S04/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9799 | 0.9780 | 0.0201 | 0.0220 |
| S04/ibm_marrakesh/ghz_5 | zz_mean | 1.0000 | 1.0070 | 0.9913 | 0.0070 | 0.0087 |
| S02/ibm_kingston/bv_6 | signed_z_mean | 1.0000 | 0.9818 | 0.9803 | 0.0182 | 0.0197 |
| S01/ibm_kingston/bv_6 | signed_z_mean | 1.0000 | 0.9861 | 0.9847 | 0.0139 | 0.0153 |
| S06/iqm_garnet/ghz_5 | zz_mean | 1.0000 | 0.9924 | 0.9911 | 0.0076 | 0.0089 |
| S05/ibm_kingston/bv_6 | signed_z_mean | 1.0000 | 0.9743 | 0.9732 | 0.0257 | 0.0268 |
| S04/ibm_marrakesh/ghz_8 | zz_mean | 1.0000 | 0.9896 | 0.9885 | 0.0104 | 0.0115 |
| S01/ibm_marrakesh/ghz_3 | zz_mean | 1.0000 | 0.9809 | 0.9800 | 0.0191 | 0.0200 |
| S04/ibm_kingston/bv_6 | signed_z_mean | 1.0000 | 0.9771 | 0.9762 | 0.0229 | 0.0238 |
| S06/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9851 | 0.9845 | 0.0149 | 0.0155 |
| S03/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9711 | 0.9706 | 0.0289 | 0.0294 |
| S07/ibm_kingston/bv_6 | signed_z_mean | 1.0000 | 0.9642 | 0.9637 | 0.0358 | 0.0363 |
| S01/iqm_garnet/grover_4 | signed_z_mean | 0.9587 | 0.0114 | 0.0110 | 0.9473 | 0.9477 |
| S04/iqm_garnet/bv_6 | signed_z_mean | 1.0000 | 0.9476 | 0.9472 | 0.0524 | 0.0528 |
| S02/iqm_garnet/grover_4 | signed_z_mean | 0.9587 | 0.0144 | 0.0141 | 0.9444 | 0.9447 |
| S03/iqm_garnet/grover_4 | signed_z_mean | 0.9587 | -0.0038 | -0.0041 | 0.9626 | 0.9628 |
| S05/iqm_garnet/ghz_5 | zz_mean | 1.0000 | 0.9933 | 0.9930 | 0.0067 | 0.0070 |

### ZNEPro (cal) loses to Mitiq REM: 49 of 252 headline values

By QPU/family: `ibm_kingston`/bv 12, `ibm_kingston`/ghz 4, `ibm_kingston`/grover 1, `ibm_kingston`/qft_roundtrip 1, `ibm_marrakesh`/bv 7, `ibm_marrakesh`/ghz 5, `ibm_marrakesh`/grover 1, `iqm_garnet`/bv 5, `iqm_garnet`/ghz 3, `iqm_garnet`/grover 10.
By circuit: `bv_4` 13, `bv_6` 11, `ghz_3` 3, `ghz_5` 6, `ghz_8` 3, `grover_3` 1, `grover_4` 3, `grover_5` 8, `qft_7` 1.

| Record | Metric | Ideal | Mitiq REM | ZNEPro (cal) | \|err\| Mitiq REM | \|err\| ZNEPro (cal) |
|---|---|---|---|---|---|---|
| S03/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0058 | -0.1149 | 1.0050 | 1.1141 |
| S04/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0989 | -0.1845 | 1.0980 | 1.1837 |
| S03/ibm_marrakesh/grover_5 | signed_z_mean | 0.9992 | -0.0467 | -0.1294 | 1.0459 | 1.1285 |
| S02/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0273 | -0.0918 | 1.0265 | 1.0910 |
| S03/ibm_kingston/grover_5 | signed_z_mean | 0.9992 | -0.0580 | -0.1188 | 1.0571 | 1.1180 |
| S05/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0666 | -0.1214 | 1.0658 | 1.1205 |
| S05/iqm_garnet/grover_3 | signed_z_mean | 0.9375 | 0.0572 | 0.0087 | 0.8803 | 0.9288 |
| S07/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0439 | -0.0780 | 1.0431 | 1.0772 |
| S01/iqm_garnet/grover_5 | signed_z_mean | 0.9992 | -0.0630 | -0.0897 | 1.0622 | 1.0889 |
| S05/iqm_garnet/bv_6 | signed_z_mean | 1.0000 | 0.9605 | 0.9489 | 0.0395 | 0.0511 |
| S02/ibm_kingston/qft_7 | signed_z_mean | 1.0000 | -0.0964 | -0.1077 | 1.0964 | 1.1077 |
| S01/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9806 | 0.9703 | 0.0194 | 0.0297 |
| S01/ibm_marrakesh/ghz_5 | zz_mean | 1.0000 | 1.0073 | 0.9831 | 0.0073 | 0.0169 |
| S03/iqm_garnet/bv_6 | signed_z_mean | 1.0000 | 0.9866 | 0.9781 | 0.0134 | 0.0219 |
| S02/ibm_kingston/ghz_5 | zz_mean | 1.0000 | 0.9985 | 0.9916 | 0.0015 | 0.0084 |
| S06/iqm_garnet/bv_6 | signed_z_mean | 1.0000 | 1.0058 | 0.9874 | 0.0058 | 0.0126 |
| S04/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9807 | 0.9746 | 0.0193 | 0.0254 |
| S07/ibm_marrakesh/ghz_3 | zz_mean | 1.0000 | 0.9844 | 0.9784 | 0.0156 | 0.0216 |
| S02/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9757 | 0.9706 | 0.0243 | 0.0294 |
| S01/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9849 | 0.9801 | 0.0151 | 0.0199 |
| S02/ibm_kingston/ghz_8 | zz_mean | 1.0000 | 0.9970 | 0.9925 | 0.0030 | 0.0075 |
| S06/iqm_garnet/ghz_5 | zz_mean | 1.0000 | 0.9950 | 0.9911 | 0.0050 | 0.0089 |
| S05/ibm_kingston/ghz_5 | zz_mean | 1.0000 | 0.9937 | 0.9898 | 0.0063 | 0.0102 |
| S06/iqm_garnet/bv_4 | signed_z_mean | 1.0000 | 0.9958 | 0.9922 | 0.0042 | 0.0078 |
| S07/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9586 | 0.9553 | 0.0414 | 0.0447 |
| S05/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9739 | 0.9707 | 0.0261 | 0.0293 |
| S04/ibm_marrakesh/ghz_8 | zz_mean | 1.0000 | 0.9917 | 0.9885 | 0.0083 | 0.0115 |
| S02/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9153 | 0.9122 | 0.0847 | 0.0878 |
| S05/iqm_garnet/ghz_5 | zz_mean | 1.0000 | 0.9959 | 0.9930 | 0.0041 | 0.0070 |
| S06/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9816 | 0.9788 | 0.0184 | 0.0212 |
| S05/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9768 | 0.9744 | 0.0232 | 0.0256 |
| S06/ibm_marrakesh/bv_6 | signed_z_mean | 1.0000 | 0.9732 | 0.9708 | 0.0268 | 0.0292 |
| S05/iqm_garnet/ghz_3 | zz_mean | 1.0000 | 0.9944 | 0.9924 | 0.0056 | 0.0076 |
| S04/ibm_kingston/ghz_8 | zz_mean | 1.0000 | 0.9952 | 0.9932 | 0.0048 | 0.0068 |
| S04/ibm_kingston/bv_4 | signed_z_mean | 1.0000 | 0.9800 | 0.9780 | 0.0200 | 0.0220 |
| S02/ibm_kingston/bv_6 | signed_z_mean | 1.0000 | 0.9819 | 0.9803 | 0.0181 | 0.0197 |
| S01/ibm_kingston/bv_6 | signed_z_mean | 1.0000 | 0.9861 | 0.9847 | 0.0139 | 0.0153 |
| S05/ibm_kingston/bv_6 | signed_z_mean | 1.0000 | 0.9743 | 0.9732 | 0.0257 | 0.0268 |
| S04/ibm_marrakesh/ghz_5 | zz_mean | 1.0000 | 1.0077 | 0.9913 | 0.0077 | 0.0087 |
| S04/ibm_kingston/bv_6 | signed_z_mean | 1.0000 | 0.9772 | 0.9762 | 0.0228 | 0.0238 |
| S04/iqm_garnet/bv_6 | signed_z_mean | 1.0000 | 0.9482 | 0.9472 | 0.0518 | 0.0528 |
| S01/ibm_marrakesh/ghz_3 | zz_mean | 1.0000 | 0.9809 | 0.9800 | 0.0191 | 0.0200 |
| S07/ibm_kingston/bv_6 | signed_z_mean | 1.0000 | 0.9643 | 0.9637 | 0.0357 | 0.0363 |
| S06/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9851 | 0.9845 | 0.0149 | 0.0155 |
| S03/ibm_marrakesh/bv_4 | signed_z_mean | 1.0000 | 0.9711 | 0.9706 | 0.0289 | 0.0294 |
| S01/iqm_garnet/grover_4 | signed_z_mean | 0.9587 | 0.0114 | 0.0110 | 0.9473 | 0.9477 |
| S02/iqm_garnet/grover_4 | signed_z_mean | 0.9587 | 0.0144 | 0.0141 | 0.9444 | 0.9447 |
| S03/iqm_garnet/grover_4 | signed_z_mean | 0.9587 | -0.0038 | -0.0041 | 0.9626 | 0.9628 |
| S06/ibm_kingston/bv_6 | signed_z_mean | 1.0000 | 0.9860 | 0.9860 | 0.0140 | 0.0140 |

### M3 loses to Raw: 17 of 252 parity values

By QPU/family: `ibm_kingston`/ghz 2, `ibm_marrakesh`/ghz 3, `ibm_marrakesh`/qft_roundtrip 1, `iqm_garnet`/bv 1, `iqm_garnet`/ghz 4, `iqm_garnet`/grover 3, `iqm_garnet`/qft_roundtrip 3.
By circuit: `bv_6` 1, `ghz_3` 5, `ghz_5` 3, `ghz_8` 1, `grover_4` 1, `grover_5` 2, `qft_3` 1, `qft_5` 1, `qft_7` 2.

| Record | Metric | Ideal | Raw | M3 | \|err\| Raw | \|err\| M3 |
|---|---|---|---|---|---|---|
| S07/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0186 | -0.1420 | 0.0186 | 0.1420 |
| S03/ibm_marrakesh/ghz_8 | parity | 1.0000 | 0.7471 | 1.3559 | 0.2529 | 0.3559 |
| S07/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0674 | -0.1483 | 0.0674 | 0.1483 |
| S07/iqm_garnet/bv_6 | parity | -1.0000 | -0.8076 | -1.2370 | 0.1924 | 0.2370 |
| S02/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0117 | -0.0374 | 0.0117 | 0.0374 |
| S06/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0420 | 0.0631 | 0.0420 | 0.0631 |
| S04/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0686 | 0.0823 | 0.0686 | 0.0823 |
| S07/iqm_garnet/qft_7 | parity | 1.0000 | -0.0215 | -0.0336 | 1.0215 | 1.0336 |
| S05/iqm_garnet/grover_5 | parity | -0.9992 | 0.0322 | 0.0436 | 1.0314 | 1.0428 |
| S06/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0352 | -0.0442 | 0.0352 | 0.0442 |
| S04/ibm_marrakesh/ghz_5 | parity | 0.0000 | -0.0088 | -0.0166 | 0.0088 | 0.0166 |
| S04/iqm_garnet/grover_5 | parity | -0.9992 | 0.0176 | 0.0220 | 1.0167 | 1.0211 |
| S03/ibm_marrakesh/qft_3 | parity | 1.0000 | -0.1755 | -0.1799 | 1.1755 | 1.1799 |
| S03/iqm_garnet/qft_7 | parity | 1.0000 | -0.0117 | -0.0156 | 1.0117 | 1.0156 |
| S01/iqm_garnet/grover_4 | parity | -0.9587 | 0.0137 | 0.0169 | 0.9724 | 0.9756 |
| S06/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0803 | 0.0832 | 0.0803 | 0.0832 |
| S01/iqm_garnet/qft_5 | parity | -1.0000 | 0.0049 | 0.0073 | 1.0049 | 1.0073 |

### Mitiq REM loses to Raw: 17 of 252 parity values

By QPU/family: `ibm_kingston`/ghz 2, `ibm_marrakesh`/ghz 3, `ibm_marrakesh`/qft_roundtrip 1, `iqm_garnet`/bv 1, `iqm_garnet`/ghz 4, `iqm_garnet`/grover 3, `iqm_garnet`/qft_roundtrip 3.
By circuit: `bv_6` 1, `ghz_3` 5, `ghz_5` 3, `ghz_8` 1, `grover_4` 1, `grover_5` 2, `qft_3` 1, `qft_5` 1, `qft_7` 2.

| Record | Metric | Ideal | Raw | Mitiq REM | \|err\| Raw | \|err\| Mitiq REM |
|---|---|---|---|---|---|---|
| S07/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0186 | -0.1420 | 0.0186 | 0.1420 |
| S03/ibm_marrakesh/ghz_8 | parity | 1.0000 | 0.7471 | 1.3711 | 0.2529 | 0.3711 |
| S07/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0674 | -0.1356 | 0.0674 | 0.1356 |
| S07/iqm_garnet/bv_6 | parity | -1.0000 | -0.8076 | -1.2469 | 0.1924 | 0.2469 |
| S02/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0117 | -0.0374 | 0.0117 | 0.0374 |
| S06/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0420 | 0.0630 | 0.0420 | 0.0630 |
| S04/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0686 | 0.0823 | 0.0686 | 0.0823 |
| S07/iqm_garnet/qft_7 | parity | 1.0000 | -0.0215 | -0.0336 | 1.0215 | 1.0336 |
| S05/iqm_garnet/grover_5 | parity | -0.9992 | 0.0322 | 0.0436 | 1.0314 | 1.0428 |
| S06/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0352 | -0.0442 | 0.0352 | 0.0442 |
| S04/ibm_marrakesh/ghz_5 | parity | 0.0000 | -0.0088 | -0.0176 | 0.0088 | 0.0176 |
| S04/iqm_garnet/grover_5 | parity | -0.9992 | 0.0176 | 0.0220 | 1.0167 | 1.0211 |
| S03/ibm_marrakesh/qft_3 | parity | 1.0000 | -0.1755 | -0.1799 | 1.1755 | 1.1799 |
| S03/iqm_garnet/qft_7 | parity | 1.0000 | -0.0117 | -0.0156 | 1.0117 | 1.0156 |
| S01/iqm_garnet/grover_4 | parity | -0.9587 | 0.0137 | 0.0169 | 0.9724 | 0.9756 |
| S06/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0803 | 0.0832 | 0.0803 | 0.0832 |
| S01/iqm_garnet/qft_5 | parity | -1.0000 | 0.0049 | 0.0073 | 1.0049 | 1.0073 |

### Mitiq REM loses to M3: 143 of 252 parity values

By QPU/family: `ibm_kingston`/bv 16, `ibm_kingston`/ghz 11, `ibm_kingston`/grover 15, `ibm_kingston`/qft_roundtrip 12, `ibm_marrakesh`/bv 14, `ibm_marrakesh`/ghz 7, `ibm_marrakesh`/grover 8, `ibm_marrakesh`/qft_roundtrip 14, `iqm_garnet`/bv 12, `iqm_garnet`/ghz 6, `iqm_garnet`/grover 13, `iqm_garnet`/qft_roundtrip 15.
By circuit: `bv_4` 13, `bv_6` 18, `bv_8` 11, `ghz_3` 7, `ghz_5` 12, `ghz_8` 5, `grover_3` 11, `grover_4` 12, `grover_5` 13, `qft_3` 11, `qft_5` 14, `qft_7` 16.

| Record | Metric | Ideal | M3 | Mitiq REM | \|err\| M3 | \|err\| Mitiq REM |
|---|---|---|---|---|---|---|
| S04/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0653 | 0.0809 | 0.0653 | 0.0809 |
| S03/ibm_marrakesh/ghz_8 | parity | 1.0000 | 1.3559 | 1.3711 | 0.3559 | 0.3711 |
| S06/ibm_marrakesh/ghz_8 | parity | 1.0000 | 1.1463 | 1.1575 | 0.1463 | 0.1575 |
| S07/iqm_garnet/bv_6 | parity | -1.0000 | -1.2370 | -1.2469 | 0.2370 | 0.2469 |
| S07/iqm_garnet/bv_8 | parity | -1.0000 | -1.0343 | -1.0430 | 0.0343 | 0.0430 |
| S01/ibm_marrakesh/ghz_8 | parity | 1.0000 | 1.0056 | 1.0134 | 0.0056 | 0.0134 |
| S02/ibm_kingston/ghz_8 | parity | 1.0000 | 1.0004 | 1.0033 | 0.0004 | 0.0033 |
| S03/ibm_marrakesh/ghz_5 | parity | 0.0000 | -0.0742 | -0.0770 | 0.0742 | 0.0770 |
| S01/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0209 | 0.0230 | 0.0209 | 0.0230 |
| S06/iqm_garnet/bv_6 | parity | -1.0000 | -1.1014 | -1.1031 | 0.1014 | 0.1031 |
| S03/iqm_garnet/bv_6 | parity | -1.0000 | -1.0562 | -1.0578 | 0.0562 | 0.0578 |
| S02/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0396 | 0.0411 | 0.0396 | 0.0411 |
| S02/iqm_garnet/bv_6 | parity | -1.0000 | -1.0150 | -1.0165 | 0.0150 | 0.0165 |
| S05/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0770 | 0.0782 | 0.0770 | 0.0782 |
| S04/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0699 | 0.0710 | 0.0699 | 0.0710 |
| S01/iqm_garnet/bv_4 | parity | 1.0000 | 1.0141 | 1.0151 | 0.0141 | 0.0151 |
| S04/ibm_marrakesh/ghz_5 | parity | 0.0000 | -0.0166 | -0.0176 | 0.0166 | 0.0176 |
| S05/ibm_kingston/ghz_8 | parity | 1.0000 | 0.9290 | 0.9282 | 0.0710 | 0.0718 |
| S02/ibm_marrakesh/bv_8 | parity | -1.0000 | -0.7411 | -0.7404 | 0.2589 | 0.2596 |
| S06/iqm_garnet/bv_4 | parity | 1.0000 | 1.0156 | 1.0162 | 0.0156 | 0.0162 |
| S02/ibm_marrakesh/bv_6 | parity | -1.0000 | -0.7896 | -0.7890 | 0.2104 | 0.2110 |
| S04/iqm_garnet/qft_7 | parity | 1.0000 | 0.0504 | 0.0498 | 0.9496 | 0.9502 |
| S04/iqm_garnet/bv_8 | parity | -1.0000 | -0.6417 | -0.6411 | 0.3583 | 0.3589 |
| S03/iqm_garnet/bv_4 | parity | 1.0000 | 0.9579 | 0.9574 | 0.0421 | 0.0426 |
| S05/ibm_marrakesh/bv_6 | parity | -1.0000 | -0.7755 | -0.7750 | 0.2245 | 0.2250 |
| S06/ibm_marrakesh/bv_8 | parity | -1.0000 | -0.7968 | -0.7964 | 0.2032 | 0.2036 |
| S03/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0516 | 0.0520 | 0.0516 | 0.0520 |
| S05/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0354 | 0.0357 | 0.0354 | 0.0357 |
| S04/ibm_marrakesh/bv_8 | parity | -1.0000 | -0.7874 | -0.7870 | 0.2126 | 0.2130 |
| S07/ibm_kingston/bv_6 | parity | -1.0000 | -0.8602 | -0.8599 | 0.1398 | 0.1401 |
| S03/ibm_marrakesh/bv_6 | parity | -1.0000 | -0.9468 | -0.9465 | 0.0532 | 0.0535 |
| S01/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0655 | 0.0657 | 0.0655 | 0.0657 |
| S01/ibm_marrakesh/bv_6 | parity | -1.0000 | -0.8851 | -0.8849 | 0.1149 | 0.1151 |
| S04/ibm_marrakesh/bv_6 | parity | -1.0000 | -0.9009 | -0.9007 | 0.0991 | 0.0993 |
| S05/ibm_kingston/bv_8 | parity | -1.0000 | -0.8300 | -0.8298 | 0.1700 | 0.1702 |
| S05/ibm_kingston/bv_6 | parity | -1.0000 | -0.8971 | -0.8970 | 0.1029 | 0.1030 |
| S02/ibm_kingston/bv_8 | parity | -1.0000 | -0.8472 | -0.8471 | 0.1528 | 0.1529 |
| S07/ibm_marrakesh/bv_6 | parity | -1.0000 | -0.8449 | -0.8448 | 0.1551 | 0.1552 |
| S03/ibm_kingston/bv_6 | parity | -1.0000 | -0.9327 | -0.9326 | 0.0673 | 0.0674 |
| S04/ibm_kingston/bv_6 | parity | -1.0000 | -0.9157 | -0.9156 | 0.0843 | 0.0844 |
| S06/ibm_kingston/bv_6 | parity | -1.0000 | -0.9498 | -0.9497 | 0.0502 | 0.0503 |
| S06/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0607 | 0.0608 | 0.0607 | 0.0608 |
| S02/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0436 | 0.0437 | 0.0436 | 0.0437 |
| S04/ibm_marrakesh/bv_4 | parity | 1.0000 | 0.9520 | 0.9520 | 0.0480 | 0.0480 |
| S03/ibm_kingston/bv_8 | parity | -1.0000 | -0.8314 | -0.8314 | 0.1686 | 0.1686 |
| S02/ibm_kingston/bv_6 | parity | -1.0000 | -0.9272 | -0.9271 | 0.0728 | 0.0729 |
| S07/ibm_marrakesh/bv_4 | parity | 1.0000 | 0.9252 | 0.9251 | 0.0748 | 0.0749 |
| S06/ibm_marrakesh/bv_6 | parity | -1.0000 | -0.9069 | -0.9069 | 0.0931 | 0.0931 |
| S01/ibm_kingston/bv_4 | parity | 1.0000 | 0.9574 | 0.9573 | 0.0426 | 0.0427 |
| S05/ibm_kingston/bv_4 | parity | 1.0000 | 0.9322 | 0.9322 | 0.0678 | 0.0678 |
| S01/ibm_kingston/bv_6 | parity | -1.0000 | -0.9429 | -0.9429 | 0.0571 | 0.0571 |
| S04/ibm_kingston/bv_4 | parity | 1.0000 | 0.9574 | 0.9574 | 0.0426 | 0.0426 |
| S03/ibm_marrakesh/bv_8 | parity | -1.0000 | -0.8374 | -0.8374 | 0.1626 | 0.1626 |
| S06/ibm_kingston/bv_4 | parity | 1.0000 | 0.9607 | 0.9607 | 0.0393 | 0.0393 |
| S02/ibm_kingston/bv_4 | parity | 1.0000 | 0.9447 | 0.9447 | 0.0553 | 0.0553 |
| S03/iqm_garnet/bv_8 | parity | -1.0000 | -0.8133 | -0.8133 | 0.1867 | 0.1867 |
| S01/ibm_marrakesh/bv_4 | parity | 1.0000 | 0.9507 | 0.9507 | 0.0493 | 0.0493 |
| S06/ibm_kingston/bv_8 | parity | -1.0000 | -0.8355 | -0.8355 | 0.1645 | 0.1645 |
| S05/iqm_garnet/qft_7 | parity | 1.0000 | 0.0279 | 0.0279 | 0.9721 | 0.9721 |
| S07/iqm_garnet/qft_5 | parity | -1.0000 | -0.1106 | -0.1106 | 0.8894 | 0.8894 |
| S02/ibm_marrakesh/qft_5 | parity | -1.0000 | -0.4797 | -0.4797 | 0.5203 | 0.5203 |
| S02/iqm_garnet/qft_5 | parity | -1.0000 | -0.1263 | -0.1263 | 0.8737 | 0.8737 |
| S04/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0823 | 0.0823 | 0.0823 | 0.0823 |
| S06/iqm_garnet/qft_5 | parity | -1.0000 | -0.2676 | -0.2676 | 0.7324 | 0.7324 |
| S05/ibm_marrakesh/qft_7 | parity | 1.0000 | 0.0576 | 0.0576 | 0.9424 | 0.9424 |
| S01/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0428 | 0.0428 | 0.0428 | 0.0428 |
| S05/iqm_garnet/grover_4 | parity | -0.9587 | -0.3187 | -0.3187 | 0.6401 | 0.6401 |
| S01/ibm_kingston/grover_4 | parity | -0.9587 | -0.5533 | -0.5533 | 0.4054 | 0.4054 |
| S05/ibm_kingston/qft_5 | parity | -1.0000 | -0.5605 | -0.5605 | 0.4395 | 0.4395 |
| S06/ibm_kingston/qft_7 | parity | 1.0000 | 0.3190 | 0.3190 | 0.6810 | 0.6810 |
| S06/ibm_marrakesh/grover_4 | parity | -0.9587 | -0.2479 | -0.2479 | 0.7109 | 0.7109 |
| S06/ibm_marrakesh/qft_7 | parity | 1.0000 | 0.1698 | 0.1698 | 0.8302 | 0.8302 |
| S06/ibm_kingston/grover_4 | parity | -0.9587 | -0.5673 | -0.5673 | 0.3915 | 0.3915 |
| S03/iqm_garnet/qft_5 | parity | -1.0000 | -0.0932 | -0.0932 | 0.9068 | 0.9068 |
| S05/iqm_garnet/qft_5 | parity | -1.0000 | -0.3930 | -0.3930 | 0.6070 | 0.6070 |
| S01/ibm_marrakesh/qft_7 | parity | 1.0000 | 0.1282 | 0.1282 | 0.8718 | 0.8718 |
| S05/iqm_garnet/bv_4 | parity | 1.0000 | 0.2691 | 0.2691 | 0.7309 | 0.7309 |
| S07/ibm_kingston/grover_4 | parity | -0.9587 | -0.3879 | -0.3879 | 0.5709 | 0.5709 |
| S05/ibm_marrakesh/qft_5 | parity | -1.0000 | -0.2467 | -0.2467 | 0.7533 | 0.7533 |
| S01/ibm_marrakesh/qft_5 | parity | -1.0000 | -0.1978 | -0.1978 | 0.8022 | 0.8022 |
| S05/ibm_kingston/grover_5 | parity | -0.9992 | -0.1131 | -0.1131 | 0.8861 | 0.8861 |
| S01/iqm_garnet/grover_4 | parity | -0.9587 | 0.0169 | 0.0169 | 0.9756 | 0.9756 |
| S01/ibm_marrakesh/ghz_3 | parity | 0.0000 | -0.0002 | -0.0002 | 0.0002 | 0.0002 |
| S04/ibm_marrakesh/qft_7 | parity | 1.0000 | 0.1310 | 0.1310 | 0.8690 | 0.8690 |
| S05/ibm_kingston/grover_4 | parity | -0.9587 | -0.4732 | -0.4732 | 0.4856 | 0.4856 |
| S01/iqm_garnet/grover_3 | parity | 0.9375 | 0.5649 | 0.5649 | 0.3726 | 0.3726 |
| S02/iqm_garnet/qft_3 | parity | 1.0000 | 0.6922 | 0.6922 | 0.3078 | 0.3078 |
| S07/iqm_garnet/grover_5 | parity | -0.9992 | -0.0022 | -0.0022 | 0.9970 | 0.9970 |
| S06/iqm_garnet/grover_4 | parity | -0.9587 | -0.0166 | -0.0166 | 0.9421 | 0.9421 |
| S02/iqm_garnet/grover_4 | parity | -0.9587 | -0.0581 | -0.0581 | 0.9007 | 0.9007 |
| S04/iqm_garnet/ghz_3 | parity | 0.0000 | -0.0023 | -0.0023 | 0.0023 | 0.0023 |
| S02/ibm_marrakesh/qft_7 | parity | 1.0000 | 0.0699 | 0.0699 | 0.9301 | 0.9301 |
| S02/iqm_garnet/grover_3 | parity | 0.9375 | 0.4948 | 0.4948 | 0.4427 | 0.4427 |
| S04/ibm_kingston/grover_4 | parity | -0.9587 | -0.3325 | -0.3325 | 0.6262 | 0.6262 |
| S07/ibm_marrakesh/grover_5 | parity | -0.9992 | -0.0516 | -0.0516 | 0.9475 | 0.9475 |
| S05/iqm_garnet/grover_3 | parity | 0.9375 | 0.1337 | 0.1337 | 0.8038 | 0.8038 |
| S01/ibm_kingston/qft_3 | parity | 1.0000 | 0.8697 | 0.8697 | 0.1303 | 0.1303 |
| S06/ibm_marrakesh/qft_5 | parity | -1.0000 | -0.3431 | -0.3431 | 0.6569 | 0.6569 |
| S03/ibm_marrakesh/grover_5 | parity | -0.9992 | -0.0340 | -0.0340 | 0.9651 | 0.9651 |
| S07/ibm_marrakesh/qft_7 | parity | 1.0000 | 0.0824 | 0.0824 | 0.9176 | 0.9176 |
| S06/iqm_garnet/qft_7 | parity | 1.0000 | 0.0167 | 0.0167 | 0.9833 | 0.9833 |
| S04/ibm_kingston/qft_7 | parity | 1.0000 | 0.0880 | 0.0880 | 0.9120 | 0.9120 |
| S02/ibm_marrakesh/grover_4 | parity | -0.9587 | -0.2642 | -0.2642 | 0.6945 | 0.6945 |
| S02/iqm_garnet/grover_5 | parity | -0.9992 | -0.0229 | -0.0229 | 0.9763 | 0.9763 |
| S03/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0508 | 0.0508 | 0.0508 | 0.0508 |
| S05/ibm_marrakesh/qft_3 | parity | 1.0000 | 0.8548 | 0.8548 | 0.1452 | 0.1452 |
| S02/ibm_kingston/qft_5 | parity | -1.0000 | -0.5727 | -0.5727 | 0.4273 | 0.4273 |
| S02/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0273 | 0.0273 | 0.0273 | 0.0273 |
| S03/iqm_garnet/qft_7 | parity | 1.0000 | -0.0156 | -0.0156 | 1.0156 | 1.0156 |
| S03/ibm_kingston/grover_3 | parity | 0.9375 | 0.7086 | 0.7086 | 0.2289 | 0.2289 |
| S03/ibm_kingston/grover_5 | parity | -0.9992 | 0.0002 | 0.0002 | 0.9994 | 0.9994 |
| S01/ibm_kingston/grover_3 | parity | 0.9375 | 0.8076 | 0.8076 | 0.1299 | 0.1299 |
| S04/ibm_marrakesh/grover_3 | parity | 0.9375 | 0.8239 | 0.8239 | 0.1136 | 0.1136 |
| S02/ibm_kingston/grover_5 | parity | -0.9992 | -0.1095 | -0.1095 | 0.8897 | 0.8897 |
| S07/ibm_kingston/qft_7 | parity | 1.0000 | 0.2092 | 0.2092 | 0.7908 | 0.7908 |
| S03/ibm_kingston/qft_3 | parity | 1.0000 | 0.4761 | 0.4761 | 0.5239 | 0.5239 |
| S05/ibm_kingston/qft_7 | parity | 1.0000 | 0.3890 | 0.3890 | 0.6110 | 0.6110 |
| S07/ibm_kingston/grover_3 | parity | 0.9375 | 0.6945 | 0.6945 | 0.2430 | 0.2430 |
| S02/ibm_marrakesh/grover_5 | parity | -0.9992 | -0.0157 | -0.0157 | 0.9834 | 0.9834 |
| S06/iqm_garnet/qft_3 | parity | 1.0000 | 0.7465 | 0.7465 | 0.2535 | 0.2535 |
| S07/iqm_garnet/ghz_3 | parity | 0.0000 | -0.1420 | -0.1420 | 0.1420 | 0.1420 |
| S07/ibm_kingston/qft_5 | parity | -1.0000 | -0.4515 | -0.4515 | 0.5485 | 0.5485 |
| S05/ibm_kingston/grover_3 | parity | 0.9375 | 0.7994 | 0.7994 | 0.1381 | 0.1381 |
| S07/iqm_garnet/qft_3 | parity | 1.0000 | 0.8264 | 0.8264 | 0.1736 | 0.1736 |
| S07/ibm_kingston/grover_5 | parity | -0.9992 | -0.0454 | -0.0454 | 0.9538 | 0.9538 |
| S03/ibm_kingston/qft_7 | parity | 1.0000 | 0.4319 | 0.4319 | 0.5681 | 0.5681 |
| S06/ibm_marrakesh/grover_3 | parity | 0.9375 | 0.7674 | 0.7674 | 0.1701 | 0.1701 |
| S06/ibm_marrakesh/qft_3 | parity | 1.0000 | 0.8571 | 0.8571 | 0.1429 | 0.1429 |
| S02/iqm_garnet/qft_7 | parity | 1.0000 | 0.0477 | 0.0477 | 0.9523 | 0.9523 |
| S06/iqm_garnet/grover_5 | parity | -0.9992 | -0.0041 | -0.0041 | 0.9951 | 0.9951 |
| S03/ibm_marrakesh/qft_5 | parity | -1.0000 | -0.2554 | -0.2554 | 0.7446 | 0.7446 |
| S05/ibm_kingston/qft_3 | parity | 1.0000 | 0.8813 | 0.8813 | 0.1187 | 0.1187 |
| S07/ibm_kingston/qft_3 | parity | 1.0000 | 0.8529 | 0.8529 | 0.1471 | 0.1471 |
| S04/ibm_kingston/grover_3 | parity | 0.9375 | 0.7738 | 0.7738 | 0.1637 | 0.1637 |
| S02/iqm_garnet/bv_4 | parity | 1.0000 | 0.9992 | 0.9992 | 0.0008 | 0.0008 |
| S03/ibm_kingston/grover_4 | parity | -0.9587 | -0.5431 | -0.5431 | 0.4157 | 0.4157 |
| S05/iqm_garnet/grover_5 | parity | -0.9992 | 0.0436 | 0.0436 | 1.0428 | 1.0428 |
| S03/iqm_garnet/qft_3 | parity | 1.0000 | 0.7131 | 0.7131 | 0.2869 | 0.2869 |
| S01/iqm_garnet/qft_5 | parity | -1.0000 | 0.0073 | 0.0073 | 1.0073 | 1.0073 |
| S01/ibm_marrakesh/qft_3 | parity | 1.0000 | 0.8442 | 0.8442 | 0.1558 | 0.1558 |
| S03/iqm_garnet/grover_3 | parity | 0.9375 | 0.3763 | 0.3763 | 0.5612 | 0.5612 |
| S01/iqm_garnet/grover_5 | parity | -0.9992 | -0.0393 | -0.0393 | 0.9599 | 0.9599 |
| S06/ibm_marrakesh/grover_5 | parity | -0.9992 | -0.1082 | -0.1082 | 0.8909 | 0.8909 |

### ZNEPro (cal) loses to Raw: 38 of 252 parity values

By QPU/family: `ibm_kingston`/ghz 14, `ibm_kingston`/grover 1, `ibm_marrakesh`/ghz 11, `ibm_marrakesh`/qft_roundtrip 1, `iqm_garnet`/ghz 4, `iqm_garnet`/grover 4, `iqm_garnet`/qft_roundtrip 3.
By circuit: `ghz_3` 16, `ghz_5` 13, `grover_4` 1, `grover_5` 4, `qft_3` 1, `qft_5` 1, `qft_7` 2.

| Record | Metric | Ideal | Raw | ZNEPro (cal) | \|err\| Raw | \|err\| ZNEPro (cal) |
|---|---|---|---|---|---|---|
| S07/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0186 | -0.1400 | 0.0186 | 0.1400 |
| S07/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0674 | -0.1319 | 0.0674 | 0.1319 |
| S06/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0420 | 0.0928 | 0.0420 | 0.0928 |
| S02/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0117 | -0.0369 | 0.0117 | 0.0369 |
| S07/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.1257 | 0.1471 | 0.1257 | 0.1471 |
| S01/iqm_garnet/qft_5 | parity | -1.0000 | 0.0049 | 0.0210 | 1.0049 | 1.0210 |
| S05/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.1082 | 0.1226 | 0.1082 | 0.1226 |
| S04/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0754 | 0.0888 | 0.0754 | 0.0888 |
| S05/iqm_garnet/grover_5 | parity | -0.9992 | 0.0322 | 0.0447 | 1.0314 | 1.0439 |
| S01/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0410 | 0.0519 | 0.0410 | 0.0519 |
| S03/ibm_marrakesh/qft_3 | parity | 1.0000 | -0.1755 | -0.1851 | 1.1755 | 1.1851 |
| S01/ibm_kingston/ghz_5 | parity | 0.0000 | 0.1028 | 0.1122 | 0.1028 | 0.1122 |
| S03/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0632 | 0.0720 | 0.0632 | 0.0720 |
| S04/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0686 | 0.0770 | 0.0686 | 0.0770 |
| S05/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0745 | 0.0827 | 0.0745 | 0.0827 |
| S07/iqm_garnet/qft_7 | parity | 1.0000 | -0.0215 | -0.0294 | 1.0215 | 1.0294 |
| S06/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0679 | 0.0753 | 0.0679 | 0.0753 |
| S02/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0610 | 0.0682 | 0.0610 | 0.0682 |
| S06/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0352 | -0.0421 | 0.0352 | 0.0421 |
| S04/ibm_marrakesh/ghz_3 | parity | 0.0000 | -0.0107 | 0.0176 | 0.0107 | 0.0176 |
| S07/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0869 | 0.0936 | 0.0869 | 0.0936 |
| S06/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0803 | 0.0863 | 0.0803 | 0.0863 |
| S05/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.1008 | 0.1066 | 0.1008 | 0.1066 |
| S02/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0459 | 0.0512 | 0.0459 | 0.0512 |
| S07/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0486 | 0.0535 | 0.0486 | 0.0535 |
| S03/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0544 | 0.0590 | 0.0544 | 0.0590 |
| S04/iqm_garnet/grover_5 | parity | -0.9992 | 0.0176 | 0.0221 | 1.0167 | 1.0212 |
| S05/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0518 | 0.0549 | 0.0518 | 0.0549 |
| S02/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0500 | 0.0530 | 0.0500 | 0.0530 |
| S01/iqm_garnet/grover_4 | parity | -0.9587 | 0.0137 | 0.0163 | 0.9724 | 0.9750 |
| S01/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0671 | 0.0698 | 0.0671 | 0.0698 |
| S06/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0283 | 0.0309 | 0.0283 | 0.0309 |
| S02/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0410 | 0.0435 | 0.0410 | 0.0435 |
| S01/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0286 | 0.0305 | 0.0286 | 0.0305 |
| S07/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0254 | 0.0272 | 0.0254 | 0.0272 |
| S03/iqm_garnet/qft_7 | parity | 1.0000 | -0.0117 | -0.0129 | 1.0117 | 1.0129 |
| S06/iqm_garnet/grover_5 | parity | -0.9992 | -0.0029 | -0.0027 | 0.9962 | 0.9964 |
| S03/ibm_kingston/grover_5 | parity | -0.9992 | 0.0002 | 0.0003 | 0.9994 | 0.9994 |

### ZNEPro (cal) loses to M3: 65 of 252 parity values

By QPU/family: `ibm_kingston`/bv 9, `ibm_kingston`/ghz 13, `ibm_kingston`/grover 1, `ibm_marrakesh`/bv 4, `ibm_marrakesh`/ghz 11, `ibm_marrakesh`/grover 1, `ibm_marrakesh`/qft_roundtrip 1, `iqm_garnet`/bv 3, `iqm_garnet`/ghz 8, `iqm_garnet`/grover 9, `iqm_garnet`/qft_roundtrip 5.
By circuit: `bv_4` 8, `bv_6` 7, `bv_8` 1, `ghz_3` 14, `ghz_5` 18, `grover_4` 2, `grover_5` 9, `qft_3` 1, `qft_5` 2, `qft_7` 3.

| Record | Metric | Ideal | M3 | ZNEPro (cal) | \|err\| M3 | \|err\| ZNEPro (cal) |
|---|---|---|---|---|---|---|
| S05/iqm_garnet/bv_6 | parity | -1.0000 | -0.8974 | -0.8054 | 0.1026 | 0.1946 |
| S07/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0955 | 0.1471 | 0.0955 | 0.1471 |
| S05/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0354 | 0.0827 | 0.0354 | 0.0827 |
| S01/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0655 | 0.1122 | 0.0655 | 0.1122 |
| S07/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0541 | 0.0936 | 0.0541 | 0.0936 |
| S05/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0893 | 0.1226 | 0.0893 | 0.1226 |
| S02/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0193 | 0.0512 | 0.0193 | 0.0512 |
| S01/ibm_marrakesh/ghz_3 | parity | 0.0000 | -0.0002 | 0.0305 | 0.0002 | 0.0305 |
| S06/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0631 | 0.0928 | 0.0631 | 0.0928 |
| S01/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0428 | 0.0698 | 0.0428 | 0.0698 |
| S02/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0273 | 0.0530 | 0.0273 | 0.0530 |
| S01/ibm_marrakesh/bv_4 | parity | 1.0000 | 0.9507 | 0.9250 | 0.0493 | 0.0750 |
| S07/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0282 | 0.0535 | 0.0282 | 0.0535 |
| S02/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0436 | 0.0682 | 0.0436 | 0.0682 |
| S05/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0314 | 0.0549 | 0.0314 | 0.0549 |
| S03/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0516 | 0.0720 | 0.0516 | 0.0720 |
| S05/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0863 | 0.1066 | 0.0863 | 0.1066 |
| S04/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0699 | 0.0888 | 0.0699 | 0.0888 |
| S04/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0653 | 0.0811 | 0.0653 | 0.0811 |
| S04/iqm_garnet/bv_6 | parity | -1.0000 | -0.8274 | -0.8127 | 0.1726 | 0.1873 |
| S06/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0607 | 0.0753 | 0.0607 | 0.0753 |
| S03/ibm_marrakesh/bv_8 | parity | -1.0000 | -0.8374 | -0.8232 | 0.1626 | 0.1768 |
| S02/ibm_kingston/bv_4 | parity | 1.0000 | 0.9447 | 0.9310 | 0.0553 | 0.0690 |
| S01/iqm_garnet/qft_5 | parity | -1.0000 | 0.0073 | 0.0210 | 1.0073 | 1.0210 |
| S01/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0390 | 0.0519 | 0.0390 | 0.0519 |
| S07/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0152 | 0.0272 | 0.0152 | 0.0272 |
| S01/ibm_kingston/bv_4 | parity | 1.0000 | 0.9574 | 0.9456 | 0.0426 | 0.0544 |
| S02/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0324 | 0.0435 | 0.0324 | 0.0435 |
| S07/ibm_kingston/bv_4 | parity | 1.0000 | 0.8944 | 0.8837 | 0.1056 | 0.1163 |
| S07/ibm_kingston/bv_6 | parity | -1.0000 | -0.8602 | -0.8504 | 0.1398 | 0.1496 |
| S02/ibm_marrakesh/bv_4 | parity | 1.0000 | 0.7914 | 0.7818 | 0.2086 | 0.2182 |
| S06/iqm_garnet/qft_5 | parity | -1.0000 | -0.2676 | -0.2592 | 0.7324 | 0.7408 |
| S03/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0508 | 0.0590 | 0.0508 | 0.0590 |
| S02/iqm_garnet/grover_5 | parity | -0.9992 | -0.0229 | -0.0148 | 0.9763 | 0.9843 |
| S06/ibm_kingston/bv_4 | parity | 1.0000 | 0.9607 | 0.9530 | 0.0393 | 0.0470 |
| S04/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0105 | 0.0176 | 0.0105 | 0.0176 |
| S05/ibm_kingston/bv_6 | parity | -1.0000 | -0.8971 | -0.8901 | 0.1029 | 0.1099 |
| S06/ibm_marrakesh/bv_6 | parity | -1.0000 | -0.9069 | -0.9005 | 0.0931 | 0.0995 |
| S06/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0254 | 0.0309 | 0.0254 | 0.0309 |
| S05/iqm_garnet/qft_7 | parity | 1.0000 | 0.0279 | 0.0225 | 0.9721 | 0.9775 |
| S03/ibm_marrakesh/qft_3 | parity | 1.0000 | -0.1799 | -0.1851 | 1.1799 | 1.1851 |
| S06/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0832 | 0.0863 | 0.0832 | 0.0863 |
| S04/ibm_kingston/bv_4 | parity | 1.0000 | 0.9574 | 0.9546 | 0.0426 | 0.0454 |
| S02/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0396 | 0.0423 | 0.0396 | 0.0423 |
| S03/iqm_garnet/grover_5 | parity | -0.9992 | -0.0318 | -0.0294 | 0.9674 | 0.9698 |
| S01/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0209 | 0.0232 | 0.0209 | 0.0232 |
| S06/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0389 | 0.0406 | 0.0389 | 0.0406 |
| S06/iqm_garnet/grover_5 | parity | -0.9992 | -0.0041 | -0.0027 | 0.9951 | 0.9964 |
| S04/ibm_kingston/bv_6 | parity | -1.0000 | -0.9157 | -0.9144 | 0.0843 | 0.0856 |
| S05/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0770 | 0.0782 | 0.0770 | 0.0782 |
| S05/iqm_garnet/grover_5 | parity | -0.9992 | 0.0436 | 0.0447 | 1.0428 | 1.0439 |
| S06/iqm_garnet/qft_7 | parity | 1.0000 | 0.0167 | 0.0157 | 0.9833 | 0.9843 |
| S01/ibm_kingston/bv_6 | parity | -1.0000 | -0.9429 | -0.9422 | 0.0571 | 0.0578 |
| S01/iqm_garnet/grover_5 | parity | -0.9992 | -0.0393 | -0.0386 | 0.9599 | 0.9605 |
| S04/iqm_garnet/qft_7 | parity | 1.0000 | 0.0504 | 0.0498 | 0.9496 | 0.9502 |
| S03/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0010 | 0.0014 | 0.0010 | 0.0014 |
| S03/iqm_garnet/grover_4 | parity | -0.9587 | -0.0764 | -0.0761 | 0.8824 | 0.8826 |
| S04/iqm_garnet/grover_5 | parity | -0.9992 | 0.0220 | 0.0221 | 1.0211 | 1.0212 |
| S06/iqm_garnet/grover_4 | parity | -0.9587 | -0.0166 | -0.0165 | 0.9421 | 0.9422 |
| S03/ibm_kingston/grover_5 | parity | -0.9992 | 0.0002 | 0.0003 | 0.9994 | 0.9994 |
| S04/ibm_marrakesh/grover_5 | parity | -0.9992 | -0.0145 | -0.0145 | 0.9846 | 0.9847 |
| S05/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0890 | 0.0890 | 0.0890 | 0.0890 |
| S01/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0122 | 0.0122 | 0.0122 | 0.0122 |
| S07/iqm_garnet/grover_5 | parity | -0.9992 | -0.0022 | -0.0021 | 0.9970 | 0.9970 |
| S05/iqm_garnet/bv_4 | parity | 1.0000 | 0.2691 | 0.2691 | 0.7309 | 0.7309 |

### ZNEPro (cal) loses to Mitiq REM: 64 of 252 parity values

By QPU/family: `ibm_kingston`/bv 9, `ibm_kingston`/ghz 13, `ibm_kingston`/grover 1, `ibm_marrakesh`/bv 4, `ibm_marrakesh`/ghz 11, `ibm_marrakesh`/grover 1, `ibm_marrakesh`/qft_roundtrip 1, `iqm_garnet`/bv 2, `iqm_garnet`/ghz 9, `iqm_garnet`/grover 9, `iqm_garnet`/qft_roundtrip 4.
By circuit: `bv_4` 7, `bv_6` 7, `bv_8` 1, `ghz_3` 14, `ghz_5` 18, `ghz_8` 1, `grover_4` 2, `grover_5` 9, `qft_3` 1, `qft_5` 2, `qft_7` 2.

| Record | Metric | Ideal | Mitiq REM | ZNEPro (cal) | \|err\| Mitiq REM | \|err\| ZNEPro (cal) |
|---|---|---|---|---|---|---|
| S05/iqm_garnet/bv_6 | parity | -1.0000 | -0.8984 | -0.8054 | 0.1016 | 0.1946 |
| S07/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0954 | 0.1471 | 0.0954 | 0.1471 |
| S05/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0357 | 0.0827 | 0.0357 | 0.0827 |
| S01/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0657 | 0.1122 | 0.0657 | 0.1122 |
| S07/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0541 | 0.0936 | 0.0541 | 0.0936 |
| S05/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0886 | 0.1226 | 0.0886 | 0.1226 |
| S02/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0189 | 0.0512 | 0.0189 | 0.0512 |
| S01/ibm_marrakesh/ghz_3 | parity | 0.0000 | -0.0002 | 0.0305 | 0.0002 | 0.0305 |
| S06/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0630 | 0.0928 | 0.0630 | 0.0928 |
| S01/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0428 | 0.0698 | 0.0428 | 0.0698 |
| S02/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0273 | 0.0530 | 0.0273 | 0.0530 |
| S01/ibm_marrakesh/bv_4 | parity | 1.0000 | 0.9507 | 0.9250 | 0.0493 | 0.0750 |
| S07/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0281 | 0.0535 | 0.0281 | 0.0535 |
| S02/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0437 | 0.0682 | 0.0437 | 0.0682 |
| S05/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0314 | 0.0549 | 0.0314 | 0.0549 |
| S05/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0863 | 0.1066 | 0.0863 | 0.1066 |
| S03/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0520 | 0.0720 | 0.0520 | 0.0720 |
| S04/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0710 | 0.0888 | 0.0710 | 0.0888 |
| S04/iqm_garnet/bv_6 | parity | -1.0000 | -0.8283 | -0.8127 | 0.1717 | 0.1873 |
| S01/ibm_marrakesh/ghz_5 | parity | 0.0000 | 0.0364 | 0.0519 | 0.0364 | 0.0519 |
| S06/ibm_kingston/ghz_5 | parity | 0.0000 | 0.0608 | 0.0753 | 0.0608 | 0.0753 |
| S03/ibm_marrakesh/bv_8 | parity | -1.0000 | -0.8374 | -0.8232 | 0.1626 | 0.1768 |
| S02/ibm_kingston/bv_4 | parity | 1.0000 | 0.9447 | 0.9310 | 0.0553 | 0.0690 |
| S01/iqm_garnet/qft_5 | parity | -1.0000 | 0.0073 | 0.0210 | 1.0073 | 1.0210 |
| S07/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0152 | 0.0272 | 0.0152 | 0.0272 |
| S01/ibm_kingston/bv_4 | parity | 1.0000 | 0.9573 | 0.9456 | 0.0427 | 0.0544 |
| S02/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0324 | 0.0435 | 0.0324 | 0.0435 |
| S07/ibm_kingston/bv_4 | parity | 1.0000 | 0.8944 | 0.8837 | 0.1056 | 0.1163 |
| S02/ibm_marrakesh/bv_4 | parity | 1.0000 | 0.7914 | 0.7818 | 0.2086 | 0.2182 |
| S07/ibm_kingston/bv_6 | parity | -1.0000 | -0.8599 | -0.8504 | 0.1401 | 0.1496 |
| S06/iqm_garnet/qft_5 | parity | -1.0000 | -0.2676 | -0.2592 | 0.7324 | 0.7408 |
| S03/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0508 | 0.0590 | 0.0508 | 0.0590 |
| S02/iqm_garnet/grover_5 | parity | -0.9992 | -0.0229 | -0.0148 | 0.9763 | 0.9843 |
| S06/ibm_kingston/bv_4 | parity | 1.0000 | 0.9607 | 0.9530 | 0.0393 | 0.0470 |
| S04/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0105 | 0.0176 | 0.0105 | 0.0176 |
| S05/ibm_kingston/bv_6 | parity | -1.0000 | -0.8970 | -0.8901 | 0.1030 | 0.1099 |
| S06/ibm_marrakesh/bv_6 | parity | -1.0000 | -0.9069 | -0.9005 | 0.0931 | 0.0995 |
| S06/ibm_marrakesh/ghz_3 | parity | 0.0000 | 0.0254 | 0.0309 | 0.0254 | 0.0309 |
| S05/iqm_garnet/qft_7 | parity | 1.0000 | 0.0279 | 0.0225 | 0.9721 | 0.9775 |
| S03/ibm_marrakesh/qft_3 | parity | 1.0000 | -0.1799 | -0.1851 | 1.1799 | 1.1851 |
| S06/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0368 | 0.0406 | 0.0368 | 0.0406 |
| S06/ibm_kingston/ghz_3 | parity | 0.0000 | 0.0832 | 0.0863 | 0.0832 | 0.0863 |
| S04/ibm_kingston/bv_4 | parity | 1.0000 | 0.9574 | 0.9546 | 0.0426 | 0.0454 |
| S03/iqm_garnet/grover_5 | parity | -0.9992 | -0.0318 | -0.0294 | 0.9674 | 0.9698 |
| S06/iqm_garnet/grover_5 | parity | -0.9992 | -0.0041 | -0.0027 | 0.9951 | 0.9964 |
| S04/ibm_kingston/bv_6 | parity | -1.0000 | -0.9156 | -0.9144 | 0.0844 | 0.0856 |
| S02/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0411 | 0.0423 | 0.0411 | 0.0423 |
| S05/iqm_garnet/grover_5 | parity | -0.9992 | 0.0436 | 0.0447 | 1.0428 | 1.0439 |
| S06/iqm_garnet/qft_7 | parity | 1.0000 | 0.0167 | 0.0157 | 0.9833 | 0.9843 |
| S01/ibm_kingston/bv_6 | parity | -1.0000 | -0.9429 | -0.9422 | 0.0571 | 0.0578 |
| S01/iqm_garnet/grover_5 | parity | -0.9992 | -0.0393 | -0.0386 | 0.9599 | 0.9605 |
| S03/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0008 | 0.0014 | 0.0008 | 0.0014 |
| S03/iqm_garnet/ghz_8 | parity | 1.0000 | 0.9970 | 0.9967 | 0.0030 | 0.0033 |
| S03/iqm_garnet/grover_4 | parity | -0.9587 | -0.0764 | -0.0761 | 0.8824 | 0.8826 |
| S01/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0230 | 0.0232 | 0.0230 | 0.0232 |
| S04/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0809 | 0.0811 | 0.0809 | 0.0811 |
| S04/iqm_garnet/grover_5 | parity | -0.9992 | 0.0220 | 0.0221 | 1.0211 | 1.0212 |
| S06/iqm_garnet/grover_4 | parity | -0.9587 | -0.0166 | -0.0165 | 0.9421 | 0.9422 |
| S03/ibm_kingston/grover_5 | parity | -0.9992 | 0.0002 | 0.0003 | 0.9994 | 0.9994 |
| S04/ibm_marrakesh/grover_5 | parity | -0.9992 | -0.0145 | -0.0145 | 0.9846 | 0.9847 |
| S05/iqm_garnet/ghz_5 | parity | 0.0000 | 0.0782 | 0.0782 | 0.0782 | 0.0782 |
| S05/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0890 | 0.0890 | 0.0890 | 0.0890 |
| S01/iqm_garnet/ghz_3 | parity | 0.0000 | 0.0122 | 0.0122 | 0.0122 | 0.0122 |
| S07/iqm_garnet/grover_5 | parity | -0.9992 | -0.0022 | -0.0021 | 0.9970 | 0.9970 |

## Attribution

Derived from qbench (https://github.com/asif-saad/qbench), data licensed CC BY 4.0, code MIT. See NOTICE.
