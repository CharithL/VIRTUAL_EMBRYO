# Level 4B-0 results

**Run 26 December 2026 against the frozen design in [README.md](README.md), commit `1783143`.**
Scored once. The frozen design has not been edited after the run; the correction in
section 4 is recorded here instead.

## 1. Input verification

`prepare.py` streamed the ZSCAPE reference matrix (32,031 × 1,241,018, 523,335,834
entries) and kept only the 392 development embryos. All three input files matched the
SHA-256 values in [DATA.md](../level-4/DATA.md).

| Quantity | This run | DATA.md | |
|---|---:|---:|---|
| Nuclei retained | 253,055 | 253,055 | match |
| Counts retained | 300,318,295 | 300,318,295 | match |
| Panel genes | 8,153 | 8,153 | match |

Charith's audit is independently reproduced from the raw files.

Splits: 4,073 visible / 4,074 hidden genes, 6 challenge targets dropped from the panel;
300 train and 92 test embryos; 4,402 train pairs and 410 test pairs.

## 2. Scores

Mean Pearson correlation between predicted and observed paired contrast, across 4,074
hidden genes, over 410 held-out test pairs. Intervals are 2,000 bootstrap resamples of
**embryos**, not pairs.

| | Method | Mean | 95% interval |
|---|---|---:|---|
| B0 | Zero | 0.000 | — |
| B4 | Shuffled input embryo | 0.018 | [−0.013, 0.052] |
| B2 | Nearest visible gene | 0.135 | [0.111, 0.159] |
| B1 | Other half's measurement | 0.174 | [0.154, 0.196] |
| B3 | Ridge, linear | 0.179 | [0.153, 0.206] |
| — | **Candidate, random Fourier features** | **0.192** | [0.159, 0.224] |

Paired differences for the candidate: vs B2 **[0.041, 0.071]**, vs B4 **[0.131, 0.217]**,
vs B3 **[−0.0002, 0.025]**.

## 3. Verdict against the frozen pass rule

**PASS = false.**

| Rule | Result |
|---|---|
| 1. Beats B2 and B3, interval excluding zero | **fail** — beats B2 clearly; the margin over B3 is [−0.0002, 0.025] |
| 2. Beats B4 | pass |
| 3. Does not exceed B1 | **fail** — but see below, this rule was wrong |
| 4. Margin over B3 positive in ≥7 of 10 ages | pass — positive in 8; negative at 22 and 28 hpf |

## 4. Correction: rule 3 was mis-specified

README.md calls B1 "a genuine upper bound". That is wrong, and the run exposed it.

B1 is the agreement between two independently noisy half-measurements of the same
contrast. If each half is `t + e` with independent noise, then

```text
corr(half A, half B) = var(t) / (var(t) + var(e)) = rho^2
```

where `rho` is each half's own correlation with the truth `t`. A noise-free predictor
of `t`, scored against half B, earns `rho`, not `rho^2`.

So the achievable ceiling is **√0.174 ≈ 0.42**, not 0.174. B1 is a single-replicate
benchmark, not a bound. A model that pools 4,073 visible genes across 300 embryos
averages noise away, so exceeding one noisy replicate is expected, not a leak.

The candidate at 0.192 reaches about **46%** of the corrected ceiling. Rule 3 should be
restated as "does not exceed √B1" before any future run. This correction was made after
seeing results and is therefore not evidence about this run; it changes the
interpretation of the rule, not the scores.

## 5. What this does and does not show

**Between-embryo variation at a fixed age carries real, learnable structure.** The
candidate scores 0.192 against a shuffled-embryo null of 0.018, with the margin at
[0.131, 0.217]. The prediction depends on which animal it is. Input and target shared
neither cells nor genes, so this is not a passthrough.

**Nonlinearity bought almost nothing.** The candidate exceeds the linear ridge by 0.013,
with an interval touching zero. On this evidence a deep architecture is not yet
justified; the linear map already captures nearly all of the recoverable signal.

**Roughly half the achievable signal is unaccounted for** — 0.19 against a ceiling near
0.42 — so the gap is not explained by measurement noise alone.

**It shows nothing about perturbation response, cross-dataset transfer, anatomy or
causation.** Two mechanisms can generate identical normal observations
([Weinreb 2018](https://doi.org/10.1073/pnas.1714723115)); nothing here resolves which is
at work. No perturbation file was opened; the 79 and 48 Level 4 holdouts remain sealed.

**Caveats.** 92 test embryos give 410 pairs, which is thin. The two ages with a negative
margin (22 and 28 hpf) are not explained. Hyperparameters were chosen on a single
train/validation split rather than full cross-validation. None of the thresholds is an
externally validated cutoff.

## 6. Reproducing

```sh
python test_splits.py                                   # 14 tests, no data needed
python prepare.py --meta ... --genes ... --mtx ... --split ../level-4/normal-split.csv \
                  --out level4b0_halves.npz             # ~2 min
python run.py --npz level4b0_halves.npz --out results.json   # ~30 s
```

Machine-readable scores are in `results.json`.
