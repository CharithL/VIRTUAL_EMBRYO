# R14 results: infant length 3, 6, 9 → 12 months (pass; not neural)

**Result: pass.** On 169 new children (SMOCC, Netherlands), the fixed slowing rule from R05 (half-life one year) forecast 12-month length better than both comparators, with both upper 95% endpoints below zero. This replicates, on independent children, the infancy result that R05 found after scoring in the Berkeley Growth Study.

| Rule | MAE at 12 months (cm) |
|---|---:|
| M0 hold last value | 4.06 |
| M1 straight line | 2.13 |
| **M2 slowing, half-life 1 year (primary)** | **1.19** |
| M2 with half-life 3 months (secondary) | 2.51 |
| M9 self-estimated slowing (secondary) | 2.04 |

- M2 − M0: −2.87 cm [−3.14, −2.59]
- M2 − M1: −0.94 cm [−1.08, −0.79] (44% lower error than the line)
- Girls: M2 1.11 vs line 2.04; boys: M2 1.28 vs line 2.23.

**Secondary window 6, 9, 12 → 15 months (151 children):** M2 1.06, line 1.19, hold 3.54; M2 − M1 [−0.29, +0.03], so slowing still nominally best but not clear of the line once growth has slowed further.

**What it means.** The slowing rule works when growth slows on roughly the time scale its half-life assumes. A 1-year half-life fits infant length growth; a half-life equal to the 3-month spacing slowed far too fast and lost to the line. M9 (slowing estimated from each child's own three points) tied the line: three noisy points did not give a stable enough estimate of the slowdown.

**Caveats.** Human length, not neural growth. The hypothesis came from R05's after-the-fact subgroup, and the half-life was carried over from R05 unchanged; this round is the fresh test of it. Visits were taken as the measurement closest to each nominal age within ±1 month, actual ages used; 31 children without all four visits were excluded before any length was read.

**Method.** Protocol frozen and forecasts locked at commit 32ca8f1 before any length was read; lock read back from GitHub and source hash and inputs checked again at scoring. Bootstrap over children (10,000 draws, PCG64 seed 20261220).

Source: brokenstick R package (stefvanbuuren/brokenstick @ 008044f), `smocc_200`; SMOCC cohort, Herngreen et al. 1994, Ann Hum Biol 21:449–463.
