# Which features of a learning circuit can development specify?

**CHARITH research checkpoint • 29 December 2026 • Search incomplete**

## Lead finding • Wiring, recruitment and retained learning

The [revised study of odor learning, Fig 5](https://www.biorxiv.org/content/10.1101/2025.10.29.684686v2.full.pdf) is the most direct link found in this search between connectivity bias and later performance. Its earlier title, *Connectivity biases generate a learning hierarchy in the Drosophila mushroom body*, refers to the same work. It contributes one record.

The investigators compared six odors in adult fruit flies. They related the anatomical representation of olfactory inputs to the number of responding Kenyon cells, which are neurons in the fly learning circuit. They tested learned preferences 30 minutes and 24 hours after reward or punishment training. Broader neural recruitment generally accompanied stronger memory. **Pyrrolidine was the exception.** It recruited many cells despite sparse input from its proposed pathway and did not support learning in the tested paradigms. Correlations strengthened when it was excluded.

This result links several levels of observation, but it leaves several interpretations open.

- Six odor identities provide limited evidence for generalization, even if many flies were measured. The reported high and low recruitment ranges should not be used as universal thresholds.
- The anatomical and physiological observations do not constitute a blinded prediction of individual flies. Odor identity, salience and input recruitment change together. An additional circuit gate is plausible but unproven.
- A strong 24-hour preference can reflect initial acquisition and subsequent retention. The group association does not isolate forgetting rate.
- [Calyx remodeling](https://doi.org/10.1016/j.celrep.2021.108871) indicates that learning itself can change input contacts. Adult connectivity alone cannot reveal which features were present before experience.
- [Filopodial dynamics](https://doi.org/10.1038/s41467-020-14781-4) provide a complementary developmental constraint. Close proximity can permit a contact while its lifetime determines whether it has the opportunity to stabilize.

**Bottom line for CHARITH.** The evidence is compatible with inherited constraints on input availability and convergence, local variation in partner identities, and experience-dependent changes in later plasticity. No study assessed here follows the same individual from genetic state through wiring to retained learning in a human newborn.


## Highest-priority evidence

The most informative result for CHARITH is that **the distribution of inputs to a learning circuit can be more reproducible than the individual connections**. The strongest linked evidence here comes from fly olfaction. A Kenyon cell is a neuron in a learning center called the mushroom body. It samples signals from incoming projection neurons. The studies distinguish how many inputs it receives, which inputs are physically accessible, and which partners it actually contacts.

| Rank | Observation | What it changes |
|---|---|---|
| 1 | [Spatial constraints, Fig 3](https://www.biorxiv.org/content/10.1101/2024.07.17.603956v1) and [structured sampling](https://doi.org/10.1016/j.cub.2022.06.031) | Some food-related inputs converge more than global random sampling predicts. Conditioning on local availability, cell subtype and developmental origin brings observed wiring closer to random sampling. Apparent partner preference can emerge from where branches are placed. |
| 2 | [Sensory reduction, p 8 and Fig S4](https://www.biorxiv.org/content/10.1101/2021.11.06.467552v1) | Broad frequencies looked similar in Orco mutants and controls. Responses mediated by ionotropic receptors persisted. The study could not recover the finer grouping of food-related inputs even in controls. It cannot establish that this specific grouping develops independently of experience. |
| 3 | [Five hemispheres from three connectomes](https://www.biorxiv.org/content/10.64898/2026.09.06.749654v1) | This preprint reports reproducible food-related biases extending toward approach-associated outputs despite variable intermediate partners. Abstract-level finding. Hemisphere nesting, null models, matching and reused datasets need checking. This evidence does not show that the bias improves learning in a behaving animal. |
| 4 | [Pair1 locomotor circuit](https://doi.org/10.1016/j.cub.2022.04.025) | Loss of either of two transcription factors increased presynaptic sites and evoked pausing while gross neurite morphology and transmitter identity appeared preserved. Ordinary anatomical similarity can miss a behaviorally important difference. |
| 5 | [Mouse associative timing](https://doi.org/10.1101/2022.11.28.518128) | In typical mice, the timing window aligned with a roughly 120 ms delay in visual feedback. In dark-reared mice the rule favored coincident activity. This is evidence that experience can change the conditions for later learning. Darkness changes more than a single delay. |
| 6 | [Human thalamocortical assembloids](https://doi.org/10.1016/j.celrep.2024.114503) | The sampled thalamocortical connections showed potentiation in nine of nine cells from six assembloids across three differentiation batches. Nine cells are not nine independent donors. Engineered proximity and induced synaptic change do not establish newborn behavioral memory. |

**Interpretation.** These observations support a distinction between broad developmental organization, variable partner selection and subsequent plasticity. They do not determine the minimum inherited organization sufficient for cognition. The fly and mouse results cannot be assigned human prenatal ages. Several fly studies use overlapping public connectomes, so the number of papers overstates the number of independent biological observations.

**Additional negative evidence.** [Mouse climbing fibers](https://doi.org/10.1016/j.celrep.2019.10.081) showed selective addition before detectable pruning at P3–P7. [Zebrafish](https://doi.org/10.1101/2025.01.01.630979) later showed changes in convergence alongside improving sensory predictions. The species and age contrasts cannot be joined into a directly observed sequence. [A transcriptome benchmark](https://doi.org/10.1038/s41592-025-02772-6) found no advantage over simple baselines among seven deep models on its tested tasks. That result does not settle developmental prediction in embryos.

## What would change the scientific interpretation?

1. **ZSCAPE can support a conditional prediction claim.** [Tabular foundation models, v3, Table 5](https://www.biorxiv.org/content/10.64898/2026.06.28.735106v3.full) reports mean Spearman correlation 0.808 for TabPFN, 0.763 for CatBoost and 0.596 for the mean baseline. TabPFN did not significantly beat CatBoost. These are absolute proportions averaged across embryo replicates for 86 perturbation–age combinations. The five folds include three intermediate ages and two endpoint ages. The interior folds allow interpolation. A pooled score does not isolate a perturbation effect or a particular embryo’s CNS.
   
   **Code check.** In [process_zscape.py](https://github.com/royerlab/tfm-perturbation/blob/main/scripts/zebrafish/process_zscape.py#L289-L312) control cells are grouped by time and type, normalized, then standardized over ages. [create_timepoint_splits.py](https://github.com/royerlab/tfm-perturbation/blob/main/scripts/zebrafish/create_timepoint_splits.py) holds out rows. [train_baselines_zscape.py](https://github.com/royerlab/tfm-perturbation/blob/main/scripts/zebrafish/train_baselines_zscape.py#L267-L290) supplies the age-specific vector to validation. This is appropriate if a normal reference at the test age is available. The stronger interpretation of forecasting without contemporaneous biological measurements is unsupported. I found no evidence here that the treated outcome itself is supplied. Public main branch inspected, exact paper revision unconfirmed. No reproduction attempted.

2. **Early activity may act differently in the axon and soma.** [Rashmi et al.](https://www.biorxiv.org/content/10.64898/2026.04.21.716817v1) report pre-eye-opening changes in axonal ribosome-associated RNA after loss of melanopsin, together with reduced ipsilateral input to the suprachiasmatic nucleus and fewer synapses. Soma measurements did not show the same translation effect. Synapse nanostructure and microglial engulfment were reported unchanged. A receptor knockout changes several processes. Evidence that translation alone mediates the anatomical phenotype remains missing. Before eye opening does not imply a fully stimulus-free environment or human prenatal equivalence.

3. **Synapse number, release-site organization and strength are separate outcomes.** [Vesicle pools](https://doi.org/10.1016/j.celrep.2023.112085) and [active zones](https://doi.org/10.7554/eLife.91431) describe related work from the same group. Abnormal waves did not abolish multi-zone contacts. Synapse count and clustering fell. The shared group and possible sample overlap limit any claim of independent replication. [A different mouse study](https://www.biorxiv.org/content/10.1101/2022.07.27.501692v2) links altered waves to non-image-forming projections. Changes in excitability are not selective for frequency.

4. **An inherited rule can constrain convergence while permitting variable partners.** [Fly larval EM](https://doi.org/10.1038/nature23455) shows mixed and stereotyped inputs. [Population-size perturbations](https://doi.org/10.7554/eLife.52278) support compensation by incoming neurons as target availability changes. The first study measures one reconstructed animal, the second investigates population-level compensation. Neither determines human newborn partner identities or how much later learning is genetically specified.

5. **A useful predictor may answer a narrower question.** [Sig2Fate](https://www.biorxiv.org/content/10.64898/2026.05.17.725652v1) conditions on signaling during treatment. [Ageas](https://www.biorxiv.org/content/10.64898/2026.08.30.748098v1) reports 0.873 day-3 fate-bias accuracy versus 0.751 for CoSpar. Terminal labels, clone independence and new-organism transfer require separate checks. In [Xenopus](https://www.biorxiv.org/content/10.1101/2025.09.17.676780v2), changing the metric reverses the model ranking. XGBoost leads logistic regression 80.6 to 70.3 percent by raw accuracy but trails 61.4 to 62.9 percent by balanced accuracy. Random stratification does not establish embryo-level generalization.

## Category status

All categories remain open. An entry is a reason to keep searching, not an inference from missing access.

| Category | Specific unresolved issue |
|---|---|
| Genetics and epigenetics | Does accessibility precede independently tracked fate in held-out embryos? SCOPE and Rewind use distinct forms of retrospective evidence. |
| Virtual cells | Transfer to perturbations without target-age controls remains unresolved in ZSCAPE. |
| Differentiation and signaling | Simultaneous markers versus the information uniquely contributed by history. |
| Tissue mechanics | Synthetic accuracy and regional stress recovery exceed evidence for absolute local edge forces. Target-specific fine tuning complicates transfer. |
| Translation and localization | Local ribosome occupancy, protein production and transport differ. Reporter results from one gene cannot specify a genome-wide conversion. |
| Axons and stabilization | In zebrafish tac1 mutants, branching, activity and movement change together. Their causal order and long-term persistence are unresolved. |
| Wiring and spontaneous activity | A projection deficit can coexist with preserved aspects of synapse organization. Partner-level reliability and functional strength require distinct evidence. |
| Sensorimotor learning | Some zebrafish movement components retain habituation for five hours while others recover. Improved acquisition alone cannot establish retained learning. |
| Recovery of rules | Competing explanations can fit a shared endpoint. Need independent time, specimen and intervention tests in reviewed studies. |

## Provenance and exclusions

The three original tables provided 60 rows. A separate workspace checkpoint named CHARITH-through-Round-21.csv exactly matched all 60 parsed rows and contained 49 additional records. Its inherited assessments were not independently verified wholesale. No accompanying complete query history for those 49 was recovered. This search initially used labels S9–S13 (7, 5, 5, 4, 4 additions before reconciliation). Round 22 is a reconciliation step, not a new search yield. It adds 22 distinct records with S identifiers in the priority field. The original and supplemental sequences must not be summed. Three common records retained the earlier checkpoint entries (foambryo, bmp2b single-molecule translation and axonal burst transmission). The latter two journal matches are [Science Advances](https://doi.org/10.1126/sciadv.aeb6883) and [Neuron](https://doi.org/10.1016/j.neuron.2023.10.011). Earlier records also excluded Navigo, RegVelo, the zebrafish feedback controller, integrated BMP, CellTag-multi and the group leakage audit. Numerical priorities are local to each round. Renamed work may remain despite DOI and name checks.

## Search method and access

The search log lists unbounded-year web queries. q used a 4,000-token retrieval budget per query, m 18,000 and t 10,000. These are search-result lengths, not inclusion thresholds. DOI strings in the raw column include references and search noise. Eligibility requires a bioRxiv record. Outside sources served for citation navigation, publication and repository checks. Direct opening of seven PDFs in the first pass failed. Indexed page extracts, PMC copies and journal sections filled only part of the gap. See Review depth in the evidence file. Unverified software, data or weights means availability was not established. No code was executed from the papers.

The citation archive contains the DOI inputs, matched OpenAlex IDs, exact grouped filters and response counts. Filter locations.source.id = S4306402567, empty query, page size 60, no year filter. Job indices start at zero. Jobs 0–6 trace citing works, 7–14 follow related records, 15–21 retrieve referenced works. A journal DOI may represent a work whose secondary location is bioRxiv. Such hits require independent preprint confirmation. The 114 input DOI strings yielded 76 indexed matches, not 76 independent families. A total of 1,855 hits collapsed to 1,530 work IDs. An initial literal match against prior materials flagged 80 possible prior hits. Title triage flagged 551 further candidates. The remaining 899 require alternate terminology checks. These labels describe the initial queue and are not final decisions. Rerunning a live index can change returns.

## Checkpoint and audit details

Round 29 includes **162 rows in the original 18 columns**. Of these, 157 have distinct bioRxiv DOIs and five inherited records have journal links only. Native record lookups returned all 157 preprint identifiers. The native publication field supplied a DOI for 76 of these. This is a lower bound because the native lookup often returned version 1, including for studies reviewed at a later version. A missing link means unresolved publication status. The registry in the archive includes additional screened records outside the table.

| Stage | Additions | Cumulative |
|---|---:|---:|
| Original 1–8 | 60 | 60 |
| Recovered 9–21 | 49 | 109 |
| Reconciliation 22 | 22 | 131 |
| Citation review 23 | 3 | 134 |
| Methods review 24 | 5 | 139 |
| Neural review 25 | 5 | 144 |
| Cross-domain review 26 | 6 | 150 |
| Learning circuits 27 | 5 | 155 |
| Sensory dependence 28 | 2 | 157 |
| Functional and developmental follow-up 29 | 5 | 162 |

The last three rounds yielded 5, 2 and 5. These were targeted rounds. They cannot count as three comprehensive low-yield rounds. New high-priority evidence appeared in Round 29. Recursive coverage, category-specific diminishing returns and alternative-term exhaustion are all incomplete.

### How to read the files

- Evidence rows retain their original wording where inherited. New rows use the final field of each citation URL to specify the version read where available. A row is a discovery record. Review depth distinguishes preliminary evidence from selected methods/results and code checks. No row should be taken as certified by independent replication.
- The log contains 186 queries from this pass. The supplemental S9–S13 log precedes the reconciliation in Round 22. The seven m searches attempted recovery after direct PDF open failures for the same DOI strings. Many sources were accessible only as indexed fragments. The native lookups are separately recorded in registry.csv.
- The second citation pass added 44 DOI inputs from Rounds 23–28, with 26 index matches and 906 grouped hits. In index2.json add 22 to the filter array index for the job number. Jobs 22–24 cover citing works, 25–27 related works and 28–30 references. Both passes together yielded 2,761 returns and 2,145 unique indexed works. Of these, 114 had a provisional literal match to prior materials, 703 matched title terms and 1,328 remain outside those terms. The screening snapshot uses evidence through Round 22 plus prior CHARITH files. Subsequent inclusions remain in the queue for auditability. Edges are grouped results, not proof that a specific pair cites one another.
- followup.csv identifies 50 selected work lookups for mapping journal titles back to bioRxiv. screen.py shows the initial title rule and expects the prior source files and raw headerless edges as input. A query rerun may differ because indexing and versions change.

### Outstanding review and access

1. Verify the methods of the [five-hemisphere preprint](https://doi.org/10.64898/2026.09.06.749654), including animal nesting, spatial null, shared reconstructions and synapse thresholds. Only abstract-level evidence was available in the reviewed extracts.
2. Resolve unmatched index seeds, particularly recent preprints. Trace the newest Round 29 records forward and backward. Distinguish genuine replications from analyses of the same fly EM volumes.
3. Verify exact train/test groups for Ageas, Sig2Fate and the morphodynamics comparison. Establish which reported scores survive clone, track, donor and embryo separation. ZSCAPE source inspection establishes the input convention only.
4. Complete methods and results reads, repository checks and resource verification for rows marked partial or unverified. Revisit out-of-vocabulary candidate titles. Remaining gaps in each category prevent a saturation verdict.
