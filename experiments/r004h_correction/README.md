# CHARITH R004H | Learning from accumulated errors

21 December 2026. Exploratory comparison registered before fitting. Continue the R004E per-nucleus GRU and dynamic graph network using real C. elegans control movies. No new architecture. Ask whether training on each model's own simulated states reduces late forecast error, compared with the same extra training on recorded states. Test autonomous count calibration separately.

## Data and base fit

Use the original R004B split and R004E three rotations of the 84 Wang/Xiao development movies. Within each fold, 42 fit, 14 calibrate, and 28 supply launch prefixes and subsequent outcomes for scoring only. A movie appears as a scored case in one fold. No R004G evaluation movie is used for training, calibration, or scoring. Their file digests remain in the integrity check. Earlier work explored the development movies. These are correlated development comparisons with unresolved acquisition links.

Fit GRU and dynamic GNN from scratch for eight epochs using R004G's optimizer, block order and rates. Repeat for seeds 4005–4014. Use the original per-network shift fitted on one-step division counts. Fit a stage-aware atlas on the 42 fitting movies separately for context. No named cell identity is an input to either network.

## Corrective training

Start both continuations from the same eight-epoch fit. Freeze the hidden representation and sister offsets. Train the existing centre displacement and division columns of the output matrix and bias with a fresh Adam optimizer at 0.0005. Use one extra pass through the same fitting movies, in identical shuffled windows of up to 12 transitions, one update per window. The order is seeded with the training seed plus 10000. Retain the final short window. Compare observed-state training with a self-generated trajectory for every window. Neither continuation is selected by evaluation scores.

Each simulated training window starts at a recorded state with nine linked frames. Set conditional survival to one there. For each transition predict motion and split risk, trigger division at accumulated survival at most one half, place daughters and update ages, histories, counts and neighbours using only these predictions. Keep model weights fixed until the window ends. Supervise these simulated inputs with observed descendants of the same window-start nucleus. Training uses recorded links only to construct labels. Aim for the corresponding observed centre movement plus one quarter of the accumulated position discrepancy, limiting this added vector to 0.5 nominal µm per step. Pair two daughters by minimum total distance when both sides have two. When their numbers differ, supervise a common family shift, preserving existing separation. Use the observed split label at the first division, a soft 0.25 catch-up target on subsequent steps of a delayed division and zero for premature daughters. Exclude unresolved families or those with more than two members from window targets. The control uses one-step movement and division labels on recorded states. This is supervised correction on simulated inputs with detached predictions, without gradient through discrete branching.

## Division calibration and comparisons

After each continuation recompute the standard one-step logit shift. On the 14 calibration movies also try fixed offsets of 0, −0.15, +0.15, −0.30, +0.30 around that shift. Minimize mean absolute count error across the first 100 autonomous steps, weighted equally by movie, resolving ties in listed order. Never calibrate on outcomes from the scoring fold.

| Variant | Motion | Division | Calibration |
| --- | --- | --- | --- |
| base | Original | Original | One step |
| observed | Observed | Observed | One step |
| control | Observed | Observed | Autonomous |
| self | Simulated | Simulated | One step |
| move | Simulated | Observed | Control shift |
| split | Observed | Simulated | Joint shift |
| joint | Simulated | Simulated | Autonomous |

Mixed arms swap only the specified output columns and use the shift of the division donor. No retuning. Score the same trajectories when choices coincide. The atlas is deterministic and is never counted as ten repeats.

## Forecast and decision

Start at the first observation of at least 50 nuclei using launch-truncated copies. Forecast 108 nominal 75-second intervals with no future positions, counts, division instructions, registration, forced crossing or observed deaths. Keep the 640 guard, scoring the last valid state thereafter. Publish only a SHA-256 digest of the private manifest before opening scoring outcomes. Verify it on GitHub, then require byte-identical replay on fresh truncated copies before scoring. Keep individual results, weights, trajectories and recording identifiers off GitHub.

Primary contrast separately for each network is joint minus control in mean order-1 OSPA over steps 81–100. Cap distances and unmatched costs at 10 nominal µm, divide by the larger count. Average first over frames, then movies, then seeds. Report first 20 steps, late minus early drift, matched cost per pair, count penalty, signed and absolute count errors, timing and founder-linked scores at the first observed crossing of 350. Retain noncrossers. Time errors are conditional on joint crossings. Assess first division times of traceable starting families separately. Compare joint against base, self against observed, autonomous against one-step calibration and both head swaps against control. No multiple-comparison significance claims.

Call a gain consistent for a network only if mean late error decreases, at least eight seeds improve and all three fold means improve. Report movie wins after seed averaging. Only describe reduced drift if late error also falls and late minus early error falls. Check movement and division separately before attributing a benefit to both. No re-tuning after evaluating this run. Generalization to independent batches remains unknown.

## Reproduction

From this directory, set work to a private absolute workspace containing the pinned R004B input folder. Publish and verify each stage's code before running that stage. Further instructions for correction and scoring accompany those implementations.

```bash
export PYTHONPATH=../r004b_spatial:../r004c_rollout:../r004d_drift:../r004e_architectures:../r004f_fusion:../r004g_seeds
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
python -m unittest -v test_base_h
python base_h.py "$work/input" "$work/r004h"
```
