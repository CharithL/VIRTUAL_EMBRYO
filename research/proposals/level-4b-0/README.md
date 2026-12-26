# CHARITH Level 4B-0 | Does between-embryo variation carry learnable structure?

**Designed by Claude at Charith's request · 26 December 2026 · Nothing has been run.**

No model has been fitted. No perturbation expression file is touched. The 79 normal
holdout and 48 expt5 control embryos reserved by [Level 4](../level-4/README.md) stay
sealed. Every choice below is marked **[source]** where it follows a paper or one of
Charith's own audit files, and **[my choice]** where it is Claude's judgement.

[Level 4 decision](../level-4/README.md) · [Level 4 protocol](../level-4/PROTOCOL.md) ·
[Dataset compatibility audit](../level-4/DATA.md)

## The one question

Within ZSCAPE normal embryos **at a single age**, can a model predict *how two embryos
differ* across a held-out set of genes, measured in held-out cells, given only the other
gene set in the other cell half?

Nothing else. This is a diagnostic, not a challenge.

## What a result would and would not establish

| | |
|---|---|
| A pass shows | Between-embryo variation at fixed age has structure a nonlinear model can recover beyond a linear map |
| A pass does **not** show | Anything about perturbation response, cross-dataset transfer, anatomy, or causation |
| A failure shows | Either the variation is not predictable from the visible genes, or there is too little of it to measure here |
| A failure does **not** show | That normal development contains no predictive information |

The causal identifiability problem stands either way. Two different mechanisms can
generate identical normal observations, so no amount of normal-only fitting resolves
which one is at work — Weinreb et al. 2018, [DOI](https://doi.org/10.1073/pnas.1714723115) **[source]**.

## Why ZSCAPE alone, and no dataset merging

**[my choice]**, forced by numbers in Charith's own compatibility audit:

| Measurement | Value | Source |
|---|---:|---|
| Two-hour change agreement, Daniocell vs ZSCAPE | **0.023** | `changes.csv` |
| Same, within ZSCAPE halves | 0.510 | `within_source.csv` |
| Same, within Daniocell label splits | 0.282 | `D_split_labels.csv` |
| Attenuation ceiling √(0.510 × 0.282) | 0.379 | computed |
| Between-embryo spread, Zebrahub vs ZSCAPE at 24 hpf | 0.216 | compatibility audit |

The cross-assay value is about 6% of what the two datasets' own noise levels permit, so
the disagreement is not noise. Pooling assays would make the model's job *learning the
assay*, not learning development.

Second reason, decisive on its own: a between-embryo contrast needs individual embryos,
and only ZSCAPE has enough of them.

| Source | Individual embryos usable at 18–36 hpf |
|---|---|
| Daniocell | none — the audit states its splits "are not embryo replicates" |
| White bulk | none — 90 libraries, 12 embryos per pool |
| Zebrahub | ~24 (4 fish × 6 ages) |
| **ZSCAPE development set** | **392** |

Training a between-embryo model on ~24 embryos while holding out the 392 would be
backwards. Cross-dataset transfer remains a real question; it is **not** this test.

## The core design decision: split genes *and* cells

**[my choice].** If the encoder sees every gene in half A and must predict the same genes
in half B, the task is a **passthrough**. Half A's measurement of gene *g* is already a
noisy copy of half B's, so a model that outputs its own input scores at the split-half
reliability — about 0.51 on two-hour steps, 0.195 on the Level 4 panel — while learning
nothing. It would read as a success.

So the input and the target share neither cells nor genes:

- input: embryo *i*, **half A**, **visible genes V**
- target: embryo *i*, **half B**, **hidden genes H**

Splitting cells as well as genes also breaks within-cell capture coupling: two genes
measured in the same nucleus share that nucleus's capture efficiency, which a gene-only
split would leave available as a shortcut.

## The three splits, fixed before any run

All deterministic from SHA-256, so they are reproducible and were fixed before any data
was seen.

1. **Genes.** Take the 8,153-gene panel defined in Level 4 — at least ten counts in at
   least half the development embryos **[source: DATA.md]**. Split 50/50 by SHA-256 of
   the Ensembl ID into visible **V** and hidden **H**.
2. **Cells.** Within each embryo, sort nuclei by SHA-256 of the exact cell field, source
   row as tie-break, then alternate into half **A** and half **B**, starting with A.
   This is Charith's existing rule **[source: DATA.md]**.
3. **Embryos.** Split the 392 development embryos 75/25 by SHA-256 of the embryo ID into
   **train** (~294) and **test** (~98).

Every one of the 17 single-gene challenge target IDs is removed from both V and H
**[my choice]**, so this diagnostic cannot inform target selection later.

## Normalization

Within each half: sum counts, convert to counts per million over the panel,
`log2(1 + CPM)`, then subtract the per-age mean **computed on training embryos only**.
Train-only means keep test information out of the fit **[my choice]**.

## Objective

Pairs are formed **within a single age** only. Across ages the contrast is dominated by
developmental stage, which would turn this into a clock test; Level 4 age-centres for the
same reason **[source: PROTOCOL.md]**.

For a pair (*i*, *j*) at one age, over hidden genes *g* ∈ H:

```text
predicted   Δp(g) = p(i,g) − p(j,g)        p from half A, visible genes
observed    Δr(g) = r_B(i,g) − r_B(j,g)    r_B from half B, hidden genes
score       Pearson correlation of Δp and Δr across H, averaged over pairs
```

The gene-level mean cancels from both sides, so a model that learns only which genes are
abundant scores zero.

## Baseline ladder

A bare number from the model means nothing. Five comparators, all frozen before the run:

| | Baseline | Construction | What it catches |
|---|---|---|---|
| B0 | Zero | Δp = 0 | whether there is any signal |
| B1 | **Reliability ceiling** | corr(Δ over half A on H, Δ over half B on H) | how much of the target is reproducible at all |
| B2 | Nearest visible | for each hidden gene, copy the observed half-A contrast of its most-correlated visible gene, correlation fit on train embryos only | the cheapest non-trivial predictor |
| B3 | Ridge | linear map V → H fit on train half A | whether nonlinearity adds anything |
| B4 | Shuffled embryo | replace embryo *i*'s **visible half** with a random other embryo's, keep the observed contrast fixed | whether the answer needs the right animal |

Two notes on this ladder, both **[my choice]**:

**B1 is a ceiling here, not a floor.** The same formula is a *floor* in a design where
input and target share genes, because a copy model achieves it. Computed on hidden genes
that the model never sees, it is a genuine upper bound.

**B4 must shuffle only the input side.** Scoring `[p(i) − p(j′)]` against
`[r(i) − r(j)]` leaves the *i* term correct on both sides, which gives a model that
learned nothing a positive score. Swapping the visible half instead removes that.

## The candidate

B3 is linear, so the candidate must be nonlinear to be worth testing. A small MLP over
`log2(1 + CPM)` of V, trained directly on the contrast loss over pairs rather than on
reconstruction.

Width, depth, weight decay and epochs are selected by cross-validation **within the 294
training embryos only**. The 98 test embryos are not used for any choice. This closes the
hole in the earlier proposal, which never said where model selection happens.

## Pass rule, fixed in advance

The candidate is worth pursuing only if **all four** hold on the 98 test embryos:

1. Mean pair correlation exceeds **B2** and **B3**, with the paired difference's 95%
   interval excluding zero.
2. It exceeds **B4** by the same test.
3. It does **not** exceed **B1**. Beating the reliability ceiling is a leak, not a
   success — stop and find it.
4. The margin over B3 holds in at least 7 of the 10 ages taken separately.

No rescue by changing the gene split, the age set, the pairing rule or the panel after
seeing results.

## Sample size, stated honestly

294 training embryos across 10 ages is roughly 29 per age, giving about 400 pairs per age
and ~4,000 training pairs. Those pairs rest on only 294 animals, so the effective
independent sample is **294, not 4,000**. Confidence intervals resample **embryos**, not
pairs **[my choice]** — resampling pairs would understate the uncertainty badly.

This is a feasibility diagnostic. No power calculation has been done, and none of these
thresholds is an externally validated cutoff.

## Files

| File | Role |
|---|---|
| `prepare.py` | Stream the ZSCAPE reference matrix, keep only the 392 development embryos, build the half / gene / embryo splits, write a small `.npz` |
| `run.py` | Baselines B0–B4, the candidate, scoring and bootstrap |
| `test_splits.py` | Checks the split logic is deterministic, disjoint and balanced. Needs no data |

`prepare.py` was written against the formats described in `DATA.md` — a 32,031 × 1,241,018
Matrix Market file and a cell metadata CSV in matching row order. **Claude has not seen
either file**, so the script opens with assertions that fail loudly if the real format
differs.

## Status

Not run. The cloud container is refused by the data host
(`no rule allows host "trapnell-lab-s3-zscape.s3.us-west-2.amazonaws.com"`), and a search
of Charith's machine found no local copy of the ZSCAPE, Daniocell or Zebrahub files.
