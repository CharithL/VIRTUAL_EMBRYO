# CHARITH R004G | A ten-seed long-horizon check on the other 21 recordings

21 December 2026. Pre-specified before training or scoring. This follows the [independent R004E review](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/7ec042765f5427ff758635d17118fc2b1a9b1704/experiments/claude_duet_r004e_review) and [R004F comparison](../r004f_fusion/README.md). R004B already evaluated five-minute motion and cycle outcomes on the 21 movies. They were excluded from R004C–F. Use them once as a separate long-horizon test, never describe them as an untouched or independent biological cohort. No changes based on their outcomes.

## Question and sample

Does the GRU still lead the seven anonymous implementations after doubling training and changing the evaluation movies? Does the R004F combination improve on the atlas across training seeds? Retain the [original hash split](../r004b_spatial/audit/split.json). Use the first 63 of the 84 development movies for fitting and the last 21 for calibrating division logits. This preserves the 3:1 fitting to calibration ratio. The separate 21 earlier R004B evaluation movies receive no fitting, calibration, tuning, early stopping, or model selection. Preserve every recording regardless of final count. Report missing follow-up explicitly.

## Models and fixed budget

- Fit all seven [R004E](../r004e_architectures/README.md) architectures with seeds 4005–4014, using both seed-specific initialization and block ordering. Use eight epochs at rates 0.002, 0.002, 0.001, 0.0005 for two epochs each, matching the reviewer's longer schedule. Same four-frame training blocks and one-step shift calibration as R004E. No extra hyperparameter search or ensemble selection. This equalizes training budget and does not guarantee convergence.
- Refit the stage-aware atlas on the 63 fitting movies. No held-out names supplied at inference. Compare two [R004F](../r004f_fusion/README.md) rules at each seed against this deterministic atlas. The full combination uses fixed GRU motion weight 0.05 and dynamic GNN risk weight 0.10. Its matched ablation uses zero GRU and GNN risk weight 0.10. These were the development choices in all folds. Do not retune. The atlas provides the rest of each contribution and daughter separation.
- Two deterministic checks are an unchanged launch cloud and synchronous doubling every median number of steps from launch to double the launch count in fitting movies. The latter extrapolates each observed last displacement with constant velocity inherited by descendants, using a fixed one nominal µm half-separation along cycling coordinate axes. No count feedback. Both are deliberately simple.
- Launch at the first observation of at least 50 nuclei using nine linked frames. Pass physically truncated copies to forecast workers. Continue for 108 steps of 75 seconds using the simulated states only. No target-count stopping, future observation, re-registration, observed death, future timing or division schedule. Keep the R004E 640-nucleus numerical guard and charge for failures. Publish hashes of all predictions and fitted parameters, never the source tracks, weights, IDs, forecasts or individual results. Fetch the commitment and verify it before opening the long-horizon outcomes for scoring.

## Outcomes fixed in advance

The headline measure is order-1 OSPA over steps 81–100, using Euclidean cost capped at 10 nominal µm and a cost of 10 per surplus nucleus, divided by the larger count. Average the 20 scores per movie, then equally over eligible movies, then equally over the ten seeds. Retain records with incomplete windows for all supported secondary outcomes. Report the mean, sample SD and range across seeds, number of first places, and the advantage over each alternative. All seed means and paired differences refer to the same movies. First compare the GRU with the six other anonymous models. Call the lead stable in this test only if it has the lowest seed mean and leads on at least eight seeds. Avoid ranking the remainder as a fixed ordering. Separately compare the two identity-assisted blends with the atlas, reporting differences and movie wins averaged over seeds. Require mean improvement and lower error on at least eight seeds to call a consistent gain. Compare full versus reduced before attributing a gain to GRU motion.

Report capped distance per matched pair (sum of assigned costs divided by smaller count), assignment contribution to OSPA (same sum divided by larger count), normalized count penalty, absolute and signed count error, and score at the observed 350 crossing. Report founder-linked error there, predicted crossing counts out of all 21, conditional timing error when both cross and first 100-step mean. Count the number of actual recordings reaching 350 in the window. Report count at the last simulated step separately from observed outcomes. Do not select on crossing. Matching is exchangeable, so a small matched distance alone cannot establish correct lineage or compensate for missing nuclei.

Seeds are optimization repetitions. Different seeds and different nuclei do not supply independent embryos. These movies share a collection and possibly acquisition sessions. Prior outcomes were explored. No independent-session inference, significance claim, proof of biological causation or transfer to new perturbations.

## Run privately

Use the pinned R004B sources, numerical environment and verified audit. Work from this directory. Verify the GitHub revision before running each stage, including fixes. Train first. Implementation of the separate forecasting and scoring stage may be published while fits run. Verify that code before any evaluation predictions. Use a fresh work directory.

```bash
export PYTHONPATH=../r004b_spatial:../r004c_rollout:../r004d_drift:../r004e_architectures:../r004f_fusion
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
python ../r004b_spatial/sources.py "$work/input" --out "$work/audit_g"
diff -r ../r004b_spatial/audit "$work/audit_g"
python -m unittest -v test_fit_g
python fit_g.py "$work/input" "$work/r004g"
python -m unittest -v test_study_g
python study_g.py freeze "$work/input" "$work/r004g"
```

After separate verification of the remote LOCK.json, run the prefix-only replay and the single scoring pass. When reproducing, use the existing lock.

```bash
cmp LOCK.json "$work/r004g/LOCK.json"
python study_g.py replay "$work/input" "$work/r004g" --remote LOCK.json
python study_g.py score "$work/input" "$work/r004g" --remote LOCK.json
```
