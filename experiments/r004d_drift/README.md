# CHARITH R004D | Can training on autonomous errors reduce drift toward 350 nuclei?

Exploratory development protocol, 21 December 2026. The [coverage audit](COVERAGE.md) was committed before checking availability. All 84 development movies reach 350 nuclei between 90 and 107 intervals after launch. Each covers at least 102 intervals. This sets a common simulation horizon of 108 steps (nominal 135 minutes) and a complete late scoring window of steps 81 through 100. No test movie's end time or future count controls its simulation.

## Design

Keep the [R004C](../r004c_rollout/README.md) launch definition and three 28-movie outer folds. Within each outer training list hold out the last 14 movies for learning error corrections and use the first 42 to fit the base. Thus all 28 test movies are unseen by both levels in that fold. All arms use the identical base fit and start from the same prefix. Exclude the earlier 21 and all reserved cohorts. No selection on final count. This comparison does not use R004C scores as its baseline.

Start from the first observation with at least 50 nuclei. Use nine position frames, observed prefix age and pace, and the frozen geometric pose from a training template. Prediction gets only launch states. Recalculate all positions, neighbourhoods, ages, cumulative survival and predicted daughter states recursively. No future observed identity, position, division, birth, horizon or update is supplied to a test rollout. Refit the R004C atlas and nine-frame M6 network over all available training transitions up to 108. Use 12 epochs, seed 4004, and the R004C split and daughter rules. Use sparse adjacency and compact training tokens. Set the numerical safety ceiling to 640, well above 350. Record failures, hold the last frame after a breach, include them in comparisons and reject nonfinite states. No explicit death model.

## Learning from errors

For each of the 14 correction movies, first simulate the base from the prefix, without observation updates. The resulting errors are training targets. Match predicted identities to observed identities only for this loss, excluding ambiguous duplicate keys and unsupported or absent identities. Predicted identities come from snapshot registration and the inherited training daughter tree. Separately build one-step predictions on the same movies, restoring the actual state before each step. This comparator has the same number of calibration movies, feature definitions, optimizer and gain. Only the one-step training control sees restored states. Every evaluation is autonomous.

The position model fits a regularized vector regression of measured minus forecast position on the generated state's deviation from the training atlas, displacement, relative position, local spacing and neighbour motion. Coefficients are shared across axes. Fit global coefficients and four 27-step groups, weighting each movie-step equally within each fit. Shrink each group halfway to the global coefficients. Ridge penalty 0.1 on the mean squared vector loss. Feed 20% of the estimated residual back into each transition, capped at 0.5 nominal µm per nucleus. Recompute the graph on the new positions at the next step. Neither cohort counts nor individual endpoint positions are imposed.

- **base** is the uncorrected 50/50 one-frame hybrid.
- **rollout** adds the position correction trained on autonomous errors. This is the primary arm.
- **teacher** adds the position correction trained on single-step errors from restored states.
- **joint** also adjusts division risk using training rollout count errors. Learn a signed relative count bias for each elapsed step on the 14 calibration movies, smooth with a five-frame triangular window, and multiply cumulative hazard increments by exp(5 times that bias), limiting the log multiplier to ±0.5. This secondary test has no target-count clamp.
- **atlas** uses the stage-aware atlas alone, including its own division risk.

## Decision before scoring

Use the paired change in spatial error from early (steps 1–20) to late (81–100). Compute means within movie then average 84 movies equally. The primary difference is rollout minus base in that change. Negative favours learning. Require lower absolute late error as well to rule out apparent gains from worsening the beginning. Apply the same two checks versus teacher to assess the value of autonomous training specifically. Report paired wins, each fold and all adverse results. Use OSPA order 1, cap 10 nominal µm, including surplus penalties. Separately report count MAE, linked errors for fully traceable starting families, full coverage, and comparisons at observed crossings of 100, 200, 300 and 350. Keep predicted noncrossers in the spatial comparison. Timing MAE is conditional on joint crossings through 108 steps. Mark missing observations as unscored. Score the model at a fixed time after launch regardless of when it reached 350.

No cells or frames are independent replicates. The same exposed cohort, overlapping training sets, unverified session links, nominal calibration and retrospective tracking support descriptive results only. This is a discrete nuclear forecast. It does not model continuous biochemistry or whole-embryo mechanisms.

## Run and verify

Use the pinned [sources and Python environment](../r004b_spatial/README.md). From this directory, after verifying the remote implementation, use a fresh private output location.

```bash
export PYTHONPATH=../r004b_spatial:../r004c_rollout
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python ../r004b_spatial/sources.py "$work/input" --out "$work/audit_d"
diff -r ../r004b_spatial/audit "$work/audit_d"
python reach.py "$work/input"
python -m unittest -v
python study_d.py freeze "$work/input" "$work/r004d"
```

Commit only the public hash lock before scoring. Verify the fetched GitHub file byte for byte. Replays use the existing lock. Keep all training data, model parameters, predictions and per-movie scores private.

```bash
cmp LOCK.json "$work/r004d/LOCK.json" &&
python study_d.py score "$work/input" "$work/r004d" --remote LOCK.json
```

For a separate prefix-only check, use the replay action with a new directory. It reconstructs predictions from the saved fold parameters, passing only cutoff states to prediction, and verifies every forecast file against the lock before success.

```bash
python study_d.py replay "$work/input" "$work/r004d" --remote LOCK.json --out "$work/r004d_replay"
```

The replay workers receive physically truncated text files. Compare the regenerated NPZ bytes against every signed-off forecast bundle. The lock attests to the forecasts before evaluation, not to independent validation. The correction is a single round of residual fitting with frozen base weights. Calibration uses tracked labels for loss and restored-state training, including observed identifiers when restoring. Position corrections can affect later division decisions through the recurrent graph features.
