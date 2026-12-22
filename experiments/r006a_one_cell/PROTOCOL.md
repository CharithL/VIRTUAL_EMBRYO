# R006A | Frozen analysis plan

## Question and unit

Compare an autonomous branching model to a population atlas on the same six real P0-start movies listed in [DATA.md](DATA.md). The unit is one embryo. Each movie contributes once to its own group. The three held-out WT predictions come from overlapping training folds. The three mutant outcomes share one forecast and represent only two genotypes. The experiment has no population-level significance claim. With so little P0 information this is a feasibility test of the temporal and spatial rules.

## Information boundary

Launch at the first recorded frame. Set P0 at the origin. The code knows only that one P0 is present. It uses no subsequent P0 frames, real split time, future nuclear count, orientation, individual genotype, test name as a feature, or alignment to a test outcome. Issue all 240 future frames before scoring. Never stop, restart, match a stage or correct the state using the real trajectory. In particular, the late continuation runs from the model's own earlier states, even if the counts disagree.

1. For each compressed WT P0 case remove its entire movie from fitting. Train on the other 27 compressed WT movies, including two P0 examples.
2. For transfer train once on all 28 compressed WT movies, including three P0 examples. Use the identical prediction for all three mutants. All later-starting mutants stay outside fitting and scoring.
3. The compressed WT files are co-packaged. A WT movie used as a target in one fold can train another. Only the transfer outcome archives can be withheld entirely from the operator until commitment. Every model within a fold uses the same training movies. Report previous access.
4. Deterministic estimators use no initialization, sampling, neural-network training or hyperparameter search. Extra seeds would duplicate the same analysis. No post-score changes or substitution of another genotype.

## What is learned

Represent a frame as a set of named 3-D nuclei. The model has a lineage prior. It learns repeated splits and their daughter names in WT training. Named identities are generated internally after launch. This is a lineage-aware test. There is no claim that developmental topology emerged from an anonymous point.

For training only, scale X and Y by 1/4.5 and leave Z unchanged. This carries forward the R004 convention to set relative axis weights. Calibration for this deposit remains uncertain. Use frame intervals and scaled coordinate units throughout. At the first recorded four in each training movie, use the centroid as origin, ABa minus P2 as the first axis, and its cross product with ABp minus EMS as the third. Complete a right-handed orthonormal frame. Use that fixed transform throughout the training movie.

Fit two linked blocks. The early block uses only complete training P0 prefixes through the first four. The second uses all training movies from the first recorded four through the first crossing of 350. Rebase the four founders' clocks at that boundary to accommodate left truncation. In simulation the boundary is triggered only by the generated set ABa, ABp, EMS, P2. Pass the four simulated positions into the second block. The time before four therefore remains part of every later prediction.

For each name in each block, keep median split time in frames from the block start and median duration from that cell's recorded start. Round half up. Both estimates use completed splits. A split requires at least two observed instances agreeing on daughter names. Others remain terminal. This can bias late timing when cycles are censored. At each occupied integer age estimate both the componentwise median position and the median displacement since birth. Keep the last learned age value when the model outlives that support. Learn a separate median offset from the mother's final position to each daughter's first position.

| Model | Division rule | Movement rule |
|---|---|---|
| `atlas` | WT median split time in this block, at least one frame after birth | WT median position at the generated cell age |
| `recursive` | Generated birth time plus WT median lifetime | Predicted birth position plus the median displacement curve. Each daughter starts at the predicted mother's last position plus its learned offset. |
| `local_clock` | Same as recursive | Same as atlas |
| `persistence` | Never divides | P0 stays at the origin |

The recursive model propagates timing and position changes through predicted divisions. Within a lifetime it evaluates a displacement curve relative to birth. It has no feedback from neighbors. The local-clock comparison isolates the clock change against atlas and the spatial change against recursive at the same predicted counts. A statistically learned WT rule can still encode a stereotyped template.

## Scoring

The private prediction file includes names and centered 3-D coordinates for each simulated frame. The scoring program replays fitting and requires byte-identical predictions before reading mutant data. The first recorded P0 has offset zero. The real first crossings define scoring windows only.

- **Primary early window** covers offsets 1 through the first observed frame with at least 50 nuclei, inclusive.
- **Secondary late window** starts on the next frame and ends at the first observed frame with at least 350. Fixed offsets 60 and 150 give separate checks with no stage-defined endpoint.
- **Count MAE** averages the absolute difference in concurrent nuclear count over the window. Signed bias is forecast minus observed.
- **Spacing MAE** measures the geometry of a cloud without fitting an orientation to future data. Compute all distinct unordered Euclidean nuclear-pair distances per frame, then their 5th through 95th percentiles at steps of five using linear interpolation. For one nucleus use 19 zeros. Average absolute differences across quantiles, then frames. This detects changes in spread, can miss wrong partner assignments or mirror images, and can be influenced by count. It cannot validate individual XYZ predictions or physical contacts.
- **Identity Jaccard** averages intersection over union of the generated and recorded name sets. It checks timing of lineage occupancy, independently of coordinates.
- **Timing** uses the first frame at or above 2, 4, 8, 16, 32, 50, 100, 200 and 350. Record predicted and observed offset, signed and absolute error, and count and spacing error at the observed crossing. A forecast missing a crossing by 240 gets offset 241 plus a miss flag. Group mean of the flag is a fraction. Keep every failure.
- Compute metrics within each movie and average equally within WT and mutant groups separately. No pooled result across groups. Keep individual scores private.

## Decision fixed before model execution

For each group the recursive model must reduce **both** early mean count MAE and early mean spacing MAE by at least 5% relative to atlas. Require a strict improvement in at least two of three embryos on each metric, no increase in mean absolute timing error to 50, and no missed 50 crossing. A zero atlas error cannot improve. Both groups must pass for `both_screens=true`. The 5% margin is an operational pilot threshold chosen to avoid trivial wins. It has no established biological or measurement-error justification. Late and diagnostic results cannot rescue an early failure.

Show each group's absolute errors, paired differences, number of improving movies, late drift and misses even after failure. A positive screen supports further evaluation of these WT-derived rules. It cannot distinguish an individualized developmental mechanism from a better population template. A negative screen cannot rule out information from images, egg geometry, longer prefixes or genotype that this forecast never receives. Additional independent P0 cohorts and richer launch measurements would be needed.
