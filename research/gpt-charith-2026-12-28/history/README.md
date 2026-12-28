# CHARITH from the first assignment onward

This is a chronological research summary prepared by GPT. It covers the scientific decisions and files in the thread. It excludes private chat transcripts. The original research assignment and the findings that motivated the six interfaces predate the virtual-cell searches.

## 1. Original assignment

[Read the complete handoff](../previous/architecture/CHARITH-Research-Handoff.docx) and [the 185 candidate PMIDs and DOIs in workbook order](original-185.csv). The initial question was how an embryo develops enough organization for a learning agent. Day 56 after fertilization was an early milestone. The three branches were embryogenesis, neural wiring and function. The first case was a zebrafish caudal primary motor axon reaching the horizontal myoseptum.

The subsequent instruction redirected effort from reading all 185 candidates to finding measurements that let one model predict another model’s required input. The candidate table records overlap by PMID only. A blank discovery round says the PMID is absent from the neighbor register. It says nothing about whether the paper was read elsewhere.

## 2. Motor-circuit assessment

The [experimental ledger](../interfaces/CHARITH-Relationships.csv) and [illustrated assessment](../interfaces/CHARITH-Quantitative-Interfaces.html) preserve the initial results. The five outcomes from the handoff require different measurements.

| Outcome | Evidence in the ledger | Remaining uncertainty |
|---|---|---|
| Initial growth | A03–A05 link Prdm14 and Islet2 to motor outgrowth. | Gene rescue does not specify growth speed from abundance. |
| Early arrest | B06–B10 separate approach, delay, passage and altered synaptic organization. | A shared Chodl dependency leaves the direction of causation open. |
| Growth with abnormal branching | B13–B17 distinguish protrusions, branches and puncta. | A persistent punctum does not guarantee branch survival. |
| Contact with impaired transmission | C02–C10 connect spike history and neuronal subtype to endplate recordings. | Anatomical contact alone leaves release reliability uncertain. |
| Coordinated movement and feedback | C11–C17 address bending, sensory responses and feedback history. | Measuring these in separate studies does not establish durable learning in one animal. |

The upstream candidates were GRNvelo, stVCR and veloAgent. See M01–M03. Expression velocity, spatial displacement and population growth have different units. No validated conversion from these outputs to local growth-cone state was established.

## 3. Search expansion and reassessment

The six questions became local protein production, growth-cone guidance, branch fate, electrical transmission, muscle mechanics and lasting learning. [Initial search routes](initial-search-routes.csv) preserve 871 returned positions from 22 parent searches including self hits and repeated routes. The three subsets contain [298](round-1.csv), [220](round-2.csv) and [188](../pubmed/round-3-parents.csv) distinct first discoveries respectively. These are retrospective splits of the [706-row register](../pubmed/CHARITH-PubMed-Expansion.csv), retaining its later annotations. [Rounds 4–8](../pubmed/README.md) expanded the 188 parents and subsequent matches.

The [earlier agent screen](../previous/architecture/CHARITH-6571-screen.csv), [targeted sweep](../previous/architecture/Six-Interfaces-Sweep.md) and [two-interface assessment](../previous/architecture/Interfaces-1-and-6.md) led to a reassessment of claims about local translation and durable connectivity. The [architecture proposal](../previous/architecture/CHARITH-Proposed-Architecture.pdf) separated functional and structural changes and recommended recording predictions before testing. The [GPT synthesis](../FINDINGS.md) explains why near-zero association between enrichment ratios leaves other predictors open.

## 4. Models, benchmarks and later searches

The [82 decisions](../models/CHARITH-Model-Decisions.csv) include the abandoned CellGemma test, limits of CAPTAIN and PUPS for neurite protein abundance, and AIDO Cell and Looped X-Cell as architectural leads. The [prior-art prompt](../prompts/CHARITH-Architecture-Prior-Art-Prompt.md) asks whether an equivalent implementation exists. The [additional reviews](../previous/README.md) include the computational modelling and newborn learning research.

The [first model search](../models/CHARITH-Virtual-Cell-Models.csv) produced 27 entries. The [second search](../models/CHARITH-Virtual-Cell-Models-R2.csv) retained them and added 21. The [ten-paper follow-up](../models/ten-paper-review.csv) introduced CytoBridge, PING and cross-species evaluation of UCE. The [four platform prompts](../prompts/) are the last research assignments in this thread. The [archive index](../README.md) lists the files and limitations.
