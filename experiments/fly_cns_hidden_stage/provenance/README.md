# Provenance

- archive.json is the source archive, its publisher record, and the SHA-256 of all 43 member files.
- crosswalk.csv has one row per member. Age comes from the file name and collection window from the ID. Section count, stage, bins and depth are published Table S1 values from [the atlas audit](../../../research/atlas-audit-2026-12-30/flycheck.json), which holds seven specimens. The other rows are completed after scoring if the full table can be recovered.
- The earlier extract flysta3d_30_embryos_cell_positions.npz (12,778,944 bytes, SHA-256 d7825ad57c4a74ad988ad5a3763a44e82bf5ae5a426e547f6676cad544ffd2eb) kept positions, labels and sections of the 30 usable embryos. It lost the bin IDs and all RNA, so this experiment goes back to the original archive.
- No raw data, coordinates or expression values are stored in this repository.
