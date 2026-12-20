# After R10: what to test next (survey, 20 Dec 2026 04:28–04:40 UTC)

**What R10 showed.** Per-cell neurite volume in the C. elegans connectomes passed against both comparators, as the synapse totals did in R01. Both are large totals that are still growing but slowing by the adult stage. All three C. elegans passes or near-passes (R01, R02, R10) come from the same eight animals, so they are not independent replications.

**Gap still open.** Charith's runs on main (R003A–C) are zebrafish and Xenopus. The loop has one Xenopus round (R03, fail, 23 neurons) and no zebrafish round, because most open zebrafish and Xenopus imaging data sit on Figshare, Zenodo or Dryad, which this shell cannot reach.

**Data search.** eLife and PLOS figure source data are copied into the PMC open-access bucket, which this shell can reach. Checked:
- Ramani et al. 2024 Nat Commun (brain organoid thawing): per-organoid growth for 3 thawed and 4 control organoids, and 8 batch means. Fewer than 12 units, so not usable under the pass rule.
- Sitaraman et al. 2021 eLife (zebrafish Purkinje dendrites, Gjd2b): daily total dendrite length, but rows carry no neuron identity and counts differ by day, so neurons cannot be followed.
- Zheng et al. 2026 Commun Biol (Xenopus tectal neurons and light exposure): per-cell values at one time point per group, no repeated measures of the same neuron.
- Almeida and Macklin 2023 eLife (doi 10.7554/eLife.82111), "Early myelination involves the dynamic and repetitive ensheathment of axons": figure 5B and figure 9 supplement 1B give, for each oligodendrocyte in the zebrafish spinal cord, the number of myelin ensheathments in every 5-minute time-lapse frame for about 10 to 15 hours. 19 dorsal and 18 ventral control cells, plus 18 cells overexpressing wild-type Rab5 and 18 expressing dominant-negative Rab5. Only the sheet layout (cell rows, first and last frame, frame-to-hour row) was read before the R11 lock.

**Choice for R11.** Zebrafish oligodendrocyte sheath number per cell. New species for the loop, a neural structure that is built and then partly pruned, and two perturbed groups. Sheath number rises to a peak and then falls, so it is a harder case for the slowing rule than steady growth.
