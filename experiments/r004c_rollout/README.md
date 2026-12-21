# CHARITH R004C | Autonomously forecasting the 50 to 100 nucleus transition

Development protocol, 21 December 2026. This tests discrete-time trajectories in tracked C. elegans embryos. The system predicts nuclear positions and divisions. It has no explicit cell membranes, death, molecular states or growth in tissue volume. The data and design were previously explored.

## No update from the evaluation movie after launch

Use the same 84 Wang/Xiao control movies and three outer folds as [R004B](../r004b_spatial/hybrid/README.md), 56 training and 28 withheld per fold. Exclude the previous 21 movies from training, prediction and scoring. No other cohorts. Refit in each fold. The 84 are exposed development data. Neither acquisition independence nor blinded tracking has been established.

Start at the first frame with at least 50 nuclei. Accept overshoots. Keep the last nine frames of positions, available age, track continuity, current size and prefix pace (intervals from 24 to 50). A training template and a registration using only starting geometry determine the initial inferred identities and pose. Keep the original reference frame through scoring. Names in withheld prefixes link previous observations. Only the scorer can use later observed identities and counts. No target alignment, schedule, timestamp of the 100th nucleus, daughter size, state correction or stopping decision comes from the future.

Generate all 40 intervals of nominal 75 seconds (50 minutes) in every movie, including those that cross 100 earlier. On division replace one state with two, reset age and survival, inherit a masked parental history and preserve the original founder index. Rebuild neighbourhoods from predicted locations. No target count constraint. If the next update would exceed 320 nuclei, record the failure, freeze the last state for scoring and report the failure separately. Reject nonfinite states. Private forecast files store positions and each predicted nucleus's parent index, so the trajectory can be traced without a future label.

## Arms fixed before execution

- **Hybrid** is the primary rollout. Extend R004B to one native interval. Refit on 40 successive training transitions per movie. Combine atlas and graph forecasts with fixed equal weights, motivated by the previous simple blend. Average the proposed centre and conditional probability of binary division. Orient the two unordered daughter offsets consistently and average them. Renew each nucleus's survival probability by multiplying by one minus the predicted split probability. A lineage divides when this product first reaches 0.5 or below. This deterministic approximation represents a conditional median and is not a stochastic sample.
- **Atlas** uses only the stage-dependent training atlas. The initial inferred identities propagate by the training daughter tree. Per identity and age, estimate the conditional frequency of division, smoothing adjacent ages. For motion, average transitions close in elapsed time with separate estimates for division and persistence. Retain 92% of the current offset from the training position. An unrecognized identity uses training-wide age risk, persistent position and a pooled separation fallback. This baseline tests how far a learned timetable and spatial reference can go.
- **Graph** uses the R004B nine-frame M6 neighbourhood network alone, retrained for one-interval displacement, unordered sister half-separation and split probability. Use 12 epochs and the original optimizer, seed and width. Supply elapsed time in place of observed size after launch, plus spatial history, age, pace, count and continuity. Its output depends on the generated geometry and age. No lineage label enters its inputs.
- **Timing** repeats the hybrid with the graph network retrained without prior positions, retaining present geometry, age, continuity and pace. The same launch state and spatial atlas apply.
- **Repeated R004B** retrains the original five-minute hybrid including its four-way inner calibration. Apply the original landmark model at five-minute intervals on its own generated observations. Within each interval move linearly to the predicted centre and introduce predicted daughters at the last frame. Hold size fixed between divisions and multiply daughter diameter by 2^(-1/3) at birth. Use the same atlas fitted at 50, registering the generated state anew at each call. Intermediate positions are model-generated and are never interpolations of the evaluation truth. Interpret this arm primarily at multiples of five minutes.
- **Static** repeats the launch state. A separate count-only reference is the median training count at each elapsed step. No model gets that count as an input.

## Scoring after a verified GitHub commitment

The primary comparison is hybrid minus stage-dependent atlas OSPA at the first recorded frame with at least 100 nuclei, within 40 steps. Negative favours the hybrid. The scorer alone selects that frame. It includes predictions that never cross. Preserve overshoots on both sides. Report observed and predicted crossing coverage, count error at the observed crossing, signed and absolute first-passage time error for joint crossers, and the fraction within one interval. Report fixed-time errors over all available frames and the overall time average separately. Record censoring. No independent confidence claims.

Use order-1 OSPA with a 10 nominal µm cap and full penalty for count differences. Match within starting families separately to expose exchanges of identity. Track observed families only through complete binary transitions. Report coverage. At the observed crossing compare how many starting founders have divided, which ones, and how close their first split times were. Distinguish exact timing, within one interval and missing or extra splits. A good total count can hide different lineage histories. Use equal movie weighting for spatial and timing errors, and pooled counts for division events. Report all arms and fold results. The study is conditional on retrospective tracks and nominal calibration.

## Running

Use the pinned dependencies and the [original audit procedure](../r004b_spatial/README.md). Work from this directory with the original source files in a private directory. Verify the remote code before testing it. Require a fresh output directory and verify the source audit before forecasting.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
export PYTHONPATH=../r004b_spatial
python ../r004b_spatial/sources.py "$work/input" --out "$work/audit_c"
diff -r ../r004b_spatial/audit "$work/audit_c"
python -m unittest -v
python experiment.py freeze "$work/input" "$work/r004c"
```

For a new study publish only the lock, then independently fetch it back before scoring. For replay use the existing remote lock. Never overwrite an existing lock. All per-movie files, records, identifiers and predictions remain private.

```bash
cmp LOCK.json "$work/r004c/LOCK.json" &&
python experiment.py score "$work/input" "$work/r004c" --remote LOCK.json
```
