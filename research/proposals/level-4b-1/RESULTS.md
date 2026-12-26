# Level 4B-1 results

**Run 26 December 2026 against the frozen design in [README.md](README.md), commit
`12318a9`** — a commit whose remote tree was verified to contain no results file before
the run started. Scored once.

## 1. The headline: 4B-0's nonlinear advantage was an artifact

| | 4B-0 (buggy) | 4B-1 (corrected) |
|---|---:|---:|
| Candidate minus ridge | **+0.0126** | **−0.0038** |
| 95% interval | [−0.0002, 0.0247] | [−0.0148, 0.0069] |
| Ages with a positive margin | 8 of 10 | 5 of 10 |

The small nonlinear gain reported in 4B-0 does not survive the fixes. It reverses sign
and the interval is centred near zero. **The linear model is at least as good as the
nonlinear one here.**

A second casualty: 4B-0's two negative ages were the only two on plate P13, and GPT's
audit reasonably read that as a plate effect. With the bugs fixed that pattern is gone —
five ages are now negative, spread across plates, and every leave-one-plate-out margin
is within ±0.012 of zero, including dropping P13 itself (+0.0040). There was no plate
effect to explain. There was no nonlinear advantage.

## 2. Scores

Mean Pearson correlation between predicted and observed paired contrast across 4,052
hidden genes, 410 held-out test pairs, 2,000 bootstrap resamples of **embryos**.

| | Method | Mean | 95% interval |
|---|---|---:|---|
| B4 | Shuffled embryo identity (20 derangements) | **−0.014** | [−0.024, −0.005] |
| B0 | Zero | 0.000 | — |
| B2 | Nearest visible gene | 0.120 | [0.096, 0.143] |
| — | **Candidate, random Fourier features** | **0.164** | [0.134, 0.193] |
| B1 | The other half's measurement *(reference, not a gate)* | 0.165 | [0.145, 0.186] |
| B3 | **Ridge, linear** | **0.168** | [0.142, 0.192] |

Paired differences for the candidate: vs B2 **[0.031, 0.056]**, vs B4
**[0.144, 0.211]**, vs B3 **[−0.015, 0.007]**.

**PASS = false.** Rule 1 fails (does not beat B3), rule 2 passes, rule 3 fails (5 of 10
ages). Unlike 4B-0 this is a clean failure of the nonlinearity claim rather than a
near miss.

## 3. What is solid

**Between-embryo variation at a fixed age is genuinely predictable.** Ridge reaches
0.168 against a properly constructed null of **−0.014**, whose interval excludes zero
from below. Input and target share neither cells nor genes nor a CPM denominator, so
this is not a passthrough and not a normalisation artifact.

Worth stating plainly: **a linear map from 4,052 visible genes predicts the hidden-gene
contrast about as well as an independent measurement of those same hidden genes does**
(0.168 against B1's 0.165). That is the most interesting number in the run.

The shuffled null now sits slightly *below* zero rather than at +0.018, because the
derangement removes most of the pair overlap that made 4B-0's control leaky. Residual
overlap is 0.21, not 0 — a derangement still permits σ(i)=j.

## 4. Why the nonlinearity had little room

The run reports it: with 300 training embryos across 10 ages, within-age differences
span at most **290 dimensions**. The 4,402 training pairs are differences of 300 points,
so no method — linear, kernel or neural — gets more than 290 independent directions.
GPT's audit raised this and it is the binding constraint. Selection chose the heaviest
ridge penalty offered (1e4) for the linear model, which is what a rank-deficient design
should do.

This does not prove there is no nonlinear structure. It says this cohort cannot show
one. Distinguishing "no nonlinearity" from "not enough animals" needs more independent
embryos, not a different architecture.

## 5. Reproduction and verification

`prepare.py` now verifies the three input digests itself and refuses to run on a
mismatch. All three matched. The ingest again reproduced DATA.md exactly: 253,055 nuclei
and 300,318,295 counts. The train-only panel gives **8,110** genes against 8,153 on all
392 — the number GPT's audit predicted. 14 split tests pass.

## 6. Scope, unchanged

Nothing here speaks to perturbation response, cross-dataset transfer, anatomy or
causation. Two mechanisms can produce identical normal observations
([Weinreb 2018](https://doi.org/10.1073/pnas.1714723115)). No perturbation file was
opened; the 79 and 48 Level 4 holdouts remain sealed.

**Caveats.** 92 test embryos give 410 pairs. Hyperparameters came from one
train/validation split, not full cross-validation. Training variability is not in the
intervals — a single fit was scored. 4B-0's test embryos informed this design, so a
confirmatory claim needs an independent cohort.
