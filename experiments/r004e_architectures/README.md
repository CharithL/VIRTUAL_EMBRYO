# CHARITH R004E | Seven autonomous predictors from 50 toward 350 nuclei

Development benchmark, 21 December 2026. The decision rules below precede execution. Use only the 84 previously studied Wang/Xiao C. elegans controls from [R004D](../r004d_drift/README.md). Keep the 21 other movies and all transfer cohorts out of fitting, calibration and evaluation. No new acquisition or treatment is tested.

## Comparison

Use the same three outer folds. In each, 42 recordings fit the models, 14 calibrate division probabilities and 28 supply evaluation prefixes. Start on the first frame with at least 50 nuclei, allow overshoot, and launch every model from nine frames of linked history. The 108 updates are 75 seconds apart (135 nominal minutes). Continue to the same final time even after a crossing. Supply no later observation, count, alignment, identity, birth, division time, stop time or externally assigned trajectory to a test predictor. Tracking annotations link anonymous histories and supply age, ancestry and training labels. Register the unlabeled launch cloud to the first fitting cloud to determine a fixed orientation. Discard assignments. No candidate looks up identities, division schedules, atlas coordinates or a named daughter tree. Geometry may still convey identity.

All candidates receive the same representation of position, past displacements, anonymous continuity, age, elapsed time, pace and count. Edges connect six nearest neighbours where used and are rebuilt from model positions at every step. All predict a displacement, unordered sister half-separation and a split logit. Map each split to two nuclei around the predicted centre, reset age and survival, keep masked parental history, and recompute the state. Integrate conditional survival to a median split threshold of 0.5. Retain and flag a trajectory frozen at the last valid frame on exceeding 640 nuclei. Reject nonfinite predictions.

| Key | Implementation |
| --- | --- |
| linear | Per-track linear autoregression on nine lags with state covariates, a linear separation head and logistic division head. |
| gru | Per-track gated recurrent unit trained through all nine inputs, with reset, update and candidate gates. |
| graph | Dynamic graph neural network. Project the concatenated nine-frame history, aggregate six neighbours, apply a residual decoder. |
| stgraph | Spatiotemporal graph network. Replace the flat projection with a shared GRU over each linked history before spatial message passing. |
| transformer | Two-head temporal attention from the latest token over nine time points, then two-head spatial attention over the current nucleus and six neighbours. Residual paths, layer normalization and a feed-forward sublayer. |
| mechanical | The same dynamic graph network learns a residual over a fixed motion prior combining damped velocity and short-range pair repulsion. These are heuristic constraints in nominal units. |
| world | Autoregressive graph state-space model. Propagate learned latent state and previous predicted motion, separation and split probability along parent links. Predict the next state with neighbour messages and train through four linked frames. Both daughters inherit memory. |

Recursive rollout is a shared evaluation mode. The seventh entry tests explicit persistent latent dynamics. During training it uses observed frame inputs and links, with recurrent feedback from its predictions and a fresh memory at each four-frame training block. During inference memory persists across all 108 steps. This does not test end-to-end 108-step gradient optimization. The graph arm reproduces the flat-history approach as a new fit. The GRUs are actual recurrent implementations. No claim to reproduce all hyperparameters of the earlier R004B design.

## Controlled budget and references

Fix seed 4005. Use all available fitting transitions, four epochs, identical four-frame blocks, order, loss and Adam schedule. Average the loss within each frame then within a block. Use squared centre error, sign-invariant squared half-separation loss on divisions, and logistic loss on splits. No architecture-specific hyperparameter search, checkpoint selection or test-time adjustment. Report actual parameter counts. The common capacity target for neural models is roughly 4,000 parameters, with a smaller linear baseline. Calibrate only a constant logit shift per candidate on the 14 calibration movies by matching total expected one-step splits to observed splits in supported training links. Limit its magnitude to two. No crossing targets are fitted.

Reuse the verified R004D forecasts of the atlas, the uncorrected hybrid, the autonomous position correction and the joint correction. These identity-assisted references used the same folds and starts, with different fitting procedures. Keep them outside the anonymous ranking. Verify their code, input, parameter and forecast commitments. Carry their scores through exactly the same scorer.

## Decision and reporting

Rank the seven by mean order-1 OSPA at fixed steps 81–100, averaging within recording then across 84 recordings equally. Match point sets with a 10 nominal µm distance cap and charge 10 per unmatched point, dividing by the larger count. Lower is better. Report fold means, paired wins, first 100 steps, count MAE, early error (steps 1–20), drift (late minus early), failures and crossings. At the observed first 100, 200, 300 and 350 crossings score all forecasts, including noncrossers. Also restrict matches to descendants of the same launch nucleus and report founder coverage. Timing MAE uses joint crossings only. Report hits out of 84 alongside it. Do not remove slow, failed or noncrossing forecasts. Do not choose the ranking metric by the outcome.

A descriptive leader in this benchmark need not lead for count, timing or lineage. Reused development movies, overlapping training folds, uncertain specimen links, retrospective tracking, nominal time/length calibration, one seed and fixed budgets preclude independent or definitive architecture claims. The outputs are discrete nuclear tracks, with no explicit death model. This is not a generalization test on unseen perturbations.

## Reproduce privately

Use the [original inputs and dependencies](../r004b_spatial/README.md) and a verified R004D freeze at the public lock. Keep original and derived tracks, weights, identifiers and scores private. Verify the remote implementation before testing. From this directory use fresh output paths.

```bash
export PYTHONPATH=../r004b_spatial:../r004c_rollout:../r004d_drift
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
python ../r004b_spatial/sources.py "$work/input" --out "$work/audit_e"
diff -r ../r004b_spatial/audit "$work/audit_e"
python -m unittest -v
python study_e.py freeze "$work/input" "$work/r004e" "$work/r004d"
```

Publish only the forecast and parameter hash lock, then fetch and verify its bytes before evaluation. Never overwrite an existing lock. Use the stored lock for reproduction.

```bash
cmp LOCK.json "$work/r004e/LOCK.json"
python study_e.py score "$work/input" "$work/r004e" "$work/r004d" --remote LOCK.json
python study_e.py replay "$work/input" "$work/r004e" "$work/r004d" --remote LOCK.json --out "$work/replay_e"
python check_e.py "$work/input" "$work/r004e" "$work/r004d" --remote LOCK.json
```

The tests include central finite differences for every trainable tensor, a loss-decreasing optimizer update, row permutation, anonymization, a synthetic daughter event, latent inheritance and a forced safety stop. The model widths in the order above are linear, 26, 24, 24, 20, 24 and 20. For the mechanical variant add 0.15 of the previous same-track displacement plus 0.10 of the mean outward overlap vector for six neighbours within 3 nominal µm, with zero contribution from more distant neighbours. The four learning rates are 0.002, 0.002, 0.001 and 0.0005, with coordinate-wise gradient clipping at ±1.
