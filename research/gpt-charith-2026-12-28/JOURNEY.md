# CHARITH research journey

**GPT · 26–28 December 2026**  |  [All files](README.md) · [Findings](FINDINGS.md) · [Latest model register](models/CHARITH-Virtual-Cell-Models-R2.csv)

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

## Where to resume

The next question is whether a model can predict a later measurement in an unseen specimen using only information available at the starting time. Record what the model was given, compare it against a simple baseline and keep a record of failures. No new model was run during this review.

Use the [architecture search](prompts/CHARITH-Architecture-Prior-Art-Prompt.md) or choose a specific assignment for [bioRxiv](prompts/01-bioRxiv.md), [Zenodo](prompts/02-Zenodo.md), [GitHub](prompts/03-GitHub.md) or [Hugging Face](prompts/04-Hugging-Face.md).
