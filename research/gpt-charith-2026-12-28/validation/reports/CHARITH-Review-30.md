# Round 30 · Developmental wiring, sensory representation and learning

**29 December 2026 · Research handoff** · [Round 29 review](CHARITH-Review-29.md) · [Cumulative evidence](CHARITH-Evidence-30.csv) · [Search log](CHARITH-Log-30.csv) · [Subsequent GPT assessment](../ROUND-30.md)

This is an edited Markdown edition of the supplied Round 30 narrative. It preserves the original priorities and the scope of the initial screening. The two accompanying CSV files retain their original contents. The subsequent assessment records the checks made after this report.

## Question and search

Which features of a developing circuit influence what an animal can distinguish, learn and remember? The search started with [MacKenzie et al., version 2](https://www.biorxiv.org/content/10.1101/2025.10.29.684686v2) and followed work on the mushroom body, a learning center in the fly brain. Projection neurons carry odor information to Kenyon cells, which combine sensory inputs and participate in associative learning.

The seven additions bring the evidence table from 162 to 169 entries. Filter the **Round** column to **30** in both CSVs. Query keys R30-0 through R30-22 document the 23 new searches. The search log includes incidental references and repeated hits. A paper enters the evidence count once it has a row in the evidence table.

## Seven studies in the original screening order

| Rank | Paper and version | Contribution | Open question |
|---|---|---|---|
| 1 | Ahmed et al. · [Preprint](https://www.biorxiv.org/content/10.1101/2023.01.25.525425v1) · [Current Biology](https://doi.org/10.1016/j.cub.2023.05.064) | Changing the number of Kenyon cells or their dendritic inputs altered sensory selectivity and performance on different discrimination tasks. | Which changes arise from cell count, individual inputs or accompanying changes in anatomy? |
| 2 | Zavitz et al. · [Model, version 2](https://www.biorxiv.org/content/10.1101/2021.02.10.430647v2) | In simulation, frequent inputs favored learning about selected odors. Inputs that often converged onto the same cells helped transfer a learned response between similar odors. | Do these effects predict sensory responses and behavior for the same stimuli in animals? |
| 3 | Manoim et al. · [Preprint](https://www.biorxiv.org/content/10.1101/2022.06.02.494466v1) · [Current Biology](https://doi.org/10.1016/j.cub.2022.09.007) | Signaling between neighboring Kenyon cell axons helped restrict learned aversion to the appropriate stimulus. | Can a poor choice score arise because a second stimulus acquired an inappropriate association? |
| 4 | Wong et al. · [Preprint](https://www.biorxiv.org/content/10.1101/295659v5) · [Learning & Memory](https://doi.org/10.1101/lm.052159.120) | Activating octopaminergic neurons in larvae impaired discrimination of similar odors while preserving performance with more distinct odors. | Which of the neurons’ several targets mediates this effect? |
| 5 | Abdelrahman et al. · [Preprint](https://www.biorxiv.org/content/10.1101/2021.02.03.429444v1) · [PNAS](https://doi.org/10.1073/pnas.2102158118) | Coordinated variation in input number, weight and excitability improved modeled recall. Anatomy supported some predicted relationships. | Does the compensation improve memory in living animals? |
| 6 | Srinivasan et al. · [Preprint](https://www.biorxiv.org/content/10.1101/2023.06.27.546757v1) · [PLOS Biology](https://doi.org/10.1371/journal.pbio.3002206) | Fly and mouse neurons varied in how reliably they responded to repeated odors. The model explored how repeated training could exploit that variation. | How much information does an average response count discard? |
| 7 | Jacob et al. · [Preprint](https://www.biorxiv.org/content/10.1101/2021.02.10.430636v1) · [Current Biology](https://doi.org/10.1016/j.cub.2021.05.056) | Prior exposure to an odor formed a competing memory that could reduce subsequent expression of reward learning. | Could experience or testing context account for an apparent difference in learning ability? |

## Why Ahmed and Zavitz came first

Ahmed and colleagues varied cell population size and the number of dendritic input structures called claws. Flies with markedly reduced populations retained the ability to learn a simple choice between distinct odors. Expanded populations performed better in a two-choice assay. Increased input density broadened responses and impaired fine discrimination. These experiments distinguish the effects of adding neurons from the effects of adding inputs to each neuron.

Zavitz and colleagues separated two ways that wiring could favor particular experiences. A sensory channel can reach more Kenyon cells than other channels. Alternatively, multiple channels can repeatedly reach the same cells. The model connected the first property to selective learning and the second to generalization. Sophie Caron is a senior author on both this model and the later MacKenzie experiment. The two papers form a research sequence with shared authorship.

## Initial interpretation

Development could influence which stimuli an animal learns about easily and which ones it treats as similar. The screen identified candidate contributions from cell number, convergence, inhibition, compensation and experience. Their relative contributions to human newborn learning remain unknown.

The original screen recommended comparing Ahmed and Zavitz with MacKenzie first. It used selected passages and summaries, with full-text and repository checks outstanding at handoff. See the [revised verdict](../ROUND-30.md) for the later comparison and resource checks.
