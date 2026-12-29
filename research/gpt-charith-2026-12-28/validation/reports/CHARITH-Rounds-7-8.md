# CHARITH | Rounds 7 and 8
28 December 2026 • Targeted search • 16 additional studies

Rank reflects relevance and ability to discriminate assumptions, not a common accuracy scale. The first ten are priorities. The paired CSV uses the earlier column layout with one combined ranking. ? means unverified, including trained weights. A dash indicates journal-only review. Repository names are leads, not installation checks. Review covered relevant full-text passages, not replication or a complete supplement and code audit. No abstract-only records counted.

## Search log
- Round 7. Expanded from scNODE, RegVelo and temporal benchmarks into single-cell forecasting, withheld time points, lineage tracing, sister cells, multimodal fate prediction and clone leakage. Followed scTimeBench to scIMF, LARRY to scDiffEq and CellTag-multi to the group-split reanalysis.
- Round 8. Expanded from retinal waves, connectivity and prediction to direction bias, starburst dendrites, pre-eye-opening orientation maps, auditory deprivation, spinal recruitment, coiling and twitch-dependent learning. Compared ferret and tree shrew results and contrasted retinal simulations with mouse experiments.
- Screened bioRxiv and indexed journal records, including publication and revision searches. Checked against the prior CHARITH lists by study and identifier. Counted journal and preprint together. No confirmed withdrawal or correction surfaced in the records inspected. Version coverage is incomplete and the CSV identifies the text assessed. Search date does not guarantee indexing through that date.

## Interpretation
The strongest temporal comparison here is zebrafish population RNA. Use the terminal split to judge future prediction. The hard score mixes interpolation with extrapolation. Neither establishes that two same-age embryos can be distinguished. The clone audit concerns transfer to new clones. A within-embryo split can still answer a within-embryo question.

The spinal recordings overlap the ages of earlier zebrafish RNA resources, but age matching does not give paired measurements. None of these papers validates a continuous human trajectory through day 56, individual growth-cone paths through mature connectivity, or retained learning in an animal predicted from embryonic measurements.

## Ranked reading list
1. **scIMF** (round 7) Can population interactions improve later RNA prediction over scNODE? Hard W1/W2 12.92/15.77 lower is better. Training-only 2000 variable genes and 50 PCs. Mixed score includes interpolation. No embryo holdout established.  [Journal](https://doi.org/10.1371/journal.pcbi.1013916)

2. **CellTag-multi** (round 7) Does chromatin reveal fate information missing from RNA? 86.5% accuracy Fig 2m. Sibling pairing, neighbor imputation and feature selection not verified fold-local. Majority clone label. [Preprint](https://www.biorxiv.org/content/10.1101/2022.10.23.512790v1) [Journal](https://doi.org/10.1038/s41587-023-01931-4)

3. **Group leakage audit** (round 7) Does apparent generalization survive withholding the biological unit? Reprogramming 70.92% random vs 55.78% grouped. Blood 72.54% vs 71.94%. Shared labels cross random folds. RNA audit does not rescore multimodal CellTag. Feature isolation unresolved. [Preprint](https://www.biorxiv.org/content/10.64898/2026.09.09.750484v1) 

4. **PhyloFM** (round 7) Do lineage-aware RNA paths agree with independent protein reporters? 63 usable genes, median Pearson r 0.75, 67% above 0.6. Bounded lag alignment and usable gene filter condition score. No withheld terminal stage. [Preprint](https://www.biorxiv.org/content/10.64898/2026.07.29.741462v1) 

5. **Embryonic spinal recruitment** (round 8) Does birth order constrain which spinal neurons enter early activity patterns? 34.5 ± 8.9% active over 10 min, descriptive. No blind forecast or matched RNA specimens. [Preprint](https://www.biorxiv.org/content/10.1101/2024.08.27.609675v2) 

6. **Retinal wave pretraining** (round 8) Can structured spontaneous activity accelerate later visual learning? Early advantage across RNN, LSTM and GRU. Direction bias added little. Synthetic transfer. No animal retention test or verified split-local preprocessing. [Preprint](https://www.biorxiv.org/content/10.1101/2024.06.15.599143v1) [Journal](https://doi.org/10.1371/journal.pcbi.1012830)

7. **Starburst dendrite growth** (round 8) Does directional activity shape dendritic asymmetry? P9–11 nasal length advantage lost in mutants. Intrinsic mutant effects possible. No withheld intervention. [Preprint](https://www.biorxiv.org/content/10.64898/2026.02.02.701812v1) [Journal](https://doi.org/10.1016/j.celrep.2026.117476)

8. **Sunbear** (round 7) Can measured RNA recover unobserved chromatin at the same stage? Authors report trends for >99.9% of peaks Fig 4C, not cell accuracy. Uses target-stage RNA. Peak selection independence unclear. No E8.25 hindbrain ATAC truth. [Preprint](https://www.biorxiv.org/content/10.1101/2024.03.03.583179v1) 

9. **scTimeBench** (round 7) Does good population forecasting imply correct ancestry? Nine methods. scIMF first for forecasting, many struggled against lineage correlation baseline. 2000 genes per dataset, training-only selection unclear. Stage holdout need not isolate donors. [Preprint](https://www.biorxiv.org/content/10.64898/2026.03.16.712069v1) [Journal](https://doi.org/10.1093/bioinformatics/btag414)

10. **Ferret cortical maps** (round 8) Does spontaneous spatial structure anticipate visual organization? 4/5 points above surrogate threshold p<0.05. Later tuning enters prediction. No independent animal forecast. [Preprint](https://www.biorxiv.org/content/10.1101/335828v1) [Journal](https://doi.org/10.1038/s41593-018-0247-5)

11. **scDiffEq** (round 7) How much does pathway knowledge improve transfer between wells? 53.3% vs 52.5% over five seeds. Separate interpolation distance 24.56. Day 6 informs interpolation. Clone overlap and gene isolation unclear. v2 located, numbers from v1. [Preprint](https://www.biorxiv.org/content/10.1101/2023.12.06.570508v1) 

12. **LARRY sister comparison** (round 7) How much fate information is missing in a single early RNA snapshot? Early neural network 26% less accurate by authors’ wording. Comparator sees future information. Fold-specific selection unclear. [Preprint](https://www.biorxiv.org/content/10.1101/467886v2) [Journal](https://doi.org/10.1126/science.aaw3381)

13. **Stage-specific spinal circuits** (round 8) Can specified circuit changes account for the motor sequence? About 1 s single coils and 20–60 Hz swimming. Stage circuitry supplied. No unseen stage test. [Preprint](https://www.biorxiv.org/content/10.1101/2021.02.10.430671v2) [Journal](https://doi.org/10.7554/eLife.67453)

14. **Fetal twitch learning** (round 8) Can movement feedback selectively strengthen matching connections? At 10% force and probability 0.1 matching weights strengthened. No held-out animal or long-term behavioral test. [Preprint](https://www.biorxiv.org/content/10.1101/2021.05.18.444712v1) [Journal](https://doi.org/10.1152/jn.00242.2021)

15. **Tree shrew orientation maps** (round 8) Does early organization anticipate all orientations equally? Cardinal p<0.001, 45 degrees p=0.09, 135 degrees p=0.02. Later map used in analysis. No blind map forecast. [Preprint](https://www.biorxiv.org/content/10.1101/2025.07.09.663735v1) 

16. **Prehearing auditory organization** (round 8) Can coarse sensory maps persist despite impaired hearing? Initial organization largely preserved with slight shift for loud stimuli. No blinded prediction or demonstration of normal hearing. [Preprint](https://www.biorxiv.org/content/10.1101/2022.11.01.514787v1) [Journal](https://doi.org/10.1371/journal.pbio.3002160)
