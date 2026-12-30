# Can an early measurement predict later neural anatomy?

29 December 2026 · [Research journey](../JOURNEY.md) · [Earlier project history](CHARITH-Journey-Log.pdf) · [File checksums and omissions](inventory.tsv)

**Keep Drosophila first.** The strongest next check is whether sensory contact and later dendrite growth were measured in the same embryo. This update reviews existing work. No experiment was rerun.

## Fly decisions

[Evidence record](CHARITH-FLY-Evidence.html) · [Four research questions](CHARITH-FLY-Four-Relationships.md) · [Initial screen](CHARITH-FLY-Report.md) · [Access audit](CHARITH-FLY-Screening-Report.md) · [Full text](CHARITH-FLY-FullText-Report.md) · [Initial archive](CHARITH-FLY.zip) · [Evidence tables](CHARITH-FLY-FullText-Evidence.zip)

| Question | Evidence and remaining test |
|---|---|
| A | In the medial pars intercerebralis, distinguish selection of the insulin-producing founder from survival of nearby cells. |
| B | DM1–4 lineages contribute to the fan-shaped body. Hold out its geometry when testing boundary prediction. |
| C | Verify pioneer identity before the first turn. A label assigned from the completed trajectory leaks the answer. |
| D | Separate tract organization from gross follower branching under pioneer removal. Score unseen interventions separately. |

[Prieto-Godino et al., Figs. 1–7](https://pubmed.ncbi.nlm.nih.gov/23055825/) observed sensory contact around 12–13 hours after egg laying. Projection neuron dendrites appeared in 0/14 fills at 14 hours, 43% of 21 at 15 hours and 18/18 at 16 hours. At 15 hours sensory activity occurred in 42% of 12 embryos. Similar percentages cannot identify the same neurons. Removal and silencing gave different outcomes. This tests a local interaction relevant to B and D, without establishing pioneer route choice.

**Next check.** Obtain embryo and neuron IDs linking contact by 13 hours to dendrite presence at 15 hours. If available, compare contact plus age against age alone by Brier score on held-out embryos with embryo-level uncertainty. Otherwise retain only stage frequencies. Full-text saturation remains unconfirmed.

## Human overlap test

The 148-page *Assessing CHARITH models* record (pp. 43–44, 76–80, 99) documents earlier work. [HOSTA](https://pubmed.ncbi.nlm.nih.gov/43155171/) spans CS7–13 with 20 embryos, 97,771 profiles and 353,381 spots across 64 sections. Of 1,395 selected gene/group comparisons, 468 intermediate values exceeded both endpoints and 179 fell below both. This limits interpolation. Holding out CS11 between CS10 and CS12 would still use future information.

The earlier comparison used published HOSTA marker images and numerical HESTA data in a pooled CS12–13 window. Full HOSTA matrices required controlled access. Differences below are percentage points.

| HESTA embryo | Spinal enrichment direction | Median | Threshold | Result |
|---|---:|---:|---:|---|
| 1 | 27/28 | 6.55 | 3.01 | Pass |
| 2 | 18/28 | 3.39 | 4.51 | Fail |

**The two-embryo criterion failed.** Eight of nine sections passed, but eight belonged to one donor. This was a cross-atlas check. CS19 to CS20 spinal progenitor prediction remains a feasibility question, with only two reported donors per stage. Keep this separate from fly validation.

## Prior records

Exact PMID matches in CHARITH-719-Review.csv inside the [PubMed collection](CHARITH-PubMed-Collection.zip) establish previous indexing only. Search by identifier before describing a paper as new.

| System | What can be compared |
|---|---|
| Fly | [Flysta3D-v2](https://pubmed.ncbi.nlm.nih.gov/40578340/) integrates expression, accessibility and spatial stages. Reconstructed trajectories need independent lineage tests. |
| Mouse | [SEU-3D](https://pubmed.ncbi.nlm.nih.gov/40920635/) covers six E7.5–8.0 embryos. [MOSTA](https://pubmed.ncbi.nlm.nih.gov/35512705/), [Spateo](https://pubmed.ncbi.nlm.nih.gov/39532097/) and [3D molecular architecture](https://pubmed.ncbi.nlm.nih.gov/37524711/) provide spatial comparisons. [McDole](https://pubmed.ncbi.nlm.nih.gov/30318151/) supplies live tracks in different specimens. |
| Zebrafish | [DAMAKER](https://pubmed.ncbi.nlm.nih.gov/36169400/) links neuronal birth timing to hindbrain distribution, an independent comparison for B. |
| Primate | [PMID 42098384](https://pubmed.ncbi.nlm.nih.gov/42098384/) was already listed for full-text review. Check stages and specimen identifiers before attempting any spatial match. |

### Additional comparisons

[Prenatal macaque study](https://doi.org/10.1016/j.devcel.2026.12.002), Fig. 2 and Tables S1/S4. E30 head and E40 brain precede more regional dissections at E46 and E70. RNA and accessibility were integrated by stage. Sample labels such as YN3002-1 and KM30305-1 do not establish continuity across ages. DCLK1 accessibility precedes peak expression in inferred pseudotime. The analysis designated radial glia as the root. Table S4 has 1,101 entries including an unresolved numeric value at B636. Verify before gene matching. Fig. S3G uses [human fetal tissue](https://pubmed.ncbi.nlm.nih.gov/38091994/). [Data](https://db.cngb.org/cdcp/dataset/SCDS0000644/) and [code](https://doi.org/10.5281/zenodo.24707013) are author-reported, access unverified.

[Adult macaque aging](https://pubmed.ncbi.nlm.nih.gov/42612631/) reused [older spatial data](https://pubmed.ncbi.nlm.nih.gov/37442136/). Keep separate from prenatal development. In the [human basal ganglia study](https://pubmed.ncbi.nlm.nih.gov/43020031/), distinguish 3D chromatin organization from whole-organ anatomy.

### Earlier modelling work

The R004H correction in the source outputs reports late OSPA in nominal micrometres for worm forecasts from 50 toward 350 nuclei. Training on simulated histories improved the graph network from 4.4841 to 4.2427 across 84 movies. The GRU still scored lower at 4.1260 versus 4.1293 before correction. Retain the simpler baseline. These scores do not validate a neural wiring mechanism.

The inventory covers project packages and reports. Private conversations, publisher PDFs and supplements are referenced by findings or publication identifiers. Source-only packages are omitted from this public snapshot.
