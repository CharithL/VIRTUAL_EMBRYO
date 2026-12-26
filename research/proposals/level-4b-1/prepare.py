"""Level 4B-0 ingest: ZSCAPE reference -> per-embryo, per-half, per-gene count sums.

Reads ONLY the ZSCAPE reference (normal) release and the Level 4 normal split.
Never opens the perturbation expression matrix.

Written against the formats described in ../level-4/DATA.md. The format checks below
are deliberately loud: if one fails, fix the column name here rather than guessing
downstream.

Usage:
    python prepare.py --meta  zscape_reference_cell_metadata.csv.gz \
                      --genes zscape_reference_gene_metadata.csv.gz \
                      --mtx   zscape_reference_raw_counts.mtx.gz \
                      --split ../level-4/normal-split.csv \
                      --out   level4b0_halves.npz
"""
import argparse, csv, gzip, hashlib, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pandas as pd

from splits import half_rank

# SHA-256 of the three ZSCAPE reference objects, from ../level-4/DATA.md.
# 4B-0 checked these in chat and not in the repo, which the audit flagged.
EXPECT = {
    "meta":  "48c6aac585dda7a846cfb211ca72ae1c53013d27878eda052e4bee17241dbb1e",
    "genes": "2474ae0d453448da321e7540c48703b86030c406f2ee3b293ffedaaba31f0072",
    "mtx":   "824b2b827ec2471df9b9af8704ddb51d0338cbbdc75d604d884561b172dea091",
}


def verify(path, expected, label):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
    got = h.hexdigest()
    if got != expected:
        sys.exit(f"SHA-256 MISMATCH for {label}\n  expected {expected}\n  got      {got}")
    print(f"sha256 ok: {label}")

CELL_KEYS = ("cell", "cell_id", "Cell", "barcode", "sample_name")
EMB_KEYS = ("embryo", "embryo_id", "Embryo")
AGE_KEYS = ("timepoint", "hpf", "stage", "time")
GENE_KEYS = ("id", "gene_id", "ensembl_id", "gene_short_name")
CHUNK = 5_000_000


def pick(fields, cands, what):
    for c in cands:
        if c in fields:
            return c
    sys.exit(f"FORMAT CHECK FAILED: no {what} column among {cands}.\n"
             f"Columns present: {list(fields)}")


def main():
    ap = argparse.ArgumentParser()
    for f in ("meta", "genes", "mtx", "split", "out"):
        ap.add_argument("--" + f, required=True)
    a = ap.parse_args()

    # ---- verify inputs before reading any of them -------------------------
    t = time.time()
    for k in ("meta", "genes", "mtx"):
        verify(getattr(a, k), EXPECT[k], k)
    print(f"input verification {time.time()-t:.0f}s")

    # ---- the 392 development embryos --------------------------------------
    keep = set()
    with open(a.split, newline="") as fh:
        for row in csv.DictReader(fh):
            if row["use"].strip() == "development":
                keep.add(row["embryo"].strip())
    print(f"development embryos in split file: {len(keep)}")
    assert len(keep) == 392, f"expected 392 development embryos, got {len(keep)}"

    # ---- cell metadata, in matrix column order ----------------------------
    t = time.time()
    cells = []
    with gzip.open(a.meta, "rt", newline="") as fh:
        rd = csv.DictReader(fh)
        cn = pick(rd.fieldnames, CELL_KEYS, "cell name")
        en = pick(rd.fieldnames, EMB_KEYS, "embryo")
        an = pick(rd.fieldnames, AGE_KEYS, "age")
        n_meta = 0
        for i, row in enumerate(rd, start=1):
            n_meta = i
            e = (row[en] or "").strip()
            if e in keep:
                cells.append((i, (row[cn] or "").strip(), e, (row[an] or "").strip()))
    print(f"metadata rows {n_meta:,}; cells in development embryos {len(cells):,} "
          f"({time.time()-t:.0f}s)")
    assert cells, "no cells matched the development embryo IDs - check the embryo column"

    # ---- half assignment: splits.half_rank is the single implementation ---
    by_emb = {}
    for idx, name, e, age in cells:
        by_emb.setdefault(e, []).append((idx, name, age))
    embryos = sorted(by_emb)
    pos = {e: k for k, e in enumerate(embryos)}
    emb_age = {}
    col_half = np.full(n_meta + 1, -1, dtype=np.int8)
    col_emb = np.full(n_meta + 1, -1, dtype=np.int32)
    for e, lst in by_emb.items():
        emb_age[e] = lst[0][2]
        names = [n for _, n, _ in lst]
        assert len(set(names)) == len(names), f"duplicate cell names within embryo {e}"
        hr = half_rank(names)
        for idx, name, _ in lst:
            col_half[idx] = hr[name]
            col_emb[idx] = pos[e]
    n_emb = len(embryos)
    print(f"embryos {n_emb}; nuclei retained {int((col_half >= 0).sum()):,}")

    # ---- genes -------------------------------------------------------------
    with gzip.open(a.genes, "rt", newline="") as fh:
        rd = csv.DictReader(fh)
        gk = pick(rd.fieldnames, GENE_KEYS, "gene id")
        gene_ids = [(r[gk] or "").strip() for r in rd]
    n_genes = len(gene_ids)
    print(f"genes {n_genes:,}")

    # ---- stream the matrix -------------------------------------------------
    n_bins = n_emb * 2 * n_genes
    sums = np.zeros(n_bins, dtype=np.float64)
    t = time.time()
    seen = 0
    nch = 0
    first = True
    dims = None
    reader = pd.read_csv(a.mtx, sep=r"\s+", comment="%", header=None,
                         names=["r", "c", "v"], dtype=np.int64,
                         chunksize=CHUNK, engine="c")
    for ch in reader:
        r = ch["r"].to_numpy(); c = ch["c"].to_numpy(); v = ch["v"].to_numpy()
        if first:                                     # first data row is the dims line
            dims = (int(r[0]), int(c[0]), int(v[0]))
            print(f"matrix: {dims[0]:,} rows x {dims[1]:,} cols, {dims[2]:,} entries")
            assert dims[0] == n_genes, \
                f"rows ({dims[0]}) != genes ({n_genes}); matrix may be transposed"
            assert dims[1] == n_meta, f"cols ({dims[1]}) != metadata rows ({n_meta})"
            r, c, v = r[1:], c[1:], v[1:]
            first = False
        h = col_half[c]
        m = h >= 0
        if m.any():
            idx = (col_emb[c[m]].astype(np.int64) * 2 + h[m]) * n_genes + (r[m] - 1)
            sums += np.bincount(idx, weights=v[m].astype(np.float64), minlength=n_bins)
        seen += len(r)
        nch += 1
        if nch % 20 == 0:
            print(f"  {seen:,} / {dims[2]:,} entries  ({time.time()-t:.0f}s)", flush=True)
    assert seen == dims[2], f"entry count mismatch: read {seen}, header said {dims[2]}"

    counts = np.rint(sums).astype(np.int64).reshape(n_emb, 2, n_genes)
    np.savez_compressed(
        a.out,
        counts=counts,
        embryos=np.array(embryos),
        ages=np.array([emb_age[e] for e in embryos]),
        gene_ids=np.array(gene_ids),
    )
    print(f"wrote {a.out}; total counts retained {int(counts.sum()):,}")
    print("CHECK against DATA.md: it reports 253,055 nuclei and 300,318,295 counts "
          "for these 392 embryos.")


if __name__ == "__main__":
    main()
