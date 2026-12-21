# R004B | Adding learned motion to an adjusted spatial atlas

Exploratory follow-up, 20 December 2026. Does the combined forecast improve on the strongest atlas from the [exchange experiment](../exchange/README.md) at the same nominal five-minute horizon? We selected this question using earlier development results. No independent confirmation is possible on this material.

## Registered comparison

Use only the original 84 development fitting movies. Exclude the previous 21 evaluation movies from all model fitting, adjustment and scoring. Keep the previous three blocks of 28 intact. Rebuild the atlas, registration and nine-frame M6 graph networks on each outer training set of 56. No observed future division, pose or endpoint is a predictor. The nine frames cover a nominal ten minutes at the first crossing of 50 nuclei. Predict four intervals ahead.

For each starting nucleus use three vectors in its movie's physical frame.

- A is the adjusted atlas M3_shrink. It infers current identity from the snapshot and retains a learned fraction of the offset from the usual starting position.
- T is the nine-frame graph network retrained with earlier positions masked, keeping current geometry, age, size, track continuity and pace.
- G is the full nine-frame M6 network. Both graph models use the previous seed, training budget and inputs.

**Primary hybrid H = A + a(T - A) + b(G - T).** The first term after A calibrates the forecast using the timing and geometry network. The second adds the movement correction. G and T are trained separately, so their difference also reflects changes in fitted weights. Fit a and b in [0,1] by minimizing mean movie-weighted Euclidean distance, with a small numerical smoothing constant. Do not use the held-out 28 to select weights. Within each set of 56 generate all training predictions by holding out four successive blocks of 14, refitting the base models on the other 42. Use one pair of coefficients for every nucleus in an outer fold.

The primary difference is H minus A in mean distance to the future centre of the starting nucleus or midpoint of its two daughters, in nominal micrometres. Average nuclei within a movie, then average movies equally. Negative favours H. Use resolved outcomes common to every arm. Reject families larger than two for this endpoint. Report each fold, movie wins, coverage and mean losses on divided and intact founders. No significance threshold or biological margin is assumed.

## Diagnostics specified before running

1. Compare H with G and a timing-only hybrid that refits a with b fixed to zero. Compare with a plain 50/50 average of A and G, and an optimized convex blend with a = b. Check the contribution of motion on top of simple averaging.
2. Fit a separate vector ridge correction directly to out-of-fold atlas errors. Use own same-track displacement over 1, 2, 4 and 8 intervals and the six neighbours' mean displacement at those lags. Unknown or pre-birth displacements are zero. Fit shared, rotation-equivariant scalar weights with equal movie weights, no intercept and a fixed penalty of 0.01 on the sum of squared coefficients in the mean squared error objective. This is a secondary alternative.
3. Repeat the preceding 34-pair diagnostic using only the held-out prefixes for matching. Keep each recipient's A + a(T - A) and exchange only b(G - T) for matching identities, using the named prefix pose to rotate the donor correction. Match on starting count, pace and training-supported identities under the previous rules. Both sides of a pair have the same fitted weights. Score the identical resolved rows on both sides. Report mean error per pair and across pairs. This diagnostic uses retrospective names, while H infers identities.
4. For the separate point-set score, retain the graph model's predicted split and daughter half-separation and recenter its set on each corrected centre. The timing-only hybrid uses T's decoder. Include the unmodified atlas, plus an atlas centre with G's decoder to isolate centre shifts. Report OSPA at cap 10, founder-linked OSPA and division errors. The hybrid does not independently relearn division. Report all arms even when they lose.

All sessions and specimen relationships remain unresolved. The three training sets overlap. Results are descriptive, cannot isolate tracking or calibration effects, and cannot establish a biological mechanism.

## Replay

Use the original [source audit](../README.md), pinned versions and committed split. From the parent r004b_spatial directory, after verifying the branch and all source digests, run

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m unittest -v
python -m hybrid.run freeze "$work/input" "$work/hybrid"
```

Use a fresh private directory. Publish only the new hash commitment before scoring. Fetch it back from GitHub. For a replay use the published hybrid lock. Keep the original and exchange locks unchanged. Require byte equality.

```bash
cmp hybrid/LOCK.json "$work/hybrid/LOCK.json" &&
python -m hybrid.run score "$work/input" "$work/hybrid" --remote hybrid/LOCK.json
```

Keep scores, identities, source data, individual forecasts and assignments private. The code and public commitment suffice to reproduce the primary analysis from the pinned data. Repeating a development experiment does not add independent observations.
