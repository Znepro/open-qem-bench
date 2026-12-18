# 2026-12-17_qbench_A_raw-m3-znepro-calibrated

> open-qem-bench is maintained by ZNEPro, the developer of the ZNEPro mitigation API, which is one of the methods under test. Datasets are independent third-party publications pinned by commit; metrics and reporting rules are fixed for all methods; losses are reported for every method, including ZNEPro.

Dataset `qbench` from https://github.com/asif-saad/qbench at pinned commit `8654de15316ad6dd59b11e60fc855f664ec60880`. Confidence: executed circuits replayed as archived. Track A (offline replay, 0 extra shots).

Raw-match gate: 441/441 published raw numbers recomputed within 1e-09; excluded records: 0.
Failed method results: 0.

Score: mean absolute error (MAE) to the ideal; lower is better. Intervals are 95% percentile bootstrap CIs (B = 10000, seed 20261217). W/L/T = wins / **losses** / ties on absolute error per circuit (tie tolerance 1e-9). Paired differences: negative means the first method has lower error.

## Headline metric

| QPU | n | Raw MAE [95% CI] | M3 MAE [95% CI] | ZNEPro (cal) MAE [95% CI] | M3 − Raw [95% CI] | M3 vs Raw (W/**L**/T) | ZNEPro (cal) − Raw [95% CI] | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) − M3 [95% CI] | ZNEPro (cal) vs M3 (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|---|---|
| `ibm_kingston` | 84 | 0.2238 [0.1692, 0.2839] | 0.2064 [0.1499, 0.2680] | 0.1646 [0.1123, 0.2230] | -0.0175 [-0.0205, -0.0146] | 79 / **5** / 0 | -0.0592 [-0.0697, -0.0491] | 82 / **2** / 0 | -0.0418 [-0.0529, -0.0308] | 68 / **16** / 0 |
| `ibm_marrakesh` | 84 | 0.2747 [0.2163, 0.3366] | 0.2537 [0.1938, 0.3167] | 0.2058 [0.1494, 0.2661] | -0.0211 [-0.0248, -0.0175] | 81 / **3** / 0 | -0.0689 [-0.0809, -0.0576] | 83 / **1** / 0 | -0.0478 [-0.0605, -0.0360] | 71 / **13** / 0 |
| `iqm_garnet` | 84 | 0.3900 [0.3133, 0.4684] | 0.3533 [0.2729, 0.4354] | 0.3120 [0.2332, 0.3951] | -0.0367 [-0.0425, -0.0310] | 79 / **5** / 0 | -0.0780 [-0.0915, -0.0649] | 78 / **6** / 0 | -0.0413 [-0.0554, -0.0280] | 66 / **18** / 0 |
| **all (3 QPUs)** | 252 | 0.2962 [0.2590, 0.3356] | 0.2711 [0.2327, 0.3117] | 0.2275 [0.1900, 0.2670] | -0.0251 [-0.0277, -0.0224] | 239 / **13** / 0 | -0.0687 [-0.0758, -0.0618] | 243 / **9** / 0 | -0.0436 [-0.0510, -0.0366] | 205 / **47** / 0 |

### Headline: by QPU and family

| QPU | family | n | Raw MAE | M3 MAE | ZNEPro (cal) MAE | M3 vs Raw (W/**L**/T) | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) vs M3 (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|
| `ibm_kingston` | bv | 21 | 0.0443 | 0.0324 | 0.0305 | 21 / **0** / 0 | 21 / **0** / 0 | 10 / **11** / 0 |
| `ibm_kingston` | ghz | 21 | 0.0541 | 0.0149 | 0.0132 | 21 / **0** / 0 | 21 / **0** / 0 | 18 / **3** / 0 |
| `ibm_kingston` | grover | 21 | 0.5021 | 0.4949 | 0.4191 | 17 / **4** / 0 | 20 / **1** / 0 | 20 / **1** / 0 |
| `ibm_kingston` | qft_roundtrip | 21 | 0.2947 | 0.2831 | 0.1954 | 20 / **1** / 0 | 20 / **1** / 0 | 20 / **1** / 0 |
| `ibm_marrakesh` | bv | 21 | 0.0665 | 0.0492 | 0.0443 | 21 / **0** / 0 | 21 / **0** / 0 | 14 / **7** / 0 |
| `ibm_marrakesh` | ghz | 21 | 0.0807 | 0.0412 | 0.0243 | 19 / **2** / 0 | 21 / **0** / 0 | 16 / **5** / 0 |
| `ibm_marrakesh` | grover | 21 | 0.5956 | 0.5849 | 0.5153 | 20 / **1** / 0 | 20 / **1** / 0 | 20 / **1** / 0 |
| `ibm_marrakesh` | qft_roundtrip | 21 | 0.3561 | 0.3395 | 0.2395 | 21 / **0** / 0 | 21 / **0** / 0 | 21 / **0** / 0 |
| `iqm_garnet` | bv | 21 | 0.1063 | 0.0592 | 0.0482 | 21 / **0** / 0 | 21 / **0** / 0 | 16 / **5** / 0 |
| `iqm_garnet` | ghz | 21 | 0.0883 | 0.0281 | 0.0079 | 20 / **1** / 0 | 21 / **0** / 0 | 18 / **3** / 0 |
| `iqm_garnet` | grover | 21 | 0.8157 | 0.7982 | 0.7913 | 18 / **3** / 0 | 15 / **6** / 0 | 11 / **10** / 0 |
| `iqm_garnet` | qft_roundtrip | 21 | 0.5495 | 0.5278 | 0.4006 | 20 / **1** / 0 | 21 / **0** / 0 | 21 / **0** / 0 |

## Parity metric

| QPU | n | Raw MAE [95% CI] | M3 MAE [95% CI] | ZNEPro (cal) MAE [95% CI] | M3 − Raw [95% CI] | M3 vs Raw (W/**L**/T) | ZNEPro (cal) − Raw [95% CI] | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) − M3 [95% CI] | ZNEPro (cal) vs M3 (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|---|---|
| `ibm_kingston` | 84 | 0.3296 [0.2692, 0.3925] | 0.2875 [0.2257, 0.3528] | 0.2586 [0.2015, 0.3204] | -0.0421 [-0.0507, -0.0342] | 82 / **2** / 0 | -0.0710 [-0.0823, -0.0596] | 69 / **15** / 0 | -0.0289 [-0.0376, -0.0202] | 61 / **23** / 0 |
| `ibm_marrakesh` | 84 | 0.4173 [0.3452, 0.4893] | 0.3705 [0.2955, 0.4461] | 0.3351 [0.2619, 0.4107] | -0.0468 [-0.0588, -0.0357] | 80 / **4** / 0 | -0.0822 [-0.0976, -0.0670] | 72 / **12** / 0 | -0.0354 [-0.0477, -0.0246] | 67 / **17** / 0 |
| `iqm_garnet` | 84 | 0.5086 [0.4328, 0.5827] | 0.4220 [0.3391, 0.5067] | 0.3923 [0.3076, 0.4796] | -0.0865 [-0.1092, -0.0650] | 73 / **11** / 0 | -0.1163 [-0.1420, -0.0908] | 73 / **11** / 0 | -0.0298 [-0.0403, -0.0200] | 59 / **25** / 0 |
| **all (3 QPUs)** | 252 | 0.4185 [0.3785, 0.4596] | 0.3600 [0.3178, 0.4041] | 0.3287 [0.2871, 0.3722] | -0.0585 [-0.0677, -0.0496] | 235 / **17** / 0 | -0.0898 [-0.1008, -0.0793] | 214 / **38** / 0 | -0.0313 [-0.0375, -0.0256] | 187 / **65** / 0 |

### Parity: by QPU and family

| QPU | family | n | Raw MAE | M3 MAE | ZNEPro (cal) MAE | M3 vs Raw (W/**L**/T) | ZNEPro (cal) vs Raw (W/**L**/T) | ZNEPro (cal) vs M3 (W/**L**/T) |
|---|---|---|---|---|---|---|---|---|
| `ibm_kingston` | bv | 21 | 0.1555 | 0.1008 | 0.0984 | 21 / **0** / 0 | 21 / **0** / 0 | 12 / **9** / 0 |
| `ibm_kingston` | ghz | 21 | 0.1059 | 0.0483 | 0.0544 | 19 / **2** / 0 | 7 / **14** / 0 | 8 / **13** / 0 |
| `ibm_kingston` | grover | 21 | 0.5463 | 0.5253 | 0.4550 | 21 / **0** / 0 | 20 / **1** / 0 | 20 / **1** / 0 |
| `ibm_kingston` | qft_roundtrip | 21 | 0.5110 | 0.4758 | 0.4267 | 21 / **0** / 0 | 21 / **0** / 0 | 21 / **0** / 0 |
| `ibm_marrakesh` | bv | 21 | 0.2239 | 0.1457 | 0.1218 | 21 / **0** / 0 | 21 / **0** / 0 | 17 / **4** / 0 |
| `ibm_marrakesh` | ghz | 21 | 0.1311 | 0.0799 | 0.0613 | 18 / **3** / 0 | 10 / **11** / 0 | 10 / **11** / 0 |
| `ibm_marrakesh` | grover | 21 | 0.6436 | 0.6167 | 0.5500 | 21 / **0** / 0 | 21 / **0** / 0 | 20 / **1** / 0 |
| `ibm_marrakesh` | qft_roundtrip | 21 | 0.6704 | 0.6396 | 0.6070 | 20 / **1** / 0 | 20 / **1** / 0 | 20 / **1** / 0 |
| `iqm_garnet` | bv | 21 | 0.3163 | 0.1400 | 0.1096 | 20 / **1** / 0 | 21 / **0** / 0 | 18 / **3** / 0 |
| `iqm_garnet` | ghz | 21 | 0.1683 | 0.0670 | 0.0499 | 17 / **4** / 0 | 17 / **4** / 0 | 13 / **8** / 0 |
| `iqm_garnet` | grover | 21 | 0.8089 | 0.7831 | 0.7574 | 18 / **3** / 0 | 17 / **4** / 0 | 12 / **9** / 0 |
| `iqm_garnet` | qft_roundtrip | 21 | 0.7408 | 0.6980 | 0.6522 | 18 / **3** / 0 | 18 / **3** / 0 | 16 / **5** / 0 |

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

## Attribution

Derived from qbench (https://github.com/asif-saad/qbench), data licensed CC BY 4.0, code MIT. See NOTICE.
