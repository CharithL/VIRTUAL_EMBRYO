# R002 forecast record

The [implementation](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/6ced9935b11dfcb1507bcd20c6181e8bee3ee186) was published and verified before execution. All four synthetic checks passed. Both versions of the published worksheet agreed within the extractor tolerance. Extraction isolated 41 training observations and 27 reserved observations.

These predictions used only the [training rows](train.csv). The [forecasts](forecast.json) list WT followed by DIP-ε null, in µm³. The 96 h comparison is locked. Intermediate values are model outputs only. No scores have been computed at this commit.

| Model | WT forecast at 96 h | Null forecast at 96 h |
| --- | ---: | ---: |
| Hold | 179.67 | 57.37 |
| Linear | 227.72 | 57.79 |
| Shared percentage | 210.69 | 67.27 |
| Separate percentages | 245.26 | 57.79 |

The SHA-256 of the full-precision forecast JSON is `89448ed09b5d76728b19017d99ed9934904264a64b47c7d7684869c6f1452d60`.

Source measurements reshaped from [Dombrovski et al., Fig. 3e](https://doi.org/10.1038/s41586-025-09037-4), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
