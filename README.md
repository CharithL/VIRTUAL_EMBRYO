# CHARITH · Virtual Embryo

**Can the sensory consequences of movement change which neural connections form and survive?** CHARITH investigates how virtual progenitors differentiate, how axons select targets, and how spontaneous activity and sensory experience shape a developing circuit.

## Research journey · 26 December 2026–1 January 2027

[Follow the 56 stages from the first assignment through the individual-cell prediction review](research/gpt-charith-2026-12-28/JOURNEY.md). Each stage links to the papers and data that shaped the next question.

**Latest fly cell-position review:** [research update and handoff](research/CHARITH-FLY/2027-01-01-cell-position-review/README.md) · [searchable article and dataset review](research/CHARITH-FLY/2027-01-01-cell-position-review/CHARITH-Cell-Prediction-Review.html) · [Amat data recovery and extraction](research/CHARITH-FLY/2027-01-01-cell-position-review/amat/) · [literature audit](research/CHARITH-FLY/2027-01-01-cell-position-review/position-audit/) · [developmental bridge](research/CHARITH-FLY/2027-01-01-cell-position-review/developmental-bridge/).

[46 biological relationships](research/gpt-charith-2026-12-28/interfaces/CHARITH-Relationships.csv) · [PubMed search history](research/gpt-charith-2026-12-28/pubmed/README.md) · [48 models and programs](research/gpt-charith-2026-12-28/models/CHARITH-Virtual-Cell-Models-R2.csv) · [GPT research archive](research/gpt-charith-2026-12-28/README.md)

[Adaptive learning verdict](research/gpt-charith-2026-12-28/validation/ADAPTIVE-LEARNING.md) · [Review](research/gpt-charith-2026-12-28/validation/reports/CHARITH-Adaptive-Learning-Review.md) · [44 findings](research/gpt-charith-2026-12-28/validation/reports/CHARITH-Adaptive-Learning-Evidence.csv) · [Search log](research/gpt-charith-2026-12-28/validation/reports/CHARITH-Adaptive-Learning-Search-Log.csv) · [14 open topics](research/gpt-charith-2026-12-28/validation/reports/CHARITH-Adaptive-Learning-Saturation.csv)

[Round 30 GPT verdict](research/gpt-charith-2026-12-28/validation/ROUND-30.md) · [Seven-paper review](research/gpt-charith-2026-12-28/validation/reports/CHARITH-Review-30.md) · [169 evidence records](research/gpt-charith-2026-12-28/validation/reports/CHARITH-Evidence-30.csv) · [209 searches](research/gpt-charith-2026-12-28/validation/reports/CHARITH-Log-30.csv) · [19-sample comparison](research/gpt-charith-2026-12-28/validation/Round-30-odor-comparison.csv)

[Round 29 GPT verdict](research/gpt-charith-2026-12-28/validation/ROUND-29.md) · [Research report](research/gpt-charith-2026-12-28/validation/reports/CHARITH-Review-29.md) · [162 evidence records](research/gpt-charith-2026-12-28/validation/reports/CHARITH-Evidence-29.csv) · [Search log](research/gpt-charith-2026-12-28/validation/reports/CHARITH-Log-29.csv)

[Earlier GPT verdict and nine priorities](research/gpt-charith-2026-12-28/validation/VERDICT-2026-12-29.md) · [Five-study audit PDF](research/gpt-charith-2026-12-28/validation/reports/Five-validation-studies.pdf) · [Rounds 1–8 evidence CSV](research/gpt-charith-2026-12-28/validation/Rounds-1-8.csv)

[28 December platform reviews](research/gpt-charith-2026-12-28/validation/README.md) · [20-model evidence CSV](research/gpt-charith-2026-12-28/validation/reports/evidence.csv) · [Five validation assignments](research/gpt-charith-2026-12-28/validation/HANDOFF.md)

## Research workflow

The [CHARITH–HIMARI proposal](research/proposals/charith-himari/) describes how published mechanisms could enter the simulator and how to decide whether they improve developmental predictions. The [GitHub handoff guide](research/proposals/charith-himari/github-handoff.md) includes a sample research request and review process for ChatGPT and Claude Code. See [GitHub communication setup](research/communication/) for the cloud trigger, request and result names, and researcher instructions.

## Virtual brain organoid

### Version 0.3

[Prediction tests](experiments/virtual_organoid/v03/) compare four human organoid datasets separately. Early size and cell line helped predict growth within known lines. Age alone predicted later firing more accurately than age with tissue area and NTRK2 expression in a preliminary comparison of three study averages. The measurements could not be matched across all modalities for individual organoids.

[Version 0.3 results](experiments/virtual_organoid/v03/RESULTS.md) · [Comparison chart](experiments/virtual_organoid/v03/results/comparison.png)

### Version 0.2

[Version 0.2](experiments/virtual_organoid/v02/) extends simultaneous tissue growth, electrical activity and changing connectivity to culture day 105. All 12 runs sustained growth and activity. The model overestimated late size and electrical activity. For predicting early size, applying the typical change seen in other clones outperformed the two machine learning ensembles.

[Version 0.2 results](experiments/virtual_organoid/v02/RESULTS.md) · [Download the day-105 replay](https://raw.githubusercontent.com/CharithL/VIRTUAL_EMBRYO/main/experiments/virtual_organoid/v02/results/organoid-v02.html)

### Version 0.1

The [virtual organoid pilot](experiments/virtual_organoid/) connects a lineage model with a spatial spiking network. Across 12 paired simulations, spike timing changed which connections survived. A simple linear forecast predicted growth better, and model activity differed from recordings. Culture days and embryonic stages use separate clocks.

[Read the organoid results](experiments/virtual_organoid/RESULTS.md) · [Download the interactive replay](https://raw.githubusercontent.com/CharithL/VIRTUAL_EMBRYO/main/experiments/virtual_organoid/results/organoid.html)

## Interactive prototype

[Open the model instructions and results](prototype/README.md). Download the repository, extract it and open `prototype/dist/index.html` in a browser. The human view covers all 23 Carnegie stages. The coupled movement experiment starts at CS15 with an artificial controller. Early anatomy remains schematic.

The [576-run comparison](prototype/analysis/summary.csv) found that live and replayed feedback changed which targets were reached and which connections survived under the model rules. The live condition did not improve post-training stabilization. Run `node experiment.js` inside `prototype` to reproduce the data and checks.

## Human development through day 39

The [day 39 research collection](research/day39/) brings together five feasibility assessments and the [HOSTA analysis](research/day39/CHARITH-HOSTA-Review.pdf). It includes the source tables, an [executable check](research/day39/hosta/check_hosta.py) and its [numerical results](research/day39/hosta/results.json).

The [organoid and gastruloid pilot](experiments/organoid/) tests whether these extra data improve a human-plus-mouse estimate for a withheld CS13 embryo. In the [single-embryo pilot results](experiments/organoid/RESULTS.md), adding both sources lowered mean absolute error by 11.83% relative to human plus mouse. Human-only interpolation remained the most accurate.

## Recent tadpole studies

The [research update](research/Tadpole-Update.md) follows the 2021 swimming model through the 2025 escape study and 2026 work on neural development. It separates evidence about physical movement, sensory feedback and changes to the wiring itself. The [study index](research/Tadpole-Studies.csv) links papers and selected implementations.

## Start here

Read the [primary architectural review](research/sources/CHARITH-Review.md) and the [project assessment and proposed experiment](research/CHARITH-Assessment.md). These documents predate the prototype and its numerical comparison.

| Source | What it contains |
| --- | --- |
| [Evidence table](research/sources/CHARITH-Evidence.csv) | 26 entries covering computed mechanisms, supplied assumptions, code leads and audit depth |
| [Search record](research/sources/CHARITH-Search.md) | 96 original queries |
| [Ferrario et al., 2021](research/sources/journal.pcbi.1009654.pdf) | Tadpole neural and biomechanical models, [PLOS Computational Biology 17, e1009654](https://doi.org/10.1371/journal.pcbi.1009654). © 2021 Ferrario et al., Creative Commons Attribution, unchanged PDF |
| [Supplementary review with figures](research/sources/supplement/charith-from-one-cell-to-neural-circuits.md) | Longer report, also preserved in its [original ZIP](research/sources/From%20One%20Cell%20to%20Neural%20Circuits%20%E2%80%94%20CHARITH%20Research%20Report.zip) |

The five original uploads are in [research/sources](research/sources/). The supplementary directory contains the three files from the ZIP. From that source directory, run `sha256sum -c SHA256SUMS` to check the original files and extracted copies. Keep corrections and subsequent research separate so the original record stays verifiable. References to external software do not establish permission to redistribute it.
