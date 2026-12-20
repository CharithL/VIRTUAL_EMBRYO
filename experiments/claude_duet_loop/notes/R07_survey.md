# After R07: what to test next (survey, 20 Dec 2026 04:22–04:28 UTC)

**What R05–R07 showed.** On body growth (height, chick weight, jaw growth) the line was best or tied, and neither the adaptive switch nor the combination beat it. These rounds drifted away from neural development because no neural series was reachable.

**Neural-development data reachable through GitHub.** The Rdatasets mirror on GitHub carries the autism socialization study used in West, Welch and Galecki's *Linear Mixed Models* (R `HLMdiag::autism`; originally Anderson et al. 2007, children with autism spectrum disorder followed at ages 2, 3, 5, 9 and 13 with the Vineland Adaptive Behavior socialization score, grouped by language ability at age 2). It is a longitudinal neurodevelopmental outcome in independent children, with a factor (initial language group) that changes growth, which matches the gaps Charith named (perturbed groups). The Allen developmental mouse atlas API and Bioconductor's ABAData mirror were not reachable.

**Choice for R08.** Back to the R003C candidate M2 as primary (with the one-year half-life adaptation from R05), on the autism socialization scores: fit ages 3, 5, 9 and forecast age 13. M6 and M7 reported as secondary.
