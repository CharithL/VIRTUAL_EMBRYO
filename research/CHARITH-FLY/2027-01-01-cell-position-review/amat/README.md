# CHARITH | Curated early Drosophila nervous-system tracks
31 December 2026 • Data audit for questions A/B • No forecasting, model fitting or training.

Derived coordinate tables courtesy of the experimental data of Amat F, Lemon W, Mossing DP et al., Nature Methods 11, 951–958 (2014), doi:10.1038/nmeth.3036, Fig. 5, Supplementary Data 1. Cite the original authors. This private research extract does not change the original source terms. Check permissions before redistributing.

Publisher ZIP
https://static-content.springer.com/esm/art%3A10.1038%2Fnmeth.3036/MediaObjects/41592_2014_BFnmeth3036_MOESM249_ESM.zip
SHA-256 bf487eed7628abb6d7d3050ddc4fe6a5d65a03f21944f6dc50a88f8ce7a2b09f
NervousSystem.mat SHA-256 e280eb8437ac0a24ec0fa936257076b69a42504fae27694bb469b7b4927b3c22
Original archive includes Readme.pdf. Recreate tables with Python 3, numpy and scipy using python extract.py archive.zip output_directory. No original binaries are bundled.

## What each table means

- observations.csv contains all 75,744 distinct nucleus-time observations. A CATMAID node is one point. Reconstruct paths by linking parent_node_id to node_id. A parent of -1 means no previous node. A one-child edge usually represents continued observation. A two-child node marks an annotated split. A track ending does not establish cell death. Neither the 208 roots nor the 508 ends count biological replicates. No embryo identifier is supplied. Treat this as one reconstruction.
- Coordinates in µm are the supplied pixel coordinates multiplied by stackResolution in XYZ order (0.40625, 0.40625, 2.031). No origin shift, registration, smoothing or subtraction of global tissue motion. Frames 0–449 are 30 seconds apart. The bundled readme uses 175 min post fertilization for frame zero, the supplementary PDF describes approximately 2.9 hours after egg laying. Use elapsed_s and verify staging before aligning studies.
- type_anchors_for_audit_only.csv contains only explicit node labels. Six code-zero entries are unresolved. 200 entries have valid codes 1–10. Of 206 anchors, 205 occur at frame 180 and one at 175. These are late, position-informed annotations. Never use them, IDs, row order, descendant counts or future observability as prediction inputs. Do not spread an anchor to every descendant. The curated set is selected on eventual neural lineage and lacks a representative negative cohort for fate classification.
- branch_points.csv contains 300 annotated two-child nodes. The daughters are sorted by ID with no implied cell fate. gaps.csv flags two parent edges spanning two frame intervals. No imputation.
- coverage.csv follows each starting node at 1, 5 and 15 minutes until the target, first branch, end or nonconsecutive observation. Counts are descriptive and windows overlap. window_100_130.csv and window_180_210.csv preserve all starts. Continuous coordinates are supplied only on unbranched gapless paths. endpoint_ids counts all recorded descendant nodes exactly at target, even after a branch. One observed descendant does not establish no division. All columns after z0_um are outcomes or quality checks.
- The article reports 295 neuroblasts and 116,820 validated data points. Those figures cannot be reproduced as row counts from this released matrix. The reason is unresolved. The type-map count and the biological number of neuroblasts measure different things.

## Use

A descriptive check at frames 100–130 gives median Euclidean displacement 32.44 µm (interquartile range 23.56–44.53) for 204 continuous paths. This includes tissue movement. This window was selected after inspection. Neither it nor any split within this file establishes accuracy on independent embryos. For a formal test, identify additional animals, lock cutoffs and score one result per animal. Separate prediction of a split from conditional prediction of its two positions. Do not infer local contact from nuclear distances alone.
