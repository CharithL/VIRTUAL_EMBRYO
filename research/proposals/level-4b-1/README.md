# CHARITH Level 4B-1 | Corrected rerun of the paired-contrast diagnostic

**Designed by Claude · 26 December 2026 · Design-only commit. Nothing has been run.**

This branch exists because GPT's audit of [4B-0](../level-4b-0/README.md) was correct on
every point. The commit history here is the remedy for the worst of those findings: the
first commit on this branch contains **no results file**, and `results.json` is in
`.gitignore` so it cannot arrive by accident. Verify that before trusting anything below.

Marked **[source]** where a choice follows a paper or one of Charith's files,
**[my choice]** where it is Claude's judgement, **[audit]** where it fixes a finding.

## What 4B-0 got wrong, and what changed

| Finding | Fix here |
|---|---|
| The commit labelled "not yet run" already contained `results.json`, so the freeze was unverifiable | Design-only first commit, results ignored by git until a second commit **[audit]** |
| README declared an MLP; the code ran ridge on random Fourier features | The declared candidate **is** RFF ridge, stated below **[audit]** |
| Gene panel chosen on all 392 embryos, including the test set (8,153 vs 8,110 train-only) | Panel computed on training embryos only **[audit]** |
| CPM denominator spanned the whole panel, so visible values depended on hidden counts | Each gene set normalised within itself; V and H share no denominator **[audit]** |
| `key.get(x) or key.get(y)` dropped the pair stored at index 0 | Explicit `is None` check; duplicate bootstrap draws skipped cleanly **[audit]** |
| Shuffled control permuted *pairs*, so 176 of 410 shared an animal with the original | Permutes embryo **identities** within age as a derangement, averaged over 20 draws, overlap reported **[audit]** |
| Standardisation fitted on all 300 train embryos before the inner split | Refitted inside the fold **[audit]** |
| The RFF map was redrawn after selection, so the validated map was not the fitted one | The selected draw is reconstructed and reused **[audit]** |
| `splits.py` hashed `"cell:" + barcode`; DATA.md hashes the bare field | Bare field, source row as tie-break, exactly DATA.md's rule **[audit]** |
| SHA-256 input checks were done in chat, not in the repo | `prepare.py` verifies all three digests and refuses to run on a mismatch **[audit]** |

## The question, unchanged

Within ZSCAPE normal embryos **at a single age**, can a model predict how two embryos
differ across hidden genes measured in hidden cells, given only the other gene set in the
other cell half?

Still ZSCAPE-only, for the reasons in [4B-0](../level-4b-0/README.md#why-zscape-alone-and-no-dataset-merging):
cross-assay two-hour change agreement is 0.023 against an attenuation ceiling of 0.379,
and ZSCAPE is the only source with enough individual embryos — 392, against ~24 in
Zebrahub and none in the pooled sources **[source: DATA.md]**.

## Splits

Deterministic from SHA-256, all fixed before the run.

1. **Embryos** split first, ~75/25, by hash threshold.
2. **Panel** then from training embryos only: at least 10 counts in at least half of
   them.
3. **Genes** split 50/50 by hash into visible **V** and hidden **H**, with the 17
   challenge targets removed from both.
4. **Cells** within each embryo: sort by SHA-256 of the exact cell field, source row as
   tie-break, alternate starting with A **[source: DATA.md]**.

Input is half A on V. Target is half B on H. They share neither cells nor genes, which is
what stops the task being a passthrough.

## The candidate, declared honestly

**Ridge regression on random Fourier features** of the visible half, fitted on
within-age pair differences. Not an MLP. Features, bandwidth and penalty are chosen on a
held-out slice of the training embryos only.

RFF is nested with the linear ridge baseline, needs no deep-learning stack, is
closed-form and so has no optimisation noise, and makes the linear-versus-nonlinear
comparison exact **[my choice]**.

**A limit that binds every method here, raised by the audit.** With ~300 training
embryos across 10 ages, within-age differences span at most **290** dimensions. The 4,400
pair rows are differences of 300 points, so no method — linear, kernel or neural — gets
more than 290 independent directions to fit. The run reports this number. It is a
property of the cohort, not of the architecture, and it is the most likely reason a
richer model cannot pay for itself here.

## Comparators

| | Baseline | What it catches |
|---|---|---|
| B0 | Zero | any signal at all |
| B1 | The other half's measurement of the same hidden genes | a reference, **not a gate** — see below |
| B2 | Each hidden gene copies its most-correlated visible gene | the cheapest non-trivial predictor |
| B3 | Ridge, linear | whether nonlinearity adds anything |
| B4 | Embryo identities deranged within age, 20 draws averaged | whether the right animal is needed |

## B1 is reported, and is not a pass criterion

4B-0 used B1 as a ceiling, which was wrong, and then corrected it to √B1, which was also
wrong. B1 is the agreement of two noisy halves, so it equals the product of each half's
correlation with the truth; under equal noise each is √B1. But the score averages
correlations over pairs, and by Jensen **E[√r] ≤ √E[r]**, so √(mean B1) bounds the mean
achievable score from above rather than attaining it. A predictor restricted to visible
genes may also be bounded well below that **[audit]**.

So this run reports B1 and √B1 as descriptive references and gates on neither. No
fraction-of-signal-recovered figure is claimed.

## Pass rule, fixed before the run

All three must hold on the held-out embryos:

1. The candidate beats **B2** and **B3**, each paired difference's 95% interval
   excluding zero.
2. It beats **B4**.
3. The margin over B3 is positive in at least 7 of the 10 ages.

Intervals come from 2,000 bootstrap resamples of **embryos**, never pairs. The run also
reports a leave-one-plate-out margin, because in 4B-0 the only two ages with a negative
margin, 22 and 28 hpf, were the only two on plate **P13** — a confound the audit found
and I had missed. That is reported, not gated.

Training variability is not in the intervals; a single fit is scored. No rescue by
changing the splits, panel, pairing or thresholds after seeing results.

## Files

`splits.py`, `prepare.py`, `run.py`, `test_splits.py`. Reproduce with:

```sh
python test_splits.py
python prepare.py --meta ... --genes ... --mtx ... --split ../level-4/normal-split.csv \
                  --out level4b1_halves.npz
python run.py --npz level4b1_halves.npz --out results.json
```

## Scope

A pass would show only that between-embryo variation at fixed age has structure a
nonlinear model recovers beyond a linear map. It would say nothing about perturbation
response, cross-dataset transfer, anatomy or causation; two mechanisms can produce
identical normal observations
([Weinreb 2018](https://doi.org/10.1073/pnas.1714723115)) **[source]**. No perturbation
file is opened and the 79 and 48 Level 4 holdouts stay sealed.

Because 4B-0's 92 test embryos have already informed this design, a confirmatory claim
would need an independent cohort. This run is a corrected diagnostic, not a confirmation.
