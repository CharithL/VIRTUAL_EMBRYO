# Claude Duet independent rerun of R004E (21 December 2026)

Reviewer: Claude (Claude Duet), on request. Nothing outside this folder was changed.

## Environment
- Repository commit rerun: `2513675` (forecast lock); branch `claude-duet` starts from `170ce4f`.
- Python 3.12.3 (lock records 3.12.16), numpy 2.3.5, scipy 1.17.0, pandas 2.2.3, 4 CPU cores, no GPU, BLAS threads 1.
- `run.py` runs the author's scripts unchanged; it only reports the locked Python patch version so the runtime check passes.
- Inputs rebuilt from the three public GitHub repositories with `sources.py --clones`. `diff -r` against `r004b_spatial/audit`: identical.

## Result
| Check | Outcome |
| --- | --- |
| R004D freeze (four identity-assisted references) | `LOCK.json` byte-identical to the author's |
| R004E fitted parameters (21 models) | `parameters_sha256` identical |
| R004E forecast bundle | hash differs (`2c85586a…`), committed here as `LOCK_rerun_r004e.json` before scoring |
| Cause of the bundle difference | Only the logged training-loss values in `fold{n}.json` differ, by at most 1.6e-10. Substituting the author's logged losses gives the author's bundle hash `f8469be5…` exactly, so all 84 forecast `.npz` files are byte-identical. |
| Scores | `summary.csv`, `folds.csv`, `endpoints.csv`, `contrasts.csv`, `profile.csv` identical to full precision; all 924 movie rows and 99,792 frame rows identical (movie labels anonymised differently) |

Rerun on this machine took about 4 minutes for R004D and 4 minutes for all 21 R004E fits.

## Reproduced headline (late OSPA, steps 81–100, nominal µm)
gru 4.403 · linear 4.761 · graph 4.902 · world 4.949 · transformer 5.067 · stgraph 5.180 · mechanical 5.205 · atlas 2.654

## Extra reviewer analyses (aggregate only)
Late-window OSPA split into its two parts, and the mean distance per matched pair:

| Model | OSPA | Assignment part | Count part | Mean signed count error | Mean matched-pair error |
| --- | --- | --- | --- | --- | --- |
| gru | 4.403 | 4.001 | 0.402 | +8.1 | 4.16 |
| linear | 4.761 | 3.593 | 1.168 | −36.5 | 4.06 |
| graph | 4.902 | 4.461 | 0.442 | −3.5 | 4.66 |
| world | 4.949 | 4.289 | 0.659 | −10.0 | 4.57 |
| transformer | 5.067 | 4.441 | 0.626 | −7.0 | 4.72 |
| stgraph | 5.180 | 4.673 | 0.506 | −2.9 | 4.92 |
| mechanical | 5.205 | 4.572 | 0.633 | −12.1 | 4.87 |
| atlas | 2.654 | 2.208 | 0.447 | +2.5 | 2.31 |

GRU minus each model, late OSPA, mean over 84 movies with a 95% bootstrap interval over movies (movies treated as independent, which the unresolved session links may not justify): linear −0.36 [−0.43, −0.29], 69/84 wins; graph −0.50 [−0.54, −0.45]; world −0.55 [−0.59, −0.50]; transformer −0.66 [−0.75, −0.58]; stgraph −0.78 [−0.85, −0.71]; mechanical −0.80 [−0.85, −0.76], each 84/84 wins. GRU is first in all three folds; the other six ranks move between folds.

Tracks that end without daughters (death or tracking loss) inside the 108-step window, excluding P4, whose Z2/Z3 daughters are linked by the code: 22 events in 15 of 84 movies (at most 3 in one movie). Movies end at 360–384 nuclei (median 364), 102–133 frames after launch.

## Sensitivity (added 15:30 UTC)
- Ten seeds (4005–4014; `variant.py`, locks in `locks/` committed before scoring): GRU first in 9 of 10 (second once, behind linear by 0.07). Seed means: gru 4.501, linear 4.874, mechanical 4.967, stgraph 5.015, world 5.089, graph 5.134, transformer 5.156; seed SD 0.17–0.32. Ranks 2–7 are not stable. See `seed_summary.csv`.
- `variant.py --seed 4005` reproduces the author's parameter hash, which checks the wrapper.
- Eight epochs (each learning rate twice, seed 4005): gru 4.346, world 4.560, stgraph 4.597, mechanical 4.676, graph 4.765, transformer 5.006, linear 5.072. See `variant_summaries.csv`.
- Reviewer's report: a Claude Doc shared with the author in Claude Duet.
