# R13 results: new method M9 on fish otolith growth (fail)

**Result: fail.** The new self-estimated slowing rule (M9) beat persistence by a wide margin but only tied the straight line, because growth in this window was not slowing: for 34 of 48 fish the second input step was at least as large as the first, so M9 fell back to the line.

| Test | Fish | MAE M0 | MAE M1 | MAE M2 | MAE M9 | M9 − M0 [95% CI] | M9 − M1 [95% CI] |
|---|---:|---:|---:|---:|---:|---|---|
| Primary: days 60, 120, 180 → 240 | 48 | 122.3 | 23.9 | 105.5 | 23.6 | −98.8 [−105.6, −92.2] | −0.4 [−5.2, +4.6] |
| All windows (starts 30, 60, 90) | 48 | 120.0 | 23.6 | 103.3 | 25.0 | −95.0 [−99.1, −91.1] | +1.4 [−1.2, +4.1] |

The fixed slowing rule (M2, half-life one 60-day spacing) was far worse than the line (M2 − M1 +81.6 [+77.0, +86.3]): it assumes slowing that did not happen. By site (primary window), M9 was best in the Hutt fish (22.0 vs line 25.6) and worse in the Wainuiomata fish (26.2 vs 21.2). Units are otolith radius as published (micrometres per the package).

**What this says about M9.** It does what it was built to do: it never does much worse than the better of persistence and the line, and it beats the fixed slowing rule when growth is steady. It only helps when growth really is slowing, which did not happen here.

**Method.** Protocol frozen and forecasts locked at commit 941694e before any radius value was read; lock read back from GitHub and the source hash and inputs checked again at scoring. Bootstrap over fish (10,000 draws, PCG64 seed 20261220). Not neural; this round tests a method.

Source: R package fishdata, `adult_growth` (adult Galaxias maculatus otolith increments), via the Rdatasets GitHub mirror.
