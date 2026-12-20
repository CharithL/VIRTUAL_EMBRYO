# CHARITH R003 research prompt · Find an independent test of fly neural development

Act as a developmental neuroscientist and research data curator. Search the literature and public data repositories through the date of your search. **Find the strongest unused measurements that could test whether biological information improves a forecast of a developing fly circuit beyond a straight line.** Give a decision based on accessible data. This is a data discovery and feasibility review only. Do not train models, score candidates, reveal reserved outcomes, contact authors or publish anything.

## Start from the experiment we already ran

Read the [R002 results](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/0719bc60c6028d5bb0d689081f0dd5cd236fbb0f/experiments/r002_fly_forecast/results) and [input manifest](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/0719bc60c6028d5bb0d689081f0dd5cd236fbb0f/experiments/r002_fly_forecast/manifest.json).

R002 used 68 different Drosophila brains from Dombrovski et al., Fig. 3e. We estimated mean 3D overlap volume (µm³) between LPLC2 axons and giant fiber dendrites in wild-type and DIP-ε-null flies. We used 48 and 72 hours after puparium formation (h APF) to forecast 96 h. The straight line scored 17.52 µm³ mean absolute error across the two group means. All four models missed the decline in the null group. **All 68 observations have been used.** The published direction of change is known. Test competing explanations for the miss, including measurement variation and differences between cohorts. Do not assume the decline proves synapse loss.

## Find observations in this order

1. **Independent replication.** Prioritize a separate cohort with the same circuit, assay, both genotypes, two early ages and at least one later age. The ideal replication has 48, 72 and 96 h plus 84 h. Search adjacent ages and additional time points without requiring an exact match. A new 96 h cohort can test transfer of a forecast from R002 even without new early measurements. Label that separately.
2. **Timing of the change.** Seek independent observations between 72 and 96 h, especially 84 h, and repeated live imaging of the same identified neurons. Distinguish a forecast based only on earlier information from interpolation with a known later endpoint. A newly located 84 h measurement after seeing the 96 h pattern is a retrospective check.
3. **Independent perturbations.** Find separate rescue, knockdown, altered expression or LC4 removal cohorts. Check whether controls were reused. A single endpoint can challenge a molecular prediction. Require a time series to assess a growth rate.
4. **Alternative benchmarks.** If the exact circuit lacks data, rank other fly visual circuits with measured developmental events. Prioritize R7 photoreceptors. Treat evidence from another circuit or species as a separate benchmark or a source of hypotheses. Never copy its numerical rates into LPLC2 without supporting evidence.

## Audit the four candidate mechanisms

| Candidate | Evidence to locate | What would still be missing? |
| --- | --- | --- |
| Molecular recognition and expression | Dpr13 in LPLC2 and DIP-ε in the giant fiber, by age, genotype, visual position and assay. Find corresponding later structural measurements. | Determine whether expression and outcomes link by neuron, animal, cohort or age alone. A gene label or position average cannot establish individual prediction. |
| Synapse formation and elimination | Time-resolved appearance, stabilization and loss of identified contacts or synapses. Record validation of any fluorescent marker against actual synapses. | A net change cannot distinguish formation from loss. Keep membrane overlap, presynaptic puncta, EM synapse counts and activity separate. |
| Competition for space | LC4 and LPLC2 occupancy, arrival timing, available dendritic area, controls and perturbation outcomes on the same giant fiber. | Record whether the design separates competition from a change in total dendritic size or timing. |
| Changing developmental rates | Multiple ages before and after the proposed change, staging precision, sample sizes and measurement repeatability. | Specify which ages estimate a change in rate and which can remain untouched for evaluation. |

## Search beyond abstracts

Start with these leads and follow citations in both directions, including later versions, corrections, supplementary files, lab repositories and theses.

- [Dombrovski et al.](https://doi.org/10.1038/s41586-025-09037-4) and the [source ZIP](https://pmc-oa-opendata.s3.amazonaws.com/PMC12350164.1/41586_2025_9037_MOESM4_ESM.zip). Audit Fig. 3c, 3f–g and Extended Data Fig. 7 against Fig. 3e for shared animals, controls, units and stage labels. The combined and figure-specific workbooks duplicate observations.
- [GSE291561](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE291561) and [GSE142787](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE142787). Verify developmental identity, stage, pooling and position from actual metadata.
- [McFarland et al., Fig. 2G](https://elifesciences.org/reviewed-preprints/96223v1). Look specifically for the numerical measurements behind the plot. Colocalized pixels need a separate comparison unless conversion to volume is independently validated.
- [Özel et al.](https://doi.org/10.1016/j.devcel.2019.06.014) and [the R7 follow-up](https://doi.org/10.1038/s41467-020-14781-4). Look for reusable event tracks, timestamps and axon IDs.

Search PubMed, Europe PMC, bioRxiv, FlyBase, Virtual Fly Brain, GEO, BioImage Archive, IDR, Zenodo, Dryad, Figshare, OSF and GitHub as appropriate. Try each synonym separately if indexing is sparse.

- `("LPLC2" OR "lobula plate lobula columnar 2") ("giant fiber" OR "giant fibre" OR DNp01) (APF OR hAPF OR pupal OR metamorphosis)`
- `("DIP-epsilon" OR "DIP-ε" OR Dpr13) LPLC2 (rescue OR RNAi OR overlap OR "source data")`
- `LC4 LPLC2 ("physical occupancy" OR competition OR ablation) ("84 h" OR colocalization OR "raw data")`
- `Drosophila ("R7" OR LPLC2) ("time lapse" OR "live imaging") (synaptogenesis OR turnover OR filopodia) dataset`

## Verify before recommending

Open the actual files where permitted. Record the accession, stable URL, file, sheet or image series, column names, units, sampling times, number of independent animals per condition and age, repeated measurements, sex, temperature, stage convention, batch, linkage keys, access terms, license and checksum if downloaded. Count independent flies separately from cells, hemispheres, sections and frames. Record unknowns explicitly. Check overlapping IDs, matching control values, shared source accessions and methods. Separate a new file from a new cohort. Flag any labels derived from the connectivity being predicted.

For candidate holdouts inspect schema, counts and provenance without reporting the target values. If the outcomes have already been seen, disclose this and label the study retrospective. Distinguish verified numerical data, raw images requiring segmentation, request-only material, inaccessible records and plot-only evidence. Never fabricate rows or infer independence from missing IDs.

## Return a decision and reusable evidence

1. Open with a verdict for each mechanism and for the combined model. Use **ready for independent evaluation**, **exploratory only** or **insufficient evidence**. Name the strongest dataset and the largest remaining gap.
2. Provide a ranked dataset inventory in CSV and a search log with exact queries, dates, links and rejection reasons. Give an exact file and table locator for each affirmative claim.
3. Provide a parameter table linking each proposed model term to measured quantities, units, uncertainty, relevant ages and source. Mark inferred, assumed and unidentifiable parameters. Explain what additional observation would distinguish competing explanations.
4. Propose the smallest fair comparison. Specify the input cutoff, target, split by animal or study, baselines, one added mechanism at a time and a decision criterion. Recompute the straight-line baseline on the same new observations. The earlier 17.52 µm³ is historical context, not a universal threshold.
5. If no direct replication is ready, say exactly which rows or metadata are missing, give the best alternative, and draft a short unsent data request to the appropriate authors. State what new evidence would change the verdict.
