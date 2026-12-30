"""Read-only audit of the three public Spateo v2 files. No model is fitted.
Requires Python 3, h5py and numpy. Run with one path per file, in this order:
python audit.py E7-9h_cellbin_tdr_v2.h5ad E9-10h_cellbin_tdr_v2.h5ad E9-10h_cellbin_tdr_v2_CNS.h5ad
The output is a JSON summary. Inputs are the exact H5AD files linked in the report.
"""
import sys, json, hashlib
from pathlib import Path
from contextlib import ExitStack
import numpy as np
import h5py

def obs(f, key):
    x = f["obs/" + key][:]
    cat = "obs/__categories/" + key
    if cat not in f:
        return x
    assert np.all(x >= 0)
    return f[cat][:][x]

def xyz(f, key):
    return f["obsm/" + key][:]

def cns(f):
    return obs(f, "anno_tissue") == b"CNS"

def digest(path):
    with open(path, "rb") as src:
        sha = hashlib.sha256()
        for chunk in iter(lambda: src.read(2**20), b""):
            sha.update(chunk)
        return sha.hexdigest()

def metadata(f):
    sel = cns(f)
    names, counts = np.unique(obs(f, "anno_cell_type")[sel], return_counts=True)
    ids = obs(f, "_index")
    assert len(set(ids)) == len(ids)
    assert np.isfinite(xyz(f, "tdr_spatial")).all()
    n = f["layers/unspliced"]
    # The distributed objects store the unspliced layer as a CSR matrix.
    assert len(n["indptr"]) == len(ids) + 1
    totals = np.diff(np.cumsum(np.r_[0., n["data"][:]],dtype=float)[n["indptr"][:]])
    return dict(stage_labels=np.unique(obs(f,"actual_stage")).astype(str).tolist(),
        sample_prefixes=sorted({t.decode().rsplit("_S",1)[0] for t in obs(f,"slices")}),
        slices=len(set(obs(f, "slices"))), cell_bins=len(ids), cns_bins=int(sel.sum()),
        genes=len(f["var/_index"]), cns_labels={k.decode():int(m) for k,m in zip(names,counts)},
        median_unspliced_CNS=float(np.median(totals[sel])),
        scale_unit=f["uns/spatial/scale_unit"][()].decode(),
        obsm_keys=list(f["obsm"]), uns_keys=list(f["uns"]), layers=list(f["layers"]),
        raw_file_sha256=digest(f.filename))

def audit(a,b,s):
    info = {label:metadata(f) for label,f in zip(("early","later","later_subset"),(a,b,s))}
    assert not (set(obs(a, "_index")) & set(obs(b, "_index")))
    pos = {v:i for i,v in enumerate(obs(b, "_index"))}
    subset = np.array([pos[u] for u in obs(s, "_index")])
    assert np.all(cns(b)[subset])
    assert np.array_equal(xyz(b,"3d_align_spatial")[subset], xyz(s,"3d_align_spatial"))
    # Link the later coordinates inside the early file by exact triples, with no tolerance.
    look = {tuple(x):i for i,x in enumerate(xyz(b,"tdr_spatial"))}
    assert len(look) == len(obs(b,"_index"))
    stored = a["uns/latter_models_align"]
    idx = np.array([look[tuple(y)] for y in stored["raw_Y"][:]])
    assert np.array_equal(xyz(b,"3d_align_spatial")[idx], stored["mapping_Y"][:])
    assert np.array_equal(xyz(b,"tdr_spatial")[idx], stored["raw_Y"][:])
    marked = np.isin(np.arange(len(pos)),idx)
    info["comparison"] = dict(
        common_genes=len(set(a["var/_index"][:]) & set(b["var/_index"][:])),
        common_cell_ids=0, same_individual_early_late_pairs_verified=0,
        later_subset_exact_ids_and_positions=len(subset),
        later_CNS_outside_subset=int(cns(b).sum()-len(subset)),
        later_coordinate_rows_stored_in_early=len(idx),
        distinct_later_cells_in_early=int(marked.sum()),
        distinct_later_CNS_in_early=int((cns(b)&marked).sum()),
        distinct_later_subset_in_early=int(marked[subset].sum()))
    return info, marked, subset

if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    with ExitStack() as files:
        inputs=[files.enter_context(h5py.File(Path(p),"r")) for p in sys.argv[1:]]
        print(json.dumps(audit(*inputs)[0], indent=2))
