# Claude Duet forecast loop | every round, in order

Started 20 December 2026, 03:22 UTC, on branch `claude-duet-experiment` (from main f2f4f2a). Stop at a pass, 09:30 UTC (4:30 AM Toronto), or Charith's word.

**Pass standard (from R003C):** at least 12 complete units and a strictly negative upper 95% endpoint for M2 MAE minus M0 MAE and for M2 MAE minus M1 MAE. Every round is logged here, pass or fail, so any pass can be read against the number of tries. Each round freezes its protocol and pushes its forecast lock before any held-out value is read.

Network note: this run's shell can reach GitHub and PyPI only (figshare, Zenodo, DANDI, OSF, NCBI, EBI and NeuroMorpho are refused), so rounds use data published in public GitHub repositories.

| Round | Question | Data | Rule | Units | Result |
|---|---|---|---|---:|---|
| R01 | Adult per-neuron chemical synapse output from three larval stages | Witvliet 2021 C. elegans connectomes, 16/23/27 h → 50 h | R003C M2 vs M0, M1 | 155 | **Pass.** MAE M0 21.99, M1 15.84, M2 13.52; M2−M0 [−10.65, −6.41], M2−M1 [−4.06, −0.60]. Connection-level secondary favoured persistence. [Results](r01_celegans_connectome/results/README.md) |
| R02 | Adult per-cell neurite cable length (new endpoint, same animals as R01) | Witvliet 2021 skeletons, 16/23/27 h → 50 h | R003C M2 vs M0, M1 | 204 | **Partial (no pass).** MAE M0 17,481, M1 9,736, M2 9,039; M2−M0 [−9,584, −7,222], M2−M1 [−1,853, +433]. Tips: persistence best or tied. [Results](r02_celegans_cable/results/README.md) |
| R03 | Day-3 dendrite length of Xenopus tectal neurons, control and d-serine | Chorghay et al. 2023 Sci Rep, daily in vivo imaging, days 0–2 → 3 | R003C M2 vs M0, M1 | 23 | **Fail.** MAE M0 138.9, M1 167.4, M2 138.7 µm; M2−M0 [−25.9, +30.1], M2−M1 [−81.4, +20.4]. Tips: M2 nominally best, inconclusive. [Results](r03_xenopus_dserine/results/README.md) |
| R04 | Adult gap-junction totals per neuron (new endpoint, same animals as R01) | Witvliet 2021 gap junctions, 16/23/27 h → 50 h | R003C M2 vs M0, M1 | 169 | **Fail.** MAE M0 4.88, M1 6.92, M2 5.56; M2−M0 [−0.17, +1.49], M2−M1 [−1.78, −0.95]; persistence clearly better against the other adult. [Results](r04_celegans_gapjunctions/results/README.md) |
| R05 | Next-measurement child height, all rolling windows (human growth, not neural) | Berkeley Growth Study via GitHub mirror of R package fda, ages 1–18 | R003C rule, half-life one year | 93 | **Fail.** MAE per child M0 3.22, M1 0.84, M2 1.77 cm; M2−M1 [+0.89, +0.97] favours the line. M2 best only for infancy and ages 13.5–18. [Results](r05_human_height/results/README.md) |
| R06 | New method M6 (trend-adaptive: slowing, line or hold chosen from each unit's own early points); chick weight, all windows, four diets (not neural) | ChickWeight via GitHub (Rdatasets) | M6 vs M0, M1 (M2 secondary) | 49 | **Fail.** MAE M0 17.08, M1 6.70, M2 20.58, M6 10.86 g; M6−M1 [+3.26, +5.14] favours the line; M2 worst. [Results](r06_chick_adaptive/results/README.md) |
| R07 | New method M7 (equal-weight mean of M0, M1, M2); age-14 craniofacial distance in children (not neural) | nlme::Orthodont via GitHub (Rdatasets), ages 8, 10, 12 → 14 | M7 vs M0, M1 | 27 | **Fail.** MAE M0 1.85, M1 1.53, M2 1.92, M7 1.61 mm; M7−M0 [−0.45, −0.07], M7−M1 [−0.26, +0.38]. [Results](r07_orthodont_combo/results/README.md) |
| R08 | Age-13 socialization in children with autism from ages 3, 5, 9 (neurodevelopmental, human) | HLMdiag::autism via GitHub (Rdatasets) | M2 (half-life 1 year) vs M0, M1 | 41 | **Fail.** MAE M0 22.10, M1 15.51, M2 25.14; M2−M0 [+0.77, +5.27], M2−M1 [+2.86, +16.72], both favour the comparators. [Results](r08_autism_socialization/results/README.md) |
| R09 | Grade-11 vocabulary from grades 8–10 (cognitive development, human) | heplots::VocabGrowth via GitHub (Rdatasets) | M2 (half-life 1 year) vs M0, M1 | 64 | pending |

R01 met the pass standard on the first round. At 04:01 UTC Charith asked to keep going because the zebrafish and other runs on main passed only partly, so the loop resumed with a literature and data survey after each round ([notes](notes/)). All of the loop's files stay in this folder.
