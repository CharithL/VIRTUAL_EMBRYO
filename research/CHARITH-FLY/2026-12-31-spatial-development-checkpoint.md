# CHARITH-FLY — Spatial development checkpoint
Date: 2026-12-31. Research frozen at user request; no new experiments or training. Prior evidence guide dated 2026-12-29 remains intact. This is a handoff of the preceding chat audit, not an independent replication.

## Evidence and turning points
- A: [Green et al. 2026](https://doi.org/10.1016/j.cub.2026.07.043), [preprint](https://doi.org/10.64898/2026.03.30.715196): early position (2–3 cell diameters from mesectoderm), scute and lethal of scute expression associated with subsequent neuroblast selection; preprint Fig. 3 odds ratios approximately 14 and 7 per SD respectively. Independent embryo forecasting and raw data access unresolved.
- A/B: [Amat 2014](https://doi.org/10.1038/nmeth.3036), [supplement](https://www.janelia.org/sites/default/files/Library/Amat%202014.SOM_.pdf): NervousSystem.mat described as 295 neuroblasts, 116820 validated points, 30-second sampling, illustrated 2.9–5.4 h AEL, XYZ, parent IDs, ten subtype annotations and physical scale. File retrieval and independent embryo IDs unresolved. Tracking is not itself forecasting.
- B: [Neuroectoderm morphogenesis](https://arxiv.org/abs/2405.18382): myosin/E-cadherin and tissue movement model.
- B: [Serna-Morales 2023](https://doi.org/10.1016/j.devcel.2023.03.019): ECM/collagen IV tension and CNS condensation, initial approximately 3 h asymmetric shortening followed by approximately 9 h slower phase. [Karkali 2022](https://doi.org/10.1016/j.devcel.2022.03.007): viscoelastic oscillatory VNC contraction. These motivate richer mechanics than M5 springs; do not establish that a new model will improve forecasts.
- B: [SOCS](https://doi.org/10.1038/s41467-026-74927-8) structural correspondence using both geometries; [Petkova 2019](https://doi.org/10.1016/j.cell.2019.01.007) four gap genes decode position at approximately 1% precision; [optic lobe cartography](https://doi.org/10.1016/j.ydbio.2026.01.013); [DREAM spatial challenge](https://doi.org/10.26508/lsa.202000867). Reconstruction is not future prediction.
- C/D: no new decisive pioneer/tract forecast evidence in this checkpoint; retain prior evidence guide priorities.

## Model/code audit carried over from preceding chat
- [CytoBridge](https://github.com/zhenyiizhang/cytobridge-spatial), [paper](https://doi.org/10.64898/2026.11.04.764438), pin d0082093d2136a69092c58ecd49bc192d347eedd. Prior chat recalculated 297 benchmark entries: first-place finishes across 11 spatial tests: linear OT 5, CytoBridge 3, MOSCOT 2, stVCR 1; linear OT beat CytoBridge 8/11. [Source](https://github.com/zhenyiizhang/cytobridge-spatial/blob/d0082093d2136a69092c58ecd49bc192d347eedd/reproduction/benchmark/source_data/target_means.csv). Interaction ablation improved 7/16 spatial outcomes (zebrafish 4/4, chicken heart 3/3, mouse organogenesis 0/3, axolotl brain 0/4, Alzheimer mouse brain 0/2); all-stage reconstruction, not prospective forecast. [Source](https://github.com/zhenyiizhang/cytobridge-spatial/blob/d0082093d2136a69092c58ecd49bc192d347eedd/reproduction/supplementary_figures/data/interaction_ablation/paired_target_errors.csv). 3D code support does not establish 3D biological forecast.
- [CellTRIP](https://github.com/daifengwanglab/CellTRIP), [journal](https://doi.org/10.1038/s43588-026-01102-w): preprint spatial reconstruction MSE 90.41 vs MLP 333.86 and KNN 360.33. E16–18h reconstructed between E14–16h and L1. [Notebook](https://github.com/daifengwanglab/CellTRIP/blob/d45c7e8b25f5fa67ba62f368bc3769424e7c343d/scripts/flysta_generate.ipynb) lists four incorrect-mask runs and five corrected runs; final checkpoint provenance unresolved, not proof of invalid published results.
- [MorphoSim](https://github.com/XiangyuKuang/MorphoSim), [paper](https://doi.org/10.1038/s41540-023-00265-w): adhesion, repulsion, membrane deformation, volume and confinement; measured division order/axes/ratios supplied. Public Script/main.m disables division around line 118; complete implementation unresolved. C. elegans comparison, not fly validation.
- [stVCR](https://github.com/QiangweiPeng/stVCR): aligned snapshots, tissue transition constraints, growth particles. [DynaST](https://github.com/GYQ-form/DynaST): tutorial supplies five snapshots and nearest observed integration origin. [Spateo](https://github.com/aristoteleo/spateo-release): later geometry used in matching. [SOCS](https://github.com/algo-bio-lab/SOCS): source/destination geometry. [Chreode](https://github.com/MufanQiu/Chreode): synthetic rectangle spatial experiment. [MultiCell](https://github.com/HaiqianYang-MechE/MultiCell): tissue graph events. [SimuCell3D](https://github.com/abcucberkeley/simucell3d): explicit division and force updates. [novoSpaRc](https://github.com/rajewsky-lab/novosparc) and [Tangram](https://github.com/broadinstitute/Tangram): spatial reference mapping. Unpinned code observations require version verification.

## Decision and remaining searches (ordered)
1. Retrieve Amat tracks and independent embryo IDs.
2. Retrieve Green individual early expression, position and eventual fate data.
3. Check compatibility of stages, cell identities, units and specimens between Green and Amat; do not assume same-animal linkage.
4. Obtain CNS mechanics movies, parameters and finite-element code.
5. Trace CellTRIP corrected masks to published checkpoints.
6. Test feasibility of genuine 3D beyond-final-training-stage CytoBridge forecast.
7. Locate complete MorphoSim division code.
8. Search newer live-microscopy individual trajectory prediction methods.
9. Find independent unseen perturbation validations.
10. Expand references, citations, similar articles and repositories to saturation; saturation not established.

## Handoff
Prioritize neuroblast selection, then measured movements, then molecular-to-mechanical tissue geometry. These are candidate linked modules, not a validated chain. Next decisive action: verify raw data and independent specimen availability before designing tests. Proposed tests must preregister early cutoff, horizon, position-only/stage-only or persistence baselines, physical displacement errors or fate calibration, embryo-level splits, uncertainty and separate perturbation evaluation. No future anatomy or outcome-derived labels as inputs. No model run authorized here. Numerical findings above are preserved from the preceding chat audit and have not been independently rechecked during this push.

## Follow-up · 1 January 2027

[Consolidated cell-position review and article archive](2027-01-01-cell-position-review/README.md) supersedes the earlier access status. The original publisher Amat supplement was recovered: 75,744 rows, 450 frames and 300 branching nodes. Independent neuroblast specimens and the published count discrepancy remain unresolved. See [data source and extraction code](2027-01-01-cell-position-review/amat/) and [updated research journey](../gpt-charith-2026-12-28/JOURNEY.md). The dated findings above are retained as the historical checkpoint.
