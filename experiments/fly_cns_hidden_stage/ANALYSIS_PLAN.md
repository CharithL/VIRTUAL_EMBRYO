# Execution plan · CHARITH fly CNS hidden stage

30 December 2026 · written by Claude for Charith before any test, fit or score of this experiment · Question B

The registered files stay exactly as in cf1a9b5816b3e0b0ae093ea6b4662fd5991b999a: PROTOCOL.md, CLAUDE_HANDOFF.md, README.md, split.csv, run.py, models.py, metrics.py, audit.py, test_synthetic.py and requirements.txt. Everything below is an addition. Each choice is marked **[source]** or **[my choice]**.

## 1. I am not blind

Earlier on 30 December 2026 I analysed all 30 usable embryos. Before writing this plan I had seen drawings of the CNS of all 21 panel embryos, all 210 pair distances between them, the table that compared the nine hidden embryos with copied neighbours, their tissue counts, depth and landmark positions. The hidden interval was chosen after seeing those numbers. A lock now stops further tuning. It cannot undo that choice, so the experiment is exploratory.

While writing the exporter I opened only field names, shapes and section labels. Field names of the nine hidden files came from the metadata saved by the earlier extract. No hidden array was opened again.

## 2. Review of the registered code

I read every line and found no error that calls for a change. Limits that follow from the design:

| Finding | Consequence |
|---|---|
| Age and time gap enter M2–M5 additively. | They shift the whole cloud and cannot change its shape. The rigid score ignores them. A committed test shows this. |
| Movement is learned from one-to-one matches made on position alone. | M3 and M4 can use genes only as a better address. If two intermixed cell types move differently, this design cannot see it, even when genes name the type. A committed test shows this blind spot. A failure of M3 or M4 will therefore not show that genes carry no information. |
| Two samples of one embryo never match exactly. A regression on neighbour offsets can learn to even out a sample. | M2 may gain a little on M0 with no development at all. C_still (section 5) measures this. |
| M1 extends every matched point separately. | It amplifies sampling noise. Beating M1 alone would mean little, so the registered rule rightly also demands M0 and M0_medoid. |
| Training sources are 7.33–10.26 h old. The forecast starts at 13.79 h. | All fitted models extrapolate in age and shape. |
| The rotation search has one start. | Adequate for body-oriented clouds and approximate otherwise. |

## 3. Exporter (adapter.py)

| Choice | Why |
|---|---|
| Archive: Mendeley Data tvvjfr3c6j version 2, 01.scStereo-seq_matrix_embryos.zip, SHA-256 in provenance/archive.json. | [source] Publisher's file record. The user's copy matches in size and hash. |
| Coordinates: obsm/align_spatial × 0.5 µm. Every file must state bin size 1, scale 0.5 and unit um. Section depths must be whole 7 µm steps. | [source] Units stored in each file. 7 µm sections in Table S1. |
| Never opened: obsm/3d_align_spatial, uns/latter_models_align, uns/former_models_align, trajectories, embeddings, and every molecular field of a hidden embryo. Only listed fields can be read, and each read is logged. | [source] Handoff issue 3 and the atlas audit, which found later coordinates inside an early file. |
| CNS = the exact label "CNS" in obs/Annotation_2_tissue. The peripheral "PNS" is separate and excluded. No CNS bin is dropped. Bins that fail the authors' basic filter and repeated coordinates are kept and counted. | [source] Protocol section 2. |
| The result is conditional on the published labels and inferred ages. | [source] Protocol section 2. The authors made both. |
| Centre: mean of all segmented bins of the same embryo. | [source] Protocol allows the full-body centroid. |
| Head–tail axis: main axis of all bins within the section plane. Left–right: the section normal. Belly–back: the remaining axis. | [my choice] Uses nothing outside the embryo. The marker genes below would expose a wrong axis in the early files. |
| Head end: salivary gland and foregut against midgut, else CNS against midgut, at least 20 µm apart. Back: amnioserosa against the body centre, else fat body or midgut against CNS. A tissue needs 30 bins. | [my choice] Fixed anatomy at these stages. Age is never used. The distances seen earlier in the hidden embryos were all above 30 µm for belly–back. |
| Early embryos only: head genes Dfd, Scr, sage, PH4alphaSG1, PH4alphaSG2 and back genes Doc1, Doc2, Doc3, pnr, tin must not contradict the pose at three standard errors. They must confirm it if the belly–back distance is below 10 µm. | [my choice] of genes and cut-offs, from textbook expression domains. The amnioserosa was only about 7 and 11 µm from the centre in the 7.62 h and 7.33 h embryos. |
| The rotation is always proper and there is no size change. Output axes: x head to tail, y belly to back, z = x × y. | [source] Protocol section 2. Which side is the animal's left is not recorded, so native handedness is kept. |
| RNA: layers/counts_X, same file and same rows, nonnegative whole numbers. Row totals must correlate at 0.99 or better with the stored nCounts and nGenes. Genes: the sorted names shared by all eight early files. | [source] Protocol section 2 for the join. [my choice] of 0.99. |
| Any failed check stops the export and writes no arrays. For hidden embryos an unusual spelling of bin IDs, or a second coordinate copy that differs, is logged instead of stopping. | [my choice] Early files can still be corrected before the lock. For the hidden ones the registered source is align_spatial alone. |

## 4. Access boundaries

1. The archive never enters the machine that fits the models. The exporter runs on the user's own computer beside the zip. Only its standardized output is copied to the cloud machine.
2. Fitting runs under isolate.sh. The uploads, the earlier results and any folder of hidden embryos are replaced by empty read-only folders, and every opened file is recorded. The summary is published in locks/.
3. Hidden embryos are exported only with a published lock. The exporter refuses otherwise. It prints nothing about them, and I open its log only after the scores exist.
4. One operator does both roles. Separation is technical, not personal.

## 5. Additions to the analysis, all exploratory

- **extra_controls.py**, frozen and locked together with the main forecasts. C_linear is one uniform stretch rate for the whole CNS. C_position is M2 without neighbour features. C_still is M2 fitted on two draws of the same embryo, so it holds no development. They never enter the 13 registered contrasts or their correction. [my choice] They separate a uniform size change, local geometry and noise smoothing, which M2 mixes.
- **null_calibration.py**, invented embryos only. It counts how often the registered rules fire when nothing changes, when only an age-driven motion exists, and when genes merely repeat position. [my choice] 40, 40 and 20 replicates.
- **decide.py** applies the registered decision rules mechanically. A secondary gain is called interesting only if its mean beats every control and does so in each of the three seeds. [source] Protocol section 4.6, made explicit.

## 6. Tests and tolerances

test_synthetic.py is unchanged. New tests, with invented data only:

| Test | Passes if |
|---|---|
| Exporter: units, rigidity, handedness, head and back under random native poses | Pair distances within 1e-6 µm, determinant +1, head and back correct |
| Exporter: CNS only, counts belong to their bins, row order irrelevant | Exact equality |
| Exporter: 13 corrupted inputs, wrong archive, contradictory or ambiguous pose | Refused, and nothing written |
| Exporter: forbidden fields, hidden files without a lock | PermissionError |
| 3° rotation plus shift | Rigid error below 1e-6 µm |
| Springs | A uniform shift changes nothing (1e-9 µm). Stretch is reduced. |
| Planted shrinkage | M1, M2 and C_linear at least 10% better than M0. C_still not. |
| No change | M1, M2 and M5 less than 10% better than M0 |
| Genes mark moving domains | M3 at least 10% better than M2, M2_depth and M3_shuffle |
| Genes mark intermixed movers | M3 and M4 not 5% better than M2, although a forecast that uses the type is at least 10% better |

A failed test is logged. Any correction is pushed and checked against GitHub before it runs.

## 7. Historical audit, fixed now, run after scoring

1. Rebuild the exact 120 pairs from the saved run and confirm the reported p value, 28.7 µm, 6.54 µm/h, 4.5 h and 3–9 h range from code.
2. Archive both versions of the earlier decision rule with their test records. Recount the 11 of 15 and 40 of 40.
3. Run audit.py unchanged on the 120 pairs. Add: pairs per age gap, a direct look for any observed 30% crossing, share of whole-embryo resamples without one, each embryo left out, stage 17 only, both oldest embryos out, and the collection-window clock.
4. The 5% claim: show the formula and its hidden assumption, that the best forecast is as far from an embryo as another random embryo is. Work out what the same distances allow for a population-typical forecast.
5. The 46%: recompute from unrounded values with numerator, denominator and code.
6. Stage, depth, pose, section coverage, size and label differences for the 21 embryos, and a 43-row crosswalk.

## 8. Commands

~~~bash
branch=charith/fly-cns-hidden-stage-v1          # PRIVATE is a folder outside the checkout
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m unittest -v test_synthetic            # after local HEAD equals the remote branch
python -m unittest -v test_adapter test_extra
python null_calibration.py "$PRIVATE/null.json" 40 2
python adapter.py train --archive ZIP --out train --log train-log.json                       # on the user's computer
bash isolate.sh "$PRIVATE/predict.trace" HIDDEN:FOLDERS -- \
  python run.py --branch "$branch" predict --train "$PRIVATE/train" --mode rna --out "$PRIVATE/pred"
bash isolate.sh "$PRIVATE/controls.trace" HIDDEN:FOLDERS -- \
  python extra_controls.py --branch "$branch" predict --train "$PRIVATE/train" --mode rna --out "$PRIVATE/controls"
python trace_summary.py "$PRIVATE/predict.trace" "$PRIVATE" access.json
# commit locks/fly-cns-v1.json, locks/fly-cns-v1-controls.json and provenance in locks/, push, compare SHAs, cmp
python adapter.py target --archive ZIP --out target --log target-log.json --lock LOCK --lock-commit SHA
python run.py --branch "$branch" score --pred "$PRIVATE/pred" --lock locks/fly-cns-v1.json --target "$PRIVATE/target" --out "$PRIVATE/scored"
python decide.py "$PRIVATE/scored/summary.json" "$PRIVATE/scored/decision.json"
python extra_controls.py --branch "$branch" score --pred "$PRIVATE/pred" --lock locks/fly-cns-v1.json \
  --controls "$PRIVATE/controls" --controls-lock locks/fly-cns-v1-controls.json --target "$PRIVATE/target" --out "$PRIVATE/scored-controls"
~~~

If early RNA fails a check, the geometry branch runs with the exact reason and M3, M4 and their controls are reported as BLOCKED. If a hidden embryo is missing or malformed, the primary endpoint is reported as blocked with its ID. No embryo is replaced.

Models and scores run on Python 3.12 with the versions in requirements-lock.txt. The exporter runs on the user's computer with Python 3.10, NumPy 2.2.6 and h5py 3.16.0, where NumPy 2.3.5 is not available.
