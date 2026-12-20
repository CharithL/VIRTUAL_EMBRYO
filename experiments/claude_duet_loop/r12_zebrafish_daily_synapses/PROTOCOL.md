# R12 | Zebrafish RGC arbor synapse counts, daily (descriptive; frozen before held-out values are read)

Frozen 20 December 2026. Only the sheet layout was inspected (row labels, day headers, which cells are filled). No count was read.

## Source
Du et al. 2023, Nat Commun 14:3195, doi 10.1038/s41467-023-38973-w, Source Data (PMC10238477 MOESM3), sheet `Figure S1c`: Sypb-EGFP punctum count per RGC axon arbor, daily, Cell1–Cell4 from 3 dpf and Cell5–Cell9 from 4 dpf, to 9 dpf. One arbor per larva per the inventory on main (R003B, lead G). Main's R003A used Figure 1b only; Figure S1c was never scored on main. SHA-256 is recorded in `lock/source.json`.

## Split and rules
Primary: inputs 4, 5, 6 dpf, forecast 7 dpf, all 9 arbors. Time t = 24 × (dpf − 4) hours. Rules M0, M1, M2 exactly as R003C (M2 half-life 24 h), per-arbor OLS, clipped at 0.
Secondary: every rolling window of three consecutive days forecasting the next day (3,4,5→6 … 6,7,8→9), errors averaged within arbor, then over arbors.

## Inference
9 arbors is below the 12-unit floor, so **this round cannot pass and makes no support claim**. Means and paired bootstrap intervals over arbors (10,000 draws, PCG64 seed 20261220) are reported as descriptive only.

## Integrity
`source.py` writes `lock/early.json` with input days only (days 4–6 for the primary; for rolling windows, every window's inputs, which include later days used as targets of earlier windows, so secondary predictions are frozen together and target values are stored only by `score.py`). `forecast.py` writes `lock/predictions.json`. Lock is pushed and read back before `score.py` runs.
