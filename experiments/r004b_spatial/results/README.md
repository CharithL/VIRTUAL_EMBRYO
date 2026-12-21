# R004B spatial forecast results

**Development replay, 20 December 2026.** M7 reduced mean spatial error by **39.3%** against the direct identity atlas M3, winning on 21 of 21 movies. A small graph network (M6) and an atlas retaining part of the observed position offset (M3_shrink) both had lower mean error than M7. These controls leave open how much of the forecast comes from learning the motion of an individual embryo.

[Runnable protocol](../README.md) · [Prediction lock](../LOCK.json) · [Original design](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/a62a1bee3b3a1dce104a12d62738e5c1145f26e0/experiments/r004b_nuclear_motion) · [Per-movie scores](movies.csv) · [Coverage](coverage.csv)

## Five-minute spatial prediction

The study used 105 previously examined Wang/Xiao *C. elegans* control movies, with 84 for fitting and 21 held out by movie. At the first frame with at least 50 nuclei, the models predicted positions four frame intervals ahead. All 1,058 starting nuclei had resolved outcomes. The 21 complete target frames contained 1,071 nuclei after 13 splits. The snapshot identifier assigned 1,030 of 1,058 names correctly (97.4%).

The primary score is order-1 OSPA at a 10 nominal µm cap. It measures the average distance after optimal matching, with a penalty for extra or missing nuclei. Linked OSPA restricts matching to each starting nucleus and its descendants. Each movie has equal weight. Lower scores are better. The split column totals incorrect division decisions over the 21 movies.

| Model | OSPA 10 | Linked OSPA | Centroid error | Split errors |
| --- | ---: | ---: | ---: | ---: |
| M2_offset · supplied identities and retained offsets | 1.358 | 1.354 | 1.350 | 0 |
| M6 · neighbourhood graph | 1.369 | 1.360 | 1.355 | 0 |
| M3_shrink · inferred identities and partial offsets | 1.395 | 1.349 | 1.297 | 14 |
| M7 · temporal and spatial attention | 1.415 | 1.397 | 1.382 | 2 |
| M8 · learned correction to M5 | 1.450 | 1.429 | 1.411 | 4 |
| M3_offset · inferred identities and full offsets | 1.462 | 1.415 | 1.363 | 14 |
| M7_current · snapshot only | 1.571 | 1.511 | 1.452 | 13 |
| Ridge · history regression | 1.669 | 1.608 | 1.548 | 13 |
| M0 · persistence | 1.903 | 1.848 | 1.790 | 13 |
| M5 · packing and local flow | 1.935 | 1.878 | 1.820 | 13 |
| M2 · supplied identities | 2.256 | 2.271 | 2.272 | 0 |
| M3 · direct inferred atlas | 2.330 | 2.314 | 2.291 | 14 |
| M1 · constant velocity | 3.823 | 3.837 | 3.812 | 13 |

- **Primary comparison.** [M7 minus M3](contrast.json) averaged −0.915, ranging from −1.789 to −0.321 across movies. M3 also trailed persistence. Giving the atlas partial credit for each nucleus's current offset lowered its score from 2.330 to 1.395. M7 beat this stronger atlas on 9 of 21 movies.
- **History.** M7 improved on M7_current by 9.95% on average and won all 21 pairs. The snapshot model removes earlier positions, continuity, age and pace together. Their separate effects remain unresolved.
- **Division and metric sensitivity.** M6 identified all 13 splits without a false positive. M7 identified 11 without a false positive. The ordering of M7 and M3_shrink depends on the penalty for count errors. At caps 5, 10 and 15 their respective scores were 1.404 vs 1.337, 1.415 vs 1.395 and 1.424 vs 1.451. See [all metrics](spatial.csv).

## Separate M4 cycle forecast

For 74 eligible newborn nuclei in 21 movies, the fixed golden-ratio rule scored **0.786** standardized mean absolute error against **0.842** for the identity-specific mean, a 6.7% decrease. The fitted shared coefficient scored 0.783 and two free weights scored 0.789. The similar errors leave the choice of constant unresolved. Shared ancestral endpoints can contribute to the observed dependence. These predictions concern completed-cycle velocity. They do not enter the spatial ranking.

[Cycle means](cycles.csv) · [Paired movie scores](cycle_movies.csv) · [Fitted parameters](fit.json)

## What this run establishes

The [initial checkpoint](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/ce3c09b7e4e425d04d6b676cdf5a6bb14b55c9ed/experiments/r004b_spatial) contains the original audit and baselines. The [runnable revision](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/35f9d9a05a1abe711f477320e1ed107aafc7e82c/experiments/r004b_spatial) uses a compact single-head M7 with five position frames spanning four nominal 75-second intervals, plus prefix age and pace. The original design specified nine frames over ten minutes, a five-seed graph transformer and a branch-centre endpoint. This replay scored sets of descendants. All 105 controls have the nine consecutive input frame indices, but per-movie calibration and timestamps remain unverified.

No exchange of predicted deviations between embryos was locked or scored. The [exchange protocol](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/a62a1bee3b3a1dce104a12d62738e5c1145f26e0/experiments/r004b_nuclear_motion/PROTOCOL.md#does-the-forecast-belong-to-this-embryo) requires verified matching across independent groups before opening outcomes. Session, mounting and specimen links remain unresolved. A future evaluation should lock both assignments in advance and include timing-only history. These descriptive results cannot establish independent transfer, an embryo-specific mechanism or applicability to humans.

## Verification record

1. Verified the 135 pinned Git blobs and SHA-256 digests. The initial audit reproduced the file list and split. The runnable revision reproduced all four [audit files](../audit) byte for byte. Li and EmbAlign were audit-only. No reserved cohorts entered the study.
2. All six unit tests passed. Training used the committed implementations and pinned versions recorded in [fit.json](fit.json), with one BLAS thread. The regenerated lock matched the remote lock byte for byte before scoring. The forecast SHA-256 was `199952b67db17a38ed981b52978ad57ad8f35d4449244f8fa46948a57e7832a1`.
3. Recomputed each of 21 × 13 × 3 OSPA scores with a square cost matrix padded at the cap. All 819 values agreed within 1e−12. Checked every per-movie model roster and the aggregate spatial means. Only metrics and verification records are included here.
