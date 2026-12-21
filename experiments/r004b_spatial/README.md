# CHARITH R004B | Can observed motion beat a spatial identity atlas?

Development protocol, 20 December 2026. Scope is nuclear motion in tracked C. elegans embryos. This is a development study. No independent confirmation, mechanistic inference or human extrapolation is authorized by these data.

## Protocol before testing

* Use the 105 previously exposed Wang/Xiao controls only. Sort movie IDs by SHA-256 of `R004B|` plus the ID, fit on the first 84 and evaluate on the remaining 21. All windows, sisters and derived records stay with each movie. No tuning on the 21. Session, plate, maternal and batch links are unresolved, so no independent-session intervals or significance claims. Before confirmation, obtain a specimen crosswalk, group all shared acquisitions, fix a meaningful margin from independent annotation repeatability and plan precision using independent groups.
* At the first frame with at least 50 nuclei predict the set four intervals later, nominally 5 min. Use exact frames, no interpolation. Control X,Y divided by 4.5, Z unchanged, nominal µm from the authors' Z factor and 1 µm plane spacing. Verify movie-level calibration and missing timestamps before physical claims. Derive pose and pace from the prefix and training movies alone. Freeze the origin, axes and scales. Never register to the target. Curated tracks are retrospective, so this is conditional on tracking quality.
* Each visible founder produces a set. Follow every observed binary division to the horizon. Treat unlinked loss, gaps or extra branches as unresolved. Record coverage and exclude incomplete clouds from the primary metric. No hatching or final-stage filter. Keep cell death, arrest and missing tracking indistinguishable where the file has no event label. Never condition the forecast on the observed future division schedule.
* Primary descriptive contrast is M7 minus M3 in equally movie-weighted order-1 OSPA with a fixed 10 nominal µm cap (development choice, approximately a local neighborhood). Match by minimum total clipped distance with a full-cap charge per surplus point and divide by larger cardinality. Negative favors M7. Also report founder-linked OSPA, centroid error, count error, identity probe and individual movie losses. A geometry win alone does not show lineage correctness. Report sensitivity at 5 and 15. For later independent validation bootstrap whole sessions with embryo weighting. Require an upper interval bound below minus the prespecified margin for meaningful gain, lower above the margin for harm, both bounds inside for equivalence, otherwise inconclusive.
* M0 persistence, M1 constant velocity, M2 named training atlas (oracle) plus retained offsets, M3 snapshot-inferred identity plus atlas. Use a compact EmbAlign-inspired multistart rigid registration, Sinkhorn and one-to-one assignment, not the released trained model. Compare direct atlas, offset retention and fit-only shrinkage. Estimate pace from 24 to 50 and age from past observations. M5 is a passive packing and local flow heuristic. M6 is a neighborhood graph network. M7 is a temporal then spatial attention model using anonymous histories with a current-state ablation. M8 learns a residual on M5. Compare with history regression. No learned model receives names, a future clock or Wang coefficients. Include founder-linked errors because a point-set match may exchange identities.
* M4 is a separate birth-time task for newly born nuclei at the landmark with two completed ancestral velocities. From a mother's last predivision observation to the daughter's last predivision observation divide displacement by elapsed time. For the daughter, the end and duration are outcomes only. Standardize per identity and coordinate using fit data only. Predict minus φ² times the mother's standardized velocity minus φ³ times the grandmother's, φ=(√5−1)/2. Compare zero, fitted shared coefficient and two free weights using paired standardized MAE. No full-movie alignment or retrospective time scaling. This is a prospective adaptation, not exact paper replication. The law alone supplies no five-minute position. Shared endpoints can induce negative correlation.
* Verify GitHub code before tests, including fixes. Audit sources first. Publish and verify a hash commitment to all predictions and input/split manifests before scoring. Never publish raw or transformed third-party tracks. Preserve negative results.

## Sources and exclusions

[Wang et al.](https://github.com/Jianguo-Wang/canalizationENV/tree/03e73e0a9eca20261e37a1126a4d90c309e196a0), [preprint](https://doi.org/10.65215/ltspreprints.2026.04.04.000174), [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). See raw-1 for control Z × 4.5, Methods lines 630–632 for timing and spacing, Mechanism-11 lines 249–271 for the law. [Xiao et al.](https://ngdc.cncb.ac.cn/omix/release/OMIX709) is upstream, never an additional replication. Exclude environmental and RNAi series (120/2,075 stored versus 111/1,823 analyzed) until mapping, calibration and exclusions are verified.

[Li candidates](https://github.com/paulvill/cell_lineage/tree/f3e2a244d2e5641a32044cb5f3907be404805970) and [EmbAlign](https://github.com/mtran3357/EmbAlign/tree/486eb71936ca0f71fb53796d842ff10fb1d39720) are audit only. No pooling, forecasting or target scoring. Check raw hashes, duplicate tracks, movie labels, dimensions, gaps and units. No supplied canonical time or aligned XYZ. Do not count mirrors twice. Li to S-BIAD169 identity and original acquisition keys unresolved. Leave EPIC and reserved Zenodo cohorts untouched.

## Reproduce or resume in a new session

Work on branch `r004b-spatial`, under `experiments/r004b_spatial`. Always push new code and verify the remote branch SHA before testing that revision. Never force-push. Original data are not in this repository. Python 3.11+ with the pinned dependencies and Git suffice. No GPU, Torch or external weights are needed. From this directory, with a fresh scratch directory:

```bash
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
work=$(mktemp -d)
for repo in Jianguo-Wang/canalizationENV paulvill/cell_lineage mtran3357/EmbAlign
do
  git clone --filter=blob:none --no-checkout "https://github.com/$repo.git" "$work/${repo##*/}"
done
python sources.py "$work/input" --clones "$work" --out "$work/audit"
diff -r audit "$work/audit"
python -m unittest -v
python study.py freeze "$work/input" --private "$work/private" --lock "$work/LOCK.json"
```

If Git clones are unavailable, use GitHub file reads at the exact revisions in sources.py. Put each raw blob in input/GROUP/BASENAME with a sibling BASENAME.gitid containing the blob SHA. Run sources.py without --clones. Do not normalize newlines. Verify all 135 SHA-256 digests against audit/files.csv. Skip any model run if the audit differs until the cause is explained. Large EmbAlign CSV reads can be paginated by line and rejoined with LF.

The freeze command trains on 84 movies. It emits a private forecast file and public hash commitment. For the first run, add only LOCK.json to this directory, commit, push and fetch it back. For replay use the existing remote lock. Never overwrite a prior lock. For an exact replay the hashes must match, including code and dependency versions. A different runtime can change floating-point output. Preserve it as a new run with a new commitment if needed.

```bash
git fetch origin r004b-spatial
git show origin/r004b-spatial:experiments/r004b_spatial/LOCK.json > "$work/remote.json"
cmp "$work/remote.json" "$work/LOCK.json" || exit 1
python study.py score "$work/input" --private "$work/private" --lock "$work/LOCK.json" \
  --verified-sha256 "$(sha256sum "$work/remote.json" | cut -d' ' -f1)" --out "$work/results"
```

Publish per-movie metrics and all outcomes, never the private forecasts. If results already exist, compare to them. Do not use the 21 for model selection.

## Implementation details

M3 is the direct inferred atlas. The stronger offset and shrinkage controls are reported separately. Methods share a prefix-defined stage. The named atlas uses an oracle pose. For anonymous methods a training reference is constructed using training identities, but test names only link tracks, establish family relationships and assess identity. Registration uses proper rotations, PCA sign starts, soft doubly normalized correspondence, then discrete assignment. Unmatched nuclei fall back to persistence. For M1 a newborn without a previous same-cell position persists.

Five-frame tokens encode position, motion, time, size, age, continuity, count and pace. M6 aggregates six neighbor embeddings. M7 uses single-head temporal and then spatial scaled dot-product attention, residual layers and a pointwise feedforward layer. M7_current removes movement, age and pace. M8 learns corrections to M5. All four use 24 hidden channels, fixed seed 4004, Adam at 0.002, 24 epochs, one movie per update. Heads predict centroid displacement, unordered half-separation and a division logit. Threshold zero selects a pair. Learning uses squared error with the best of both sister orderings plus logistic loss. More than two descendants remain in evaluation, beyond this decoder's capacity. Ridge predicts only centroid motion. Results are conditional on the visibility of curated links. An independent study would need blinded repeat tracking and controls for drift, shared endpoints and perturbation groups.
