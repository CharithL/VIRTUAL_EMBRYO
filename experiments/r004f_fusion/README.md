# CHARITH R004F | Can GRU motion and graph division risk improve the atlas?

Exploratory protocol, 21 December 2026. Compare one combined predictor with a replayed atlas on the same 84 Wang/Xiao C. elegans control movies. This is a continuation of [R004D](../r004d_drift/README.md) and [R004E](../r004e_architectures/README.md), whose development results motivated this comparison. No new biology, acquisition groups or perturbations are tested.

## One shared simulated state

Reuse the locked, fold-specific R004D stage-aware atlas and the R004E per-track GRU and dynamic graph network. The three components were fitted on the same 42 movies in each fold. Keep their learned parameters, including the R004E graph logit shift, fixed. The 14 R004E calibration movies in each fold supply the blend selection. The same 28 movies as before are withheld for evaluation in that fold. The previous 21 controls and all external cohorts stay outside this comparison.

Launch from nine linked frames through the first observation of at least 50 nuclei. Keep both the atlas pose and the R004E network orientation fixed from the prefix. Use the same evolving positions, histories and ages for all three predictors. Each network uses its own previously registered coordinate convention. Rotate predicted displacements back to the movie frame before mixing. No averaging of finished trajectories. No future count, timing, pose, identity, split, position or termination condition is supplied to a held-out rollout. The atlas infers starting identities, then uses its training daughter map. The combined model is identity-assisted.

Let a be the weight of GRU movement and b the weight of GNN division probability. At every nominal 75-second interval:

1. Compute the atlas age-specific division risk and the calibrated graph risk on the simulated neighbourhoods. Use (1 − b) times the atlas risk plus b times the graph risk. Multiply the accumulated survival by one minus this mixture, and divide at or below 0.5 survival.
2. Given this split decision, mix the atlas centre displacement and GRU displacement with weights (1 − a) and a. Use the atlas for the unordered sister offset and daughter identities. Do not use GRU division or GNN movement outputs.
3. Replace splitting parents with two daughters, reset age and survival and inherit masked parent histories. Rebuild neighbours from the next simulated state. Run 108 steps (135 nominal minutes), including after predicted crossings. Keep the prior ceiling of 640, flag and freeze at the last state on a breach, and reject nonfinite values. There is no explicit death mechanism.

## Selection and controls

Evaluate all 25 combinations of a in {0, 0.05, 0.15, 0.35, 0.50} and b in {0, 0.10, 0.30, 0.50, 1.00} on calibration movies only. Minimize the mean of 14 autonomous late OSPA scores for each fold. Resolve ties by smaller total neural weight, then smaller a, then smaller b. Do not choose by held-out results.

| Arm | Rule |
| --- | --- |
| fusion | Primary, best calibration score with both weights positive |
| atlas | Primary comparator, a = b = 0, recomputed and checked against the earlier lock |
| no_gru | Keep fusion b, set a to zero |
| no_gnn | Keep fusion a, set b to zero |
| best_gru | Tune positive a with b = 0 |
| best_gnn | Tune positive b with a = 0 |
| free | Allow all grid points, including atlas alone |
| equal | Fixed a = b = 0.50 |
| gru, graph, joint | Locked references from R004E, including the earlier R004D joint correction |

Report duplicated configurations as such. Reuse the same trajectory when two choices coincide. The unrestricted selector can reject either correction. It is a diagnostic. The primary test always uses both. All arms are scored on the same cases. The three reference forecasts come from the earlier commitment and are replayed from parameters in the truncated-input check.

## Pre-specified decision

The primary difference is fusion minus atlas in late OSPA, averaged over steps 81–100 within each movie, then equally over 84 movies. Lower is better. Describe a lower overall mean as an aggregate improvement and require lower means in each of the three folds for a consistent improvement. Report paired wins, ties, losses and fold results. Attribute a gain to the need for both components only if the fusion also improves on each matched removal and each separately tuned component. Do not replace the primary test with the best secondary result.

Use the R004D order-1 OSPA scorer, capped at 10 nominal µm with a full-cap charge for unmatched nuclei. Report early (steps 1–20) and late loss, drift, count errors, assignment and count components, failure flags and time curves. Report spatial scores, founder-linked scores and count errors at the first observed crossings of 100, 200, 300 and 350. Keep all predicted noncrossers in those comparisons. Crossing-time error is conditional on both crossing by step 108. Report individual starting nuclei's first division through step 100 using pooled exact, within-one-step, missed and extra events and absolute timing error on jointly observed events. Use only fully traced starting families. A correct total count need not imply correct divisions.

Previously examined movies, overlapping fitting and calibration subsets, unresolved acquisition relationships, curated tracks and nominal calibration limit the result to descriptive development evidence. No independent significance, causal mechanism, generalization or human extrapolation is established.

## Reproduction

Use the [pinned source audit](../r004b_spatial/README.md) and the verified R004D and R004E private runs. Leave both parent commitments unchanged. All predictions, parameters, calibration data, movie scores and identifiers are private. Work from this directory. Verify each code revision on GitHub before testing and use fresh paths for outputs.

```bash
export PYTHONPATH=../r004b_spatial:../r004c_rollout:../r004d_drift:../r004e_architectures
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
python ../r004b_spatial/sources.py "$work/input" --out "$work/audit_f"
diff -r ../r004b_spatial/audit "$work/audit_f"
python -m unittest -v
python study_f.py freeze "$work/input" "$work/r004f" "$work/r004d" "$work/r004e"
```

Commit only the hash lock before accessing held-out outcomes. Fetch the GitHub copy and verify it byte for byte. A reproduction uses the existing lock.

```bash
cmp LOCK.json "$work/r004f/LOCK.json"
python study_f.py score "$work/input" "$work/r004f" "$work/r004d" "$work/r004e" --remote LOCK.json
python study_f.py replay "$work/input" "$work/r004f" "$work/r004d" "$work/r004e" --remote LOCK.json --out "$work/replay_f"
python check_f.py "$work/input" "$work/r004f" "$work/r004d" "$work/r004e" --remote LOCK.json
```
