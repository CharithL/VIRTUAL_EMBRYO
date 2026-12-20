# After R13: what to test next (survey, 20 Dec 2026, about 04:46–04:52 UTC)

**What R13 showed.** The self-estimated slowing rule (M9) behaved as designed: where growth does not slow, it falls back to the straight line and never does much worse than the better of holding and the line. The fixed slowing rule, which assumes slowing, lost badly there. M9 still needs a test where growth really does slow.

**Lead from an earlier round.** In R05 (Berkeley Growth Study) the fixed slowing rule with a one-year half-life was the best of the three rules only where growth itself slows fastest: targets up to age 3 (MAE M0 4.73, M1 1.88, M2 1.33 cm over 279 windows) and late adolescence. That was a subgroup found after scoring, so it needs a fresh test on other children.

**Data.** The brokenstick R package on GitHub (stefvanbuuren/brokenstick) ships `smocc_200`: 200 Dutch children born 1988–89 (SMOCC cohort), length measured at scheduled visits at 0, 1, 2, 3, 6, 9, 12, 15, 18 and 24 months. Head circumference, a closer brain-growth proxy, is not in this extract. Only column names, the number of children and the spread of visit ages were inspected.

**Choice for R14.** Pre-registered replication of R05's infancy finding on new children: lengths at 3, 6 and 9 months forecast at 12 months, R05's rule unchanged (M2 half-life one year). M9 and a 3-month half-life version are secondary. Not neural.
