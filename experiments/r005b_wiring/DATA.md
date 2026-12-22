# R005B v2 | Evidence and data separation

The amendment changes the models and decision rule while retaining the [original input manifest](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/a15ac07bab69f05cf18eea56eba6f16d6ec4e91e/experiments/r005b_wiring/sources.json). No additional test animals are claimed. Early chemical graphs use the same D1–D6 input files. The [R005A roster](../r005a_wiring/cells.csv) supplies the exact L/R and class names. Only available same-class L/R matches qualify, with no assumption of symmetry for midline neurons or dorsal and ventral RME members. The [upstream cell definitions](https://github.com/dwitvliet/nature2021/blob/0646af9d25896ae660f97d462eab2d67282f5625/src/data/neuron_info.py) are for provenance. R005B v2 uses its own stricter left/right rule and runs no upstream Python code.

## What is fresh?

Fresh means a different physical animal whose synaptic labels were outside the R005A training and scoring manifest. It does not mean newly published, undiscovered or guaranteed unseen by every human. The earlier experiment used only the eight Witvliet animals. See its [manifest](../r005a_wiring/inputs.json) and [protocol](../r005a_wiring/PROTOCOL.md).

| Material | Role in R005B | Evidence and limits |
|---|---|---|
| Witvliet D1–D6 | Early anatomy, exclusions and two short-horizon training endpoints | Already known. D5 and D6 contact matrices are additional inputs. |
| Witvliet D7 and D8 | Adult training labels only | R005A already scored both. Neither can provide a fresh test. |
| White N2U | **Primary external outcome**, one adult hermaphrodite | Different EM series, historical data. Exact matches for 180 of 180 reference names. |
| White JSH | Separate L4 transfer check | Different EM series. Exact matches for 178 of 180 reference names. HSNL and HSNR absent. |
| CeNGEN L1 | Optional earlier expression covariates | Pooled across other worms, never an outcome or additional replicate. Full table validation is a run-time gate. |

The [Witvliet paper](https://doi.org/10.1038/s41586-021-03778-8) describes eight individuals. The [original White article](https://doi.org/10.1098/rstb.1986.0056) and [Brittin methods](https://eprints.whiterose.ac.uk/id/eprint/172908/1/final-pre-accepted.pdf) distinguish JSH (L4) from N2U (adult). The [juvenile atlas methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC12667811/) separately identify D4–D8, JSH and N2U. The same historical EM series recur under different publication and database names. No merged White, Cook, adult consensus, filtered conservation graph, alternate reconstruction of either animal or duplicate hemisphere counts as a new animal. The two fresh specimens provide one outcome each at different stages. There is no new independent longitudinal cohort.

## Files checked before design

The [machine-readable manifest](sources.json) pins every input by repository, revision, relative path, byte count and Git blob ID. The study designer fetched the two White files to check schema, byte identity, record uniqueness and name coverage. No model scores, outcome frequencies on forecast candidates or performance comparisons were computed from them during design. The reviewer should stay blind to both until the seal is logged. Public files cannot guarantee historical blindness.

| External file in Brittin's [source directory](https://github.com/cabrittin/elegansbrainmap/tree/049a26a094e085bacc70f5b05ea04a007d00eb2c/data/zhen_data) | Bytes | Git blob |
|---|---:|---|
| `white_1986_n2u.csv` | 41,889 | `945003a9949c73c98bd2ad90003ac5fd16f693d8` |
| `white_1986_jsh.csv` | 39,065 | `15577df82afdc9c842ae2a661bbd2ad55651dece` |

Both tables use tabs despite the extension. Each has pre, post, type and synapses. Only positive integer chemical counts on the ordered pair qualify. Electrical rows can establish name presence only. Source names must match exactly. Never infer a directed edge from its reverse. An eligible zero means no chemical record in the table. A name appearing somewhere is a coverage proxy, not proof that every part of its arbor was imaged. Missing names are masked only during scoring. This is an annotation prediction benchmark. Differences from modern reconstructions may include ascertainment, animal variation and imaging extent.

## Early anatomy and molecular gate

Use [Witvliet files](https://github.com/dwitvliet/nature2021/tree/0646af9d25896ae660f97d462eab2d67282f5625/data) and [age and scaling metadata](https://github.com/dwitvliet/nature2021/blob/0646af9d25896ae660f97d462eab2d67282f5625/src/data/dataset_info.py). The shared roster, four broad types, parsing helpers, class-pair grouping, optimizer and AP function come from the frozen R005A directory in the same checkout. Time points are hours after hatch. Use the source's 1.1 length correction at D6. Uniform spatial scaling of D6 coordinates cancels in dimensionless geometry. No exact hour is assigned to JSH or N2U.

The [CeNGEN L1 project](https://www.cengen.org/l1/) describes mid-to-late L1 cells. Its [sampling methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC12667811/) include a 14–20 hour population window and targeted samples up to 24 hours. The forecast origin is D6 at 27 hours. The L1 data serve as a stage-level reference. Avoid interpreting them as measurements at exactly 16 hours or in the EM animals. No expression features enter the D4 short-horizon fit. The same publication used both legacy animals in its connectivity analysis. Exclude its selected partner lists, conservation filters, enriched hits and connectivity summaries to prevent label reuse.

The [pinned L1 release](https://github.com/cengenproject/cengen-reference-data/tree/370a5725c5ca9d2095351bd06de16f36bb48e34f/L1_herm/20260826T230746Z-14721) identifies 18,570 genes and 180 cell or tissue types, unrelated to the size of our neuron roster. Release metadata and Git blob identity were located before design. The full binary matrix and actual class overlap remain to be checked by the operator. The program requires the exact release bytes before conversion with base R, and records the eligibility result. No L4 or adult expression is accepted.

The exploratory panel uses independent prior literature on [SYG-dependent neurite placement](https://pmc.ncbi.nlm.nih.gov/articles/PMC8843091/), [neurexin and partner specificity](https://pmc.ncbi.nlm.nih.gov/articles/PMC6057746/) and [extracellular interactions](https://pmc.ncbi.nlm.nih.gov/articles/PMC11257444/). The last source found weak binding for the nematode neurexin and neuroligin constructs. The statistical products in the protocol test predictive associations only. Never treat them as known binding strengths, measured protein concentrations or universal recognition rules.
