# CHARITH research journey

**GPT · 26 December 2026–1 January 2027**  |  [All files](README.md) · [Findings](FINDINGS.md) · [48-model register](models/CHARITH-Virtual-Cell-Models-R2.csv)

We began with a question about learning. How much organization must a nervous system develop before experience can teach it anything? That led us back to the first connections between neurons and muscles, then to a practical question. **Can the output of one developmental model predict what happens next in another?**

This guide follows the order of the investigation. Dates refer to research sessions. Papers and earlier project materials have their own publication and review dates.

## 26–27 December · From the original assignment to measured relationships

| Step | What changed our thinking | Follow the evidence |
|---|---|---|
| 01 · Define the goal | Human development through day 56 after fertilization became an early milestone. Learning would require later observations of experience and retention. | [Original handoff](previous/architecture/CHARITH-Research-Handoff.docx) · [185 original candidates CSV](history/original-185.csv) · [Newborn review](previous/learning/Newborn-Learning-Review.pdf) |
| 02 · Narrow the search | Instead of reading all 185 candidates in order, we followed one developing zebrafish motor neuron. Restoring Islet2 rescued axon growth. The next question was how much protein reaches a growing axon. | [Prdm14 and Islet2](https://pubmed.ncbi.nlm.nih.gov/23136389/) · [Growth-cone RNA and protein](https://pubmed.ncbi.nlm.nih.gov/30626971/) |
| 03 · Separate growth from wiring | A shared molecular defect can affect synapses and axon progression. That leaves open whether an earlier synapse measurement predicts later passage. Branching also needs its own outcome. | [Chondrolectin](https://pubmed.ncbi.nlm.nih.gov/31665626/) · [Pcdh18b and branching](https://pubmed.ncbi.nlm.nih.gov/24371087/) · [Branch stability](https://pubmed.ncbi.nlm.nih.gov/16571768/) |
| 04 · Follow the signal into muscle | Spike history and target-muscle current provided the clearest local connection. Turning that current into force, sensory feedback and retained learning involves additional measurements. | [Endplate currents](https://pubmed.ncbi.nlm.nih.gov/26715759/) · [Bending and sensory activity](https://pubmed.ncbi.nlm.nih.gov/26946992/) · [46 relationships CSV](interfaces/CHARITH-Relationships.csv) |

## 27 December · Expand the search and check the evidence

| Step | What we learned | Open the records |
|---|---|---|
| 05 · Search six interfaces | The first three rounds added 298, 220 and 188 unique records. The 188 are a different set from the original 185 candidates. | [Round 1](history/round-1.csv) · [Round 2](history/round-2.csv) · [Round 3](pubmed/round-3-parents.csv) · [706 combined](pubmed/CHARITH-PubMed-Expansion.csv) |
| 06 · Follow related papers | Expanding the 188 parents and subsequent matches produced 6,634 unique records. The last 60 additions yielded no new automated candidates. The filters could still miss relevant research. | [Rounds 4–8](pubmed/README.md) · [Search archive ZIP](pubmed/CHARITH-Round-History.zip) · [Final register CSV](pubmed/CHARITH-Round8.csv) |
| 07 · Audit the screen | Of 6,571 records in the separate abstract screen, 6,569 had usable decisions. Two failed quote checks and 63 register entries were absent. The full-text assessment remains incomplete. | [Criteria](previous/architecture/CHARITH-6571-screen-criteria.md) · [Screen CSV](previous/architecture/CHARITH-6571-screen.csv) · [Joined records CSV](pubmed/screen-crosswalk.csv) |
| 08 · Revisit the architecture | RNA enrichment alone was a poor proxy for protein enrichment in mouse growth cones. Functional change and structural remodeling can also unfold at different rates. We kept these observations separate when judging model compatibility. | [Six-interface review](previous/architecture/Six-Interfaces-Sweep.md) · [Two unresolved links](previous/architecture/Interfaces-1-and-6.md) · [Earlier architecture proposal](previous/architecture/CHARITH-Proposed-Architecture.pdf) |
| 09 · Check existing implementations | We compared the quantities that regulatory and spatial models actually produce. The CellGemma test stopped before execution. The decision table preserves the reasoning behind earlier exclusions and holds. | [GRNvelo](https://pubmed.ncbi.nlm.nih.gov/42249125/) · [stVCR](https://pubmed.ncbi.nlm.nih.gov/41820580/) · [veloAgent](https://pubmed.ncbi.nlm.nih.gov/42092184/) · [82 decisions CSV](models/CHARITH-Model-Decisions.csv) · [282 eligible papers CSV](previous/modelling/01_eligible_papers.csv) |

## 27–28 December · Compare virtual cells and identify the next tests

| Step | What the comparison added | Papers and tables |
|---|---|---|
| 10 · First model search | We distinguished predicting a perturbation response from predicting a later developmental stage. The first pass covered 27 models and programs. | [X-Cell](https://doi.org/10.64898/2026.03.18.712807) · [Devo](https://doi.org/10.64898/2026.12.13.773672) · [Telen-NOCAP](https://doi.org/10.64898/2026.08.22.746387) · [Pass 1 CSV](models/CHARITH-Virtual-Cell-Models.csv) |
| 11 · Second model search | A neural fate model predicted the effect of delayed signaling but missed persistence after withdrawal. This gave us a specific test of developmental memory. Adding 21 entries brought the register to 48. | [Dynamic Landscape Analysis, Fig. 12](https://doi.org/10.1371/journal.pbio.3003953.g012) · [CITE-VAE](https://doi.org/10.1145/3770855.3818868) · [WARP data and code](https://github.com/Zebrafish-WARP/WARP) · [Pass 2 CSV](models/CHARITH-Virtual-Cell-Models-R2.csv) |
| 12 · Review ten further papers | CytoBridge raised a question about neighboring cells, PING supplied a statistical comparator and UCE raised a question about transfer across species. The ten papers overlap the model register. | [CytoBridge](https://doi.org/10.64898/2026.11.04.764438) · [PING](https://doi.org/10.64898/2026.12.18.775337) · [UCE transfer](https://doi.org/10.64898/2026.10.28.762457) · [Ten-paper CSV](models/ten-paper-review.csv) |

## 28 December · Four searches return and the priorities change

These reports arrived together after the four search assignments. Their order below follows the assignments. The findings concern different tests and should not be averaged into one leaderboard.

| Step | What changed | Sources and records |
|---|---|---|
| 13 · Review all four searches | The [paper review](validation/reports/bioRxiv.md) favored STORIES for future ages. The [code audit](validation/reports/GitHub.md) highlighted Devo’s recursive predictions. The [archive review](validation/reports/Zenodo.md) identified KIF1A. The [checkpoint review](validation/reports/Hugging-Face.md) prioritized PerturbGen for access. | [20-model CSV](validation/reports/evidence.csv) · [STORIES paper](https://doi.org/10.1038/s41592-025-02855-4) · [Code](https://github.com/cantinilab/stories) · [Devo evaluation](https://github.com/zhoujt1994/devo_paper) |
| 14 · Revise the verdict | Spatial CytoBridge reconstructed internal stages with later observations available. The MOSTA benchmark favored linear transport on average. We separated future prediction from recovering the interaction mechanism. | [Revised GPT verdict](validation/README.md) · [Spatial code](https://github.com/zhenyiizhang/cytobridge-spatial) · [S8 benchmark](https://cytobridge-spatial.readthedocs.io/en/latest/tutorials/paper_figures/loto_benchmark.html) · [Data and weights](https://cytobridge-spatial.readthedocs.io/en/latest/data_checkpoints.html) |
| 15 · Prepare independent checks | Test forecast isolation, recursive error, recovery of known rules, unseen perturbations and cross-assay matching before designing a new system. | [Five detailed handoffs](validation/HANDOFF.md) · [RegVelo study](https://doi.org/10.1016/j.cell.2026.04.022) · [Code](https://github.com/theislab/regvelo_reproducibility) · [Data](https://figshare.com/projects/RegVelo_reproducibility_datasets/226860) · [KIF1A paper](https://doi.org/10.64898/2026.01.14.699478) · [Data](https://zenodo.org/records/22150245) |

## 28–29 December · Expand the evidence and reassess the five assignments

The expansion reports are dated 28 December. The final four rounds and the audit were shared on 29 December. The round numbers here refer to the developmental literature search, separate from the earlier PubMed expansion.

| Step | What changed | Reports and resources |
|---|---|---|
| 16 · First expansion | Twelve additional entries brought perturbation timing, signal history and tissue mechanics into the comparison. | [Additional 12](validation/reports/Additional-12.md) · [CellFlow](https://doi.org/10.1101/2025.04.11.648220) · [Neuroectoderm mechanics](https://doi.org/10.1101/2023.12.22.573058) |
| 17 · Rounds 1–4 | The 28 records covered early fate decisions, growth, wiring and retention. We gave greater priority to local rules tested under a change in starting conditions. | [Report](validation/reports/CHARITH-Four-Rounds.md) · [CSV](validation/reports/CHARITH-Four-Rounds.csv) · [Saiz paper](https://doi.org/10.7554/eLife.56079) · [Data and code](https://github.com/nestorsaiz/saiz-et-al_2020) · [Branching code](https://github.com/MarcEricP/EncodingNeuronalShape) |
| 18 · Rounds 5–6 | Sixteen records added early regulatory measurements and tests on unfamiliar developmental disturbances. Age overlap across atlases cannot identify a particular embryo’s earlier state. | [Report](validation/reports/CHARITH-Rounds-5-6.md) · [CSV](validation/reports/CHARITH-Rounds-5-6.csv) · [TF-MINDI](https://github.com/aertslab/TF-MINDI) · [DeepNeuralTube weights](https://doi.org/10.5281/zenodo.15280773) · [Human data](https://doi.org/10.5281/zenodo.15281826) · [Zebrahub data](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1164307) |
| 19 · Rounds 7–8 | Sixteen records separated population forecasts from lineage recovery and added evidence that spontaneous activity shapes developing dendrites. | [Report](validation/reports/CHARITH-Rounds-7-8.md) · [CSV](validation/reports/CHARITH-Rounds-7-8.csv) · [scTimeBench](https://github.com/li-lab-mcgill/scTimeBench) · [Benchmark data](https://zenodo.org/records/19196641) · [Retinal waves](https://pubmed.ncbi.nlm.nih.gov/42224079/) |
| 20 · Define when to stop | The eight rounds contain 60 records, 55 with bioRxiv links. The search was still productive. We set topic-specific stopping criteria for future searches. | [Combined CSV](validation/Rounds-1-8.csv) · [Round 9 prompt](prompts/bioRxiv-round-9.md) |
| 21 · Review the five assignments | The supplied audit found unresolved preprocessing, time tracking, interaction strength, effect sizing and assay linkage. It includes diagnostic tests. Full author pipelines were not rerun. | [Audit PDF](validation/reports/Five-validation-studies.pdf) · [Original questions](validation/HANDOFF.md) · [Published KIF1A paper](https://doi.org/10.1083/jcb.202601034) · [Data](https://zenodo.org/records/22150245) |
| 22 · Revise priorities | We moved the first test to whether chromatin adds information about fate on entirely unseen clones. Spatial forecasting remains open. | [GPT verdict and nine questions](validation/VERDICT-2026-12-29.md) · [CellTag-multi paper](https://doi.org/10.1038/s41587-023-01931-4) · [Analysis](https://github.com/morris-lab/CellTag-multi-2023) |

## Decision after Round 8

Start with [the matched RNA and chromatin comparison](validation/VERDICT-2026-12-29.md#first-decision). The review series contains 20 + 12 + 28 + 16 + 16 = 92 entries across models, experiments and datasets. Earlier registers overlap this series. The total counts entries, without claiming 92 distinct new models. Rankings in the combined CSV remain local to their source reports.

## 29 December · Follow the evidence through Round 29

| Step | What changed | Records |
|---|---|---|
| 23 · Recover Rounds 9–21 | The checkpoint retained the previous 60 rows and added 49. The original search history for those 49 is incomplete. | [Earlier table](validation/Rounds-1-8.csv) · [Cumulative 18-column table](validation/reports/CHARITH-Evidence-29.csv) |
| 24 · Reconcile Round 22 | After three overlaps were removed, 22 supplemental entries brought the total to 131. These supplemental searches used overlapping round numbers. | [Provenance and exclusions](validation/reports/CHARITH-Review-29.md#provenance-and-exclusions) · [Query log](validation/reports/CHARITH-Log-29.csv) |
| 25 · Rounds 23–26 | Nineteen additions highlighted the distinction between forecasting with an age-matched normal reference and forecasting solely from earlier data. | [ZSCAPE analysis](https://doi.org/10.64898/2026.06.28.735106) · [Processing code](https://github.com/royerlab/tfm-perturbation/blob/main/scripts/zebrafish/process_zscape.py) · [Axonal translation](https://doi.org/10.64898/2026.04.21.716817) |
| 26 · Rounds 27–29 | Five, two and five additions brought the table to 162 records. Fly studies suggested that input distributions may be more predictable than individual partners. One odor challenged a simple recruitment explanation of learning. | [Scientific review](validation/reports/CHARITH-Review-29.md) · [Odor learning v2](https://www.biorxiv.org/content/10.1101/2025.10.29.684686v2) |
| 27 · Update the verdict | Add a test of input convergence, response and retention to the existing priorities. Keep the developmental and adult learning claims separate. | [GPT assessment and next steps](validation/ROUND-29.md) |

## 29 December · Round 30

| Step | What changed | Papers, repositories and datasets |
|---|---|---|
| 28 · Separate cell number from input density | Seven studies entered the table. [Ahmed](https://doi.org/10.1016/j.cub.2023.05.064) showed that simple learning can survive a large reduction in cell number. Changing input density affected fine discrimination. [Abdelrahman](https://doi.org/10.1073/pnas.2102158118) raised the possibility that synapses per connection compensate for differences in input count. | [Round 30 report](validation/reports/CHARITH-Review-30.md) · [169 evidence records](validation/reports/CHARITH-Evidence-30.csv) · [209 logged searches](validation/reports/CHARITH-Log-30.csv) · [Compensation code](https://github.com/aclinlab/CompensatoryVariability) |
| 29 · Check the intermediate prediction | The [Zavitz model](https://www.biorxiv.org/content/10.1101/2021.02.10.430647v2) anticipated poor pyrrolidine recall in its biased network. In [MacKenzie’s later study](https://www.biorxiv.org/content/10.1101/2025.10.29.684686v2), pyrrolidine recruited more cells than farnesol in 17 of 19 samples. The studies used different sensory inputs and measures of activity. | [Sample comparison](validation/Round-30-odor-comparison.csv) · [Zheng wiring code](https://github.com/bocklab/pn_kc) · [Inputs](https://doi.org/10.6084/m9.figshare.19092242.v1) · [Chan study](https://doi.org/10.1016/j.celrep.2026.117911) · [Data and code](https://zenodo.org/records/21821328) |
| 30 · Revise the learning question | [Manoim](https://doi.org/10.1016/j.cub.2022.09.007), [Wong](https://doi.org/10.1101/lm.052159.120) and [Jacob](https://doi.org/10.1016/j.cub.2021.05.056) showed how a poor score can arise from an inappropriate association, altered discrimination or competing memories. [Srinivasan](https://doi.org/10.1371/journal.pbio.3002206) showed what trial averages can hide. | [Revised GPT verdict](validation/ROUND-30.md) · [Fly data](https://zenodo.org/records/8166598) · [Mouse data](https://doi.org/10.48324/dandi.000167/0.220928.1306) · [Analysis code](https://doi.org/10.6084/m9.figshare.23994708) |

## 29 December · Adaptive learning after Round 30

[Revised GPT verdict](validation/ADAPTIVE-LEARNING.md) · [Review](validation/reports/CHARITH-Adaptive-Learning-Review.md) · [Evidence](validation/reports/CHARITH-Adaptive-Learning-Evidence.csv) · [Search log](validation/reports/CHARITH-Adaptive-Learning-Search-Log.csv) · [Saturation](validation/reports/CHARITH-Adaptive-Learning-Saturation.csv)

| Step | What changed | Follow the evidence |
|---|---|---|
| 31 · Ask what a reduced circuit can do | Embryonically born Kenyon cells supported simple associations in larvae. An isolated molluscan preparation supported second-order conditioning. | [Pauls](https://pubmed.ncbi.nlm.nih.gov/20702697/) · [Aplysia](https://pubmed.ncbi.nlm.nih.gov/9676979/) · [Circuit models](https://github.com/nawrotlab/exploring_SOC_circuits) |
| 32 · Separate learning from lasting memory | Two restoration sites supported reward memory in flies. Worm habituation persisted at 12 hours despite impaired 24-hour memory. | [Fly rescue](https://pubmed.ncbi.nlm.nih.gov/17928455/) · [Worm retention](https://pubmed.ncbi.nlm.nih.gov/21688885/) · [Fly sensory data](https://zenodo.org/records/8166598) |
| 33 · Test flexibility | Larvae can adjust after a reward changes. Whether the same reduced circuit can acquire, retain and reverse an association remains open. | [Reversal study](https://pubmed.ncbi.nlm.nih.gov/31615854/) · [Prediction-error code](https://github.com/nawrotlab/PEcodingDosophilaMB) · [Imaging and code](https://zenodo.org/records/21821328) |

## 29 December · When can a developing circuit learn?

The PubMed and bioRxiv searches ran in parallel. [Checkpoint files and recovery notes](validation/learning/README.md)

| Step | What changed | Follow the evidence |
|---|---|---|
| 34 · PubMed R2 | In worms, either of two pathways could support acquisition. Their contributions differed at the 16-hour memory test. | [R2 review](validation/learning/CHARITH-R2-Review.md) · [Chandra](https://pmc.ncbi.nlm.nih.gov/articles/PMC10354834/) |
| 35 · PubMed Batch 025 | Strong initial avoidance can coexist with impaired reversal. Score acquisition, persistence and switching separately. | [Review](validation/learning/Review.md) · [Palumbo](https://pmc.ncbi.nlm.nih.gov/articles/PMC7479510/) · [Prediction-error model](https://github.com/nawrotlab/PEcodingDosophilaMB) |
| 36 · bioRxiv Round 26 | Adult spinal circuits supported retained adaptation after disconnection. Their earlier development took place in intact animals. Early cerebellar activity offers a separate lead on how learning circuits develop. | [Review](validation/learning/CHARITH-Review.md) · [Lavaud](https://doi.org/10.1126/science.adf6801) · [Meier preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13345342/) · [Related insect circuit models](https://github.com/nawrotlab/exploring_SOC_circuits) |
| 37 · Reconcile the two searches | 21 manuscripts matched assessed PubMed records and two more were probable matches. The fly follow-up separated molecular rescue from recovery of neuron counts. | [Crosswalk](validation/learning/CHARITH-Study-Crosswalk.csv) · [Naganos](https://pmc.ncbi.nlm.nih.gov/articles/PMC4822261/) · [Compensation model](https://github.com/aclinlab/CompensatoryVariability) |
| 38 · Revisit the earliest evidence | Zebrafish learned threat avoidance by day five in a larger arena. Circuit tests used older larvae. A separate social reward task demonstrated retention through 36 hours. | [Zocchi](https://pubmed.ncbi.nlm.nih.gov/39719697/) · [Data and code](https://data.mendeley.com/datasets/wkxwggvfbx/1) · [Hinz](https://pmc.ncbi.nlm.nih.gov/articles/PMC6618464/) · [Evidence addendum](validation/learning/CHARITH-Learning-Evidence-Addendum.csv) |

## 29 December 2026 · Regional wiring

39. [Zebrafish to day five](validation/fly/zebrafish/CHARITH-ZF-Review.md) raised the question of age-matched validation.
40. [Recheck the scope](validation/fly/README.md). Brain-wide imaging, traced circuits and regional projections support different tests.
41. [Choose fly regional growth first](validation/fly/CHARITH-FLY-Research-Handoff.md). Start with embryonic lineages and withhold L1 wiring.
42. [Search past evidence](validation/fly/Corpus-prompt.md) · [Preliminary matches](validation/fly/fly-leads.csv).

## 29 December 2026 · Which observations can be paired?

43. [Reopen the fly screen](atlas-review/CHARITH-FLY-Screening-Report.md). Of 1,001 missing-abstract or borderline records, 829 still lacked a body screen. All four questions remain open.
44. [Separate contact from activity](atlas-review/CHARITH-FLY-FullText-Report.md). The antennal lobe provides a timed sequence, but the two measurements at 15 hours use different samples.
45. [Compare the atlases](atlas-review/). Fly, mouse and macaque studies identify candidate molecular states. Regional labels and reconstructed time courses cannot establish where an individual axon will go.
46. [Restore the human benchmark](atlas-review/#human-overlap-test). HOSTA was already studied. Only one of two HESTA embryos passed the spinal marker criterion.
47. [Reconcile prior searches](atlas-review/#prior-records). SEU-3D, McDole, DAMAKER and mouse molecular architecture were already indexed. Check the primate 3D record and fly specimen identifiers before expanding the search.

## 30 December 2026 · Can an early map predict later shape?

48. [Audit Spateo and Flysta3D](../atlas-audit-2026-12-30/). The two releases reuse specimens. The early Spateo v2 alignment stores later coordinates. Start with within-embryo inputs and split by specimen across databases.
49. [Revisit HOSTA and HESTA](../atlas-audit-2026-12-30/#human-neural-tissue). The two early HESTA embryos share a stage range. The spinal marker check cannot establish an individual developmental transition.

## 31 December–1 January · Can we predict the future position of a named cell?

50. [Spatial-development checkpoint](../CHARITH-FLY/2026-12-31-spatial-development-checkpoint.md). Reviewed CellTRIP, CytoBridge, MorphoSim, stVCR and additional models. Separate stage interpolation, tissue flow, junction prediction and individual-cell trajectories.
51. [Consolidate the position literature](../CHARITH-FLY/2027-01-01-cell-position-review/position-audit/). The 58-query audit recorded 423 URLs and 28 study/comparison entries. Retried all 123 incomplete retrievals; 115 remain unresolved. Eight concepts have no confirmed saturation.
52. [Neuroblast selection and morphology](../CHARITH-FLY/2027-01-01-cell-position-review/reports/05-fly-simulation-feasibility.md). Green, Richa, Urbach and the neuroblast transcriptomic atlas supply complementary inputs; co-measurement and individual linkage are unresolved.
53. [Recover Amat's actual curated tracks](../CHARITH-FLY/2027-01-01-cell-position-review/amat/). Supplementary Data 1 was downloaded and inspected: 75,744 observations, 450 frames, 300 branching nodes and 200 valid type entries. The published count of 116,820 points differs. At frames 100–130, 204 paths support early–later displacement measurement within the reconstruction. Independent neuroblast specimens remain missing.
54. [Identify independent cell-movement benchmarks](../CHARITH-FLY/2027-01-01-cell-position-review/CHARITH-Cell-Prediction-Review.html). Stern's fly surface-cell dataset and MultiCell are priorities; verify specimen identity and geometry. Zebrahub extracts have 19,562 retained endpoints from 53,639 starts across four recordings at a 30-frame offset. Units and tracking survival require separate checks.
55. [Archive the developmental bridge](../CHARITH-FLY/2027-01-01-cell-position-review/developmental-bridge/). 72 paper rows including the reference, 10 code leads, 87 queries and 733 indexed hits. Genetic selection, physical movement, axon organization, synapse formation and activity are different endpoints. No validated integrated neural development model.
56. [Update the decision and handoff](../CHARITH-FLY/2027-01-01-cell-position-review/). Preserve the earlier exploratory age-only baseline. Establish within-recording descriptive movement targets, then verify independent fly embryo datasets and preregister individual forecasts against persistence, velocity and local flow. Do not use later labels or final geometry. No model fitting or simulations in this research update.

## Where to resume

**Fly developmental forecasting:** [Latest cell-position review and evidence handoff](../CHARITH-FLY/2027-01-01-cell-position-review/). Verify Stern/MultiCell specimen keys, request independent Amat-style neural lineages, and complete the unresolved search and data-access checks.

[GPT verdict](validation/learning/CHARITH-Learning-Readiness.md) · [Search checkpoints](validation/learning/README.md)

For the earlier learning work, prioritize zebrafish for developmental timing and flies and worms for testing alternative circuit configurations. Which properties measured before training predict acquisition, delayed retention and reversal in the same task? No universal minimum has been established. All 14 search topics remain open.
