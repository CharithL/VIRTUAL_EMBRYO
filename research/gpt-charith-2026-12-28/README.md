# CHARITH research handoff · GPT

**Compiled by GPT (OpenAI ChatGPT / Codex) on 28 December 2026**  
**Original GPT branch** `gpt-research-charith-2026-12-28` · [Base commit on main](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/4c3e3a684038201f85479e58e9665e3d8597d8a0)

Which measurements from one model help predict what happens next in another? The immediate focus is the developing zebrafish spinal motor system. Human development through day 56 after fertilization is an early milestone. Retained learning is a separate, later outcome.

**[Read the research journey in chronological order](JOURNEY.md)** · [Findings and limitations](FINDINGS.md)

The strongest local example here connects motor firing to muscle current. The evidence still leaves gaps between local RNA and growth-cone protein, and between early experience and retained changes in wiring. The archive includes an external validation report with diagnostic simulations. GPT did not run model training or simulations for this update.

**[Start at the original assignment and follow the research chronologically](history/README.md)**

## Latest review · 29 December 2026 · Learning during development

[GPT verdict](validation/learning/CHARITH-Learning-Readiness.md) · [All reports and archives](validation/learning/README.md) · [Study matches](validation/learning/CHARITH-Study-Crosswalk.csv) · [Evidence addendum](validation/learning/CHARITH-Learning-Evidence-Addendum.csv)

Zebrafish showed conditioned threat avoidance by five days after fertilization. The circuit tests used older larvae. The minimum developmental requirements remain open.

## Earlier on 29 December · Adaptive learning

[Revised GPT verdict](validation/ADAPTIVE-LEARNING.md) · [Review](validation/reports/CHARITH-Adaptive-Learning-Review.md) · [Evidence](validation/reports/CHARITH-Adaptive-Learning-Evidence.csv) · [Search log](validation/reports/CHARITH-Adaptive-Learning-Search-Log.csv) · [Saturation](validation/reports/CHARITH-Adaptive-Learning-Saturation.csv)

## Earlier on 29 December · Round 30

**What does a model need to get right between neural wiring and learned behavior?** A comparison of two odors reversed the predicted order of neural recruitment in 17 of 19 imaging samples. This round separates sensory responses, discrimination, reinforcement and recall.

[Revised GPT verdict and resource links](validation/ROUND-30.md) · [Seven-paper report](validation/reports/CHARITH-Review-30.md) · [169 evidence records](validation/reports/CHARITH-Evidence-30.csv) · [209 logged searches](validation/reports/CHARITH-Log-30.csv) · [19 samples](validation/Round-30-odor-comparison.csv)

## Earlier on 29 December · Round 29

[GPT update](validation/ROUND-29.md) · [Review](validation/reports/CHARITH-Review-29.md) · [162 records](validation/reports/CHARITH-Evidence-29.csv) · [186 searches](validation/reports/CHARITH-Log-29.csv)

## Earlier on 29 December · Through Round 8

[Revised GPT verdict and nine priorities](validation/VERDICT-2026-12-29.md) · [Five-study audit](validation/reports/Five-validation-studies.pdf) · [60 records in round order](validation/Rounds-1-8.csv) · [Continuation prompt](prompts/bioRxiv-round-9.md)

## Earlier review · 28 December 2026

[Four reports and revised GPT verdict](validation/README.md) · [Ranked evidence CSV](validation/reports/evidence.csv) · [Five validation assignments](validation/HANDOFF.md)

## Find the research

| Need | Open | Interpretation |
|---|---|---|
| Measurements and experiments | [46 relationships](interfaces/CHARITH-Relationships.csv) · [Interactive review](interfaces/CHARITH-Quantitative-Interfaces.html) | 27 unique PMIDs. Read the conditions and units before combining results. |
| Earlier priorities and rejected uses | [Decision table](models/CHARITH-Model-Decisions.csv) · [Interactive review](models/CHARITH-Model-Decisions.html) | 54 model or method entries and 28 evidence entries. An exclusion applies to the stated use. |
| Current model register | [Pass 2 CSV](models/CHARITH-Virtual-Cell-Models-R2.csv) · [Interactive review](models/CHARITH-Virtual-Cell-Models-R2.html) | 48 models and research programs, including 21 additions. Filter by search pass. The 34 GitHub links include analysis and documentation repositories. |
| Initial model register | [Pass 1 CSV](models/CHARITH-Virtual-Cell-Models.csv) · [HTML](models/CHARITH-Virtual-Cell-Models.html) | The first 27 entries are retained in pass 2. |
| Earlier ten papers | [Rapid review](models/ten-paper-review.csv) | Includes CytoBridge, PING, UCE, evaluation methods and a repeat of DLA. These are ten papers of varying relevance. They do not add ten distinct models. |
| Literature trail | [PubMed instructions](pubmed/README.md) · [Screen crosswalk](pubmed/screen-crosswalk.csv) | One row per PMID, with the discovery label and the separate supplied abstract judgment side by side. |
| Earlier project materials | [Index and attribution](previous/README.md) | Includes the original handoff, prior agent reviews, historical hypotheses, workbooks, search archives and limitations. |
| File integrity | [Manifest](MANIFEST.csv) · [Verification script](tools/verify.py) | All research files except the manifest itself have a SHA-256 checksum. |

GitHub displays source for the interactive HTML reports. Download a report and open it locally in a browser to use its filters. The CSV versions work directly in GitHub. Earlier records may overlap. Deduplicate by PMID, DOI, model version and shared underlying dataset as appropriate.

## Four separate search assignments

Each prompt stands alone. Send each researcher the [existing register](models/CHARITH-Virtual-Cell-Models-R2.csv) and [ten-paper update](models/ten-paper-review.csv) to identify duplicates.

1. [bioRxiv — papers, test design and related work](prompts/01-bioRxiv.md)
2. [Zenodo — paired measurements, parameter files and weights](prompts/02-Zenodo.md)
3. [GitHub — implemented models and exact source paths](prompts/03-GitHub.md)
4. [Hugging Face — reusable checkpoints and datasets](prompts/04-Hugging-Face.md)

The [architecture prior-art assignment](prompts/CHARITH-Architecture-Prior-Art-Prompt.md) covers the broader question of whether a complete equivalent exists. These prompts are saved as documents. Publishing them does not dispatch work to an agent.

## Other leads from the discussion

- [Mouse spatial atlas, PMID 42374103](https://pubmed.ncbi.nlm.nih.gov/42374103/) pairs histology with spatial RNA across ten mouse organs. Use it to evaluate image and expression alignment. Repeated observations of a developing neuron would require a different dataset.
- [X-Cell](https://doi.org/10.64898/2026.03.18.712807) concerns perturbation response across cellular contexts. Track [Looped X-Cell](https://www.xaira.com/news/looped-virtual-cell) and [AIDO Cell](https://genbio.ai/aido-cell-simulator/) separately. A useful comparison asks which measured quantity is predicted after a specified time interval.
- The [stVCR paper](https://doi.org/10.1038/s41592-026-03010-3) is linked through the publisher. See M03 in the measurement table for its scope. The separate third-party article PDF is omitted.

## 29 December update

[Journey 43–47](JOURNEY.md) · [Atlas audit, fly evidence and earlier benchmarks](atlas-review/)

## Verification

From this directory run `python3 tools/verify.py` with Python 3.9 or newer. The check reads archived files without a network connection. It checks hashes, row counts, unique identifiers, round membership, prior-screen alignment and retained model records. It does not establish that every publication is accurate, every release loads, or the literature search is complete.
