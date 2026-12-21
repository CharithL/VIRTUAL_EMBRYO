# R004B follow-up | Does recent motion help the right embryo?

**Exploratory development protocol, 20 December 2026.** This extension follows the [spatial study](../README.md) and the [earlier exchange proposal](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/a62a1bee3b3a1dce104a12d62738e5c1145f26e0/experiments/r004b_nuclear_motion/PROTOCOL.md#does-the-forecast-belong-to-this-embryo). It uses only the original 84 fitting movies. The 21 already scored movies remain outside fitting, matching and scoring here. Source hashes can be verified for all 105. No other cohort enters. M6 was prioritized after seeing the earlier scores, making this a follow-up on previously exposed material.

## Question and decision

Does the part of the M6 forecast attributable to prior positions work better on its own embryo than on a comparable embryo? Test **five-frame M6** first. Report two complementary errors in nominal µm, with negative differences favouring the full model.

1. Across all 84 movies compare full M6 with a retrained timing control retaining the current geometry, count, size, age, continuity, frame index and pace while masking earlier positions and displacements. Use the mean founder-centre distance in each movie, then average movies equally.
2. Within matched pairs compare own against swapped corrections relative to the timing control. Average Euclidean distance over common scored founders on each side, then the two sides equally, then pairs equally. Lock both assignments before any new scoring.

Require both directions before interpreting a pattern as a possible benefit of embryo-specific movement information. Report pair counts and fold directions. A positive swap penalty alone can arise from absent current offsets or from swapping a poor correction. Compare against the control itself on the same pairs. There is no prespecified useful margin or independent sampling unit. Report descriptive differences only. Preserve null and adverse outcomes.

## Design

- Use the three consecutive blocks of 28 in the previously hashed 84-movie fit list. Each block is held out together. Refit everything on the remaining 56. Each movie supplies training outcomes for two other folds. No movie supplies its own training targets. Do not tune or select a model with these results.
- Use the original landmark, four-interval horizon, scale, forecasters and training settings. The timing control is fitted from scratch with the same initialization. No names or mechanical estimates enter the neural predictors. Retrospective names link histories and define the diagnostic pose and matches. The endpoint is one point per original nucleus, the mean of one or two descendants. Halt on larger families, where an unweighted mean may differ from the proposed recursive centre. Flag missing branches, use a common mask and report coverage. Report split classifications separately.
- Secondary arms are compact M7 and nine-frame M6/M7. Five and nine frames span nominally five and ten minutes. Nine-frame M6 widens the input matrix for the extra tokens. Use the same seed (4004), 24-channel hidden layers, 24 epochs, and the original dual position and split loss. This does not implement the proposed five-seed graph transformer.
- Match only within held-out folds and equal starting counts. Pace is the observed number of frame intervals from 24 to 50 nuclei. Require a gap no larger than 0.25 times the training sample standard deviation. Maximize the number of disjoint movie pairs, minimize total absolute pace gap, and break ties deterministically. Retain common cutoff identities with training atlas support. Use fixed proper rotations from the named prefix to the same training template. No future alignment.
- Let P be the full forecast and B a reference forecast. Keep the recipient's B and add the donor's P minus B, rotating that vector through the common prefix axes. For each network report the timing control, direct known-name atlas and offset-preserving known-name atlas as references. Also exchange only the deviations around each movie's mean timing correction, preserving its own mean to control for common translation. Include persistence and the offset atlas against the direct atlas as checks of how much a swap effect can arise without observing motion. Compare unswapped predictions across the full roster and on the paired subset.
- **Independent exchange is unavailable.** The crosswalk for sessions, related specimens, mounting, and blinded prefix identities is missing. Distinct movies and the same release serve as exploratory proxies only. Neither independence nor uniform mount is assumed. Scores can reflect shared measurement errors, pose, retrospective tracking and drift. No biological mechanism or independent transfer follows.

## Replay

From the parent directory, with the same verified data and environment as [R004B](../README.md), use a fresh scratch directory. First check that the code is on GitHub, and that the regenerated source audit matches the committed audit. Use a single BLAS thread.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
python -m unittest -v
python -m exchange.run freeze "$work/input" "$work/exchange"
```

Keep exchange payloads private. For the initial run publish only the new exchange LOCK.json, verify its GitHub copy and compare bytes. For replay use the existing exchange lock from GitHub. Halt on a mismatch. Leave the parent study and its lock unchanged.

```bash
cmp exchange/LOCK.json "$work/exchange/LOCK.json" &&
python -m exchange.run score "$work/input" "$work/exchange" --remote exchange/LOCK.json
```

Keep all inputs, individual forecasts, poses and movement vectors outside Git. Publish only the hashes, coverage, aggregate and per-movie or per-pair errors. Retain all arms and unmatched counts. See results/README.md after scoring.
