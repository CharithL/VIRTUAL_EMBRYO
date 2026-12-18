# Human development through day 39

Day 39 means 39 days after fertilization. Carnegie stages describe anatomy. A stage and a day are not interchangeable. The first task is to estimate changes in cell populations. Predicting anatomy, connectivity and function each requires its own measurements.

## Evidence and corrections

Read the [HOSTA review](CHARITH-HOSTA-Review.pdf) for the revised sample counts, screenshots, grouped gene-expression check and proposed CS11 test. The [interim review](CHARITH-Interim-Review.pdf) covered reports A–D before E and the HOSTA supplement review. These are assessments with overlapping sources. Their agreement does not provide independent validation.

| Original assessment | Role |
| --- | --- |
| [A · Reconstructing continuous human development](sources/A-reconstructing-human-development.pdf) | Model design and evidence by stage |
| [B · Reconstruction feasibility](sources/B-reconstruction-feasibility.pdf) | Species differences and validation |
| [C · Hybrid blueprint](sources/C-hybrid-blueprint.pdf) | Tissue mechanics and cell-state hypotheses |
| [D · Virtual human embryo](sources/D-virtual-human-embryo.pdf) | Shuffled controls and prediction tasks |
| [E · Day 39 assessment](sources/E-day-39-assessment.pdf) | Limits of snapshot inference and an open question about HOSTA sample counts |

The [foundational report](sources/foundational-development.pdf) and [developmental systems investigation](sources/fertilization-to-intelligence.txt) address the larger question of how anatomy and function develop together. The original reports are preserved as supplied. The fifth report refers to separate CSVs that were not attached.

## Reproduce the existing HOSTA check

From this directory, use Python 3.9 or newer with the standard library.

```sh
sha256sum -c SHA256SUMS
python3 hosta/check_hosta.py hosta/source > /tmp/charith-hosta.json
diff -u hosta/results.json /tmp/charith-hosta.json
```

The [script](hosta/check_hosta.py) reads supplementary tables 2–3 and Extended Data Fig. 5c. The [saved output](hosta/results.json) counts 647 middle values beyond both endpoints among 1,395 gene and group pairs. These data pool CS7–8, CS9–10 and CS11–13. The calculation does not withhold CS11, fit a predictive model or measure the value of adding other species.

The single-cell counts for CS10, CS11 and CS12 are 2, 3 and 2 embryos respectively. Spatial data for CS11 represent one additional embryo. The [authors’ spatial mapping code](https://github.com/jxxlab/HOSTA/blob/5c2720dee06f023380037b85bb631cf68fc29637/Figure2.txt#L351-L354) uses a reference that includes CS11. Avoid using those annotations as an independent test of CS11.

## Source material

Jiang et al., [Spatiotemporal transcriptomic atlas of human embryos from gastrulation to early organogenesis](https://doi.org/10.1038/s41556-026-02128-y), Nature Cell Biology (2026). [Supplementary figures](hosta/source/), [reporting summary](hosta/source/41556_2026_2128_MOESM2_ESM.pdf), [sample tables](hosta/source/41556_2026_2128_MOESM3_ESM.xlsx) and [figure data](hosta/source/41556_2026_2128_MOESM4_ESM.xlsx) are preserved from the uploads. One byte-identical duplicate of the sample workbook was omitted. The supplied [portal](http://whmlab.ioz.ac.cn/HOSTA/) screenshots show the [cell map](hosta/source/portal-1.webp), [tissue sections](hosta/source/portal-2.webp) and [remaining labels and CS9](hosta/source/portal-3.webp). Third-party material remains subject to its source terms. No restricted sequencing data are included.

The figures PDF exceeds the single-upload size accepted by the GitHub connection. Its four numbered parts preserve the publisher file byte for byte. To restore and verify it from this directory, run the following commands. The audit only needs the two intact workbooks.

```sh
cat hosta/source/41556_2026_2128_MOESM1_ESM.pdf.part-* > hosta/source/41556_2026_2128_MOESM1_ESM.pdf
sha256sum -c hosta/FIGURES.sha256
```
