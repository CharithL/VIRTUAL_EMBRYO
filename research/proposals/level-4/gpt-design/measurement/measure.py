"""Normal-only split-half reliability. No prediction, training or challenge file."""
import argparse
import csv
import gzip
from hashlib import sha256
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import numpy as np
import pandas as pd
import scipy
from scipy.stats import rankdata

HERE = Path(__file__).resolve().parent
NC, NE, NN, NG = 1241018, 392, 253055, 32031
STAGES = range(18, 37, 2)
PINS = {
    "cell_metadata.csv.gz": "48c6aac585dda7a846cfb211ca72ae1c53013d27878eda052e4bee17241dbb1e",
    "gene_metadata.csv.gz": "2474ae0d453448da321e7540c48703b86030c406f2ee3b293ffedaaba31f0072",
    "raw_counts.mtx.gz": "824b2b827ec2471df9b9af8704ddb51d0338cbbdc75d604d884561b172dea091",
}
def check(ok, message):
    if not ok:
        raise ValueError(message)

def digest(path):
    h = sha256()
    with open(path, "rb") as handle:
        for b in iter(lambda: handle.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def inputs(data, manifest, scratch):
    files = {k: data / ("zscape_reference_" + k) for k in PINS}
    for k, path in files.items():
        check(digest(path) == PINS[k], str(path))
    check(digest(manifest) == "139381263e38f0c1fdeae37e63af946a4f6fb0fc2161eadd884bb27b1153ae14",
          "manifest version")
    mask = HERE / "panel.txt"
    check(digest(mask) == "4addb389e44fbcd4a5f3b2e1ac2c1e26b49ba794dec5b93231f28781e5fc2d88",
          "panel version")
    bits = np.frombuffer("".join(mask.read_text().split()).encode(), dtype="S1")
    panel = np.flatnonzero(bits == b"1")
    genes = pd.read_csv(files["gene_metadata.csv.gz"], usecols=["id"]).id.to_numpy()
    check(len(bits) == len(genes) == len(set(genes)) == NG and len(panel) == 25194, "panel")
    m = pd.read_csv(manifest).query("use == 'development'").reset_index(drop=True)
    check(len(m) == m.embryo.nunique() == NE and m.nuclei.sum() == NN and
          m.nuclei.min() >= 100 and set(m.hpf) == set(STAGES), "development split")
    well = m.embryo.str.extract(r"-(P[0-9]+)_([A-H])([0-9]+)$")
    check(well.notna().all().all(), "plate and well")
    m["plate"], m["row"], m["col"] = well[0], well[1].map(ord)-64, well[2].astype(int)
    check(m.groupby("hpf").plate.nunique().max() == 1, "age strata")
    columns = ["cell", "n.umi", "perc_mitochondrial_umis", "timepoint", "hash_umis",
               "top_to_second_best_ratio", "expt", "num_genes_expressed",
               "gene_target", "embryo", "temp"]
    keep = []
    size = 0
    for part in pd.read_csv(files["cell_metadata.csv.gz"], usecols=columns, chunksize=50000):
        size += len(part)
        keep.append(part[part.embryo.isin(m.embryo)].copy())
    cells = pd.concat(keep)
    cells["unit"] = cells.embryo.map(dict(zip(m.embryo, m.index))).astype(int)
    check(size == NC and len(cells) == NN and cells.index.is_unique and
          (cells.expt == "expt2").all() and (cells.gene_target == "ctrl-uninj").all() and
          (cells.temp == "28C").all() and
          np.array_equal(cells.timepoint, m.hpf.to_numpy()[cells.unit]) and
          np.array_equal(np.bincount(cells.unit), m.nuclei), "allowlist")
    index = np.zeros((2, NC), dtype=np.uint32)
    index[0, cells.index] = np.arange(1, NN+1)
    index[1, cells.index] = cells["n.umi"].to_numpy()
    index.tofile(scratch / "allow")
    cells = cells.reset_index(drop=True)
    for key in ["hash_umis", "top_to_second_best_ratio"]:
        cells[key] = np.log1p(cells[key].astype(float))
    groups = cells.groupby("unit")
    qc = pd.DataFrame(dict(
        yield_log=np.log(m.nuclei), depth_log=np.log(groups["n.umi"].mean()),
        mito=groups["perc_mitochondrial_umis"].mean(), hash_log=groups.hash_umis.mean(),
        ratio_log=groups.top_to_second_best_ratio.median(), row=m.row, col=m.col,
        genes_log=np.log(groups.num_genes_expressed.mean())))
    check(np.isfinite(qc).all().all(), "technical summaries")
    binary, coords = scratch / "select", scratch / "normal.bin"
    subprocess.run(["cc", "-O3", "-std=c11", str(HERE / "select.c"), "-o", str(binary)], check=True)
    with subprocess.Popen(["gzip", "-dc", str(files["raw_counts.mtx.gz"])],
                          stdout=subprocess.PIPE) as child, coords.open("wb") as handle:
        subprocess.run([str(binary), str(scratch / "allow")], stdin=child.stdout,
                       stdout=handle, check=True)
        check(child.wait() == 0, "gzip")
    triples = np.memmap(coords, dtype=np.uint32, mode="r").reshape(-1, 3)
    return m, cells, qc, panel, genes, triples

def ordering(cells, repeat):
    prefix = "" if repeat == 0 else f"B0:{repeat}:"
    keys = [(sha256((prefix + name).encode()).digest(), i)
            for i, name in enumerate(cells.cell)]
    ordinal = np.zeros(NN, dtype=np.int32)
    for idx in cells.groupby("unit").indices.values():
        ordinal[sorted(idx, key=keys.__getitem__)] = np.arange(len(idx))
    return ordinal

def aggregate(triples, units, ordinal, limit):
    # Hash-alternating halves. Fixed sizes use the first 2*limit nuclei.
    slot = (2*units + ordinal % 2).astype(np.int64)
    if limit:
        slot[ordinal >= 2*limit] = -1
    result = np.zeros((NE*2,NG), dtype=np.int32)
    for start in range(0, len(triples), 3000000):
        nucleus, gene, value = triples[start:start+3000000].T
        block = slot[nucleus]
        if limit:
            sel = block >= 0
            block, gene, value = block[sel], gene[sel], value[sel]
        np.add.at(result, (block, gene), value.astype(np.int32))
    return result.reshape(NE,2,NG)

def design(q, variant):
    # Within each age. QR-equivalent orthogonal projection by SVD.
    if variant == "age":
        return np.ones((len(q),1))
    x = q.iloc[:, :7].to_numpy().copy()
    total = x[:,0] + x[:,1]
    x = np.column_stack([x, (total - total.mean())**2])
    if variant == "strict":
        position = pd.get_dummies(q[["row","col"]].astype(str), dtype=float)
        x = np.column_stack([x, position, q.genes_log])
    x -= x.mean(axis=0)
    x /= np.maximum(x.std(axis=0), 1e-12)
    return np.column_stack([np.ones(len(q)), x])

def projector(x):
    u, s, _ = np.linalg.svd(x, full_matrices=False)
    u = u[:, s > s[0]*1e-9]
    return np.eye(len(x)) - u @ u.T

def pair_filter(q):
    # Three nearest same-age neighbours, directed. Repeated endpoints are kept.
    x = q.iloc[:, :5].to_numpy()
    x = (x-x.mean(0)) / np.maximum(x.std(0), 1e-12)
    dist = ((x[:,None]-x[None,:])**2).sum(2)
    np.fill_diagonal(dist, np.inf)
    j = np.argsort(dist, axis=1, kind="stable")[:,:3].ravel()
    return np.repeat(np.arange(len(q)), 3), j

def gram(half):
    a, b = half[:,0], half[:,1]
    c = a @ b.T
    return np.stack([c + c.T, a @ a.T + b @ b.T])

def estimate(G, q, method):
    if method == "nearest":
        i, j = pair_filter(q)
        v = (G[:,i,i] + G[:,j,j] - 2*G[:,i,j]).mean(axis=1)
    else:
        proj = projector(design(q, method))
        v = np.einsum("kij,ij->k", G, proj) * (2 / (len(q)-1))
    check(v[1]>0, "undefined reliability")
    return v[0]/v[1], v[1]

def ranks(counts, idx, thin, seed):
    # Ranks in each half-panel separately. No expression floor.
    rng = np.random.Generator(np.random.PCG64(seed))
    parts, floors = [], []
    for side in idx:
        data = counts[:,:,side].copy()
        if thin:
            floor = int(data.sum(2).min())
            check(floor>0, "empty half-panel")
            for i in range(len(data)):
                for k in (0,1):
                    data[i,k] = rng.multivariate_hypergeometric(data[i,k],floor)
            floors.append(floor)
        vals = rankdata(data, axis=2, method="average")
        parts.append((vals - (len(side)+1)/2) / len(side))
    return np.concatenate(parts,axis=2), min(floors) if thin else 0

def analyse(data, manifest, tmp, out):
    m, cells, qc, panel, genes, triples = inputs(data, manifest, tmp)
    print("Verified normal sample counts. Reducing selected coordinates.", flush=True)
    rows, jack, balance, ledger = [], [], [], []
    units = cells.unit.to_numpy()
    for repeat in range(4):
        ordinal = ordering(cells, repeat)
        prefix = f"B0-mask:{repeat}:"
        idx = np.split(np.array(sorted(panel, key=lambda i:
                      sha256((prefix + genes[i]).encode()).digest())), 2)
        ledger.append(dict(repeat=repeat, size=len(idx[0]), ordered_masks_sha256=
                           sha256(genes[np.concatenate(idx)].astype("S32").tobytes()).hexdigest(),
                           ordinal_sha256=sha256(ordinal.astype("<i4").tobytes()).hexdigest()))
        for limit in ([0,50,100,200,300] if not repeat else [0]):
            counts = aggregate(triples, units, ordinal, limit)
            if not limit:
                check(np.array_equal(counts.sum((1,2)),cells.groupby("unit")["n.umi"].sum()),
                      "embryo UMI totals")
                check(np.all(np.bincount(2*units+ordinal%2).reshape(NE,2)[:,1]==m.nuclei//2),
                      "half sizes")
                native = {}
            for t in STAGES:
                ids = np.flatnonzero((m.hpf == t) & (m.nuclei >= 2*limit))
                if len(ids)<10:
                    continue
                q = qc.iloc[ids].reset_index(drop=True)
                if repeat == 0 and not limit:
                    i, j = pair_filter(q)
                    for k in q.columns:
                        x = q[k].to_numpy()
                        delta = np.abs(x[:,None]-x)
                        balance.append([t,k,delta[np.triu_indices(len(x),1)].mean(),delta[i,j].mean()])
                for mode in (["native"] if not limit else ["same_embryos_native","fixed_n","fixed_n_umi"]):
                    floor = 0
                    if mode == "same_embryos_native":
                        G = native[t][:,m.nuclei[m.hpf==t].to_numpy()>=2*limit,:]
                        G = G[:,:,m.nuclei[m.hpf==t].to_numpy()>=2*limit]
                    else:
                        values, floor = ranks(counts[ids],idx,mode=="fixed_n_umi",
                                              470000 + 100*limit+t)
                        G = gram(values)
                        if mode == "native":
                            native[t] = G
                    for method in (["age","nearest","technical","strict"] if not limit else ["age","technical"]):
                        r, energy = estimate(G, q, method)
                        rows.append([repeat,limit,mode,t,m.plate[ids[0]],len(ids),floor,
                                     method,r,energy/(2*len(panel))])
                        if mode=="native" and method=="technical" and not repeat:
                            leave = []
                            for h in range(len(q)):
                                use = np.arange(len(q)) != h
                                leave.append(estimate(G[:,use,:][:,:,use],q.loc[use],method)[0])
                            jack.append((len(q)-1)*np.var(leave))
            print(f"Completed measurement repeat={repeat} per_half={limit}", flush=True)
    result = pd.DataFrame(rows,columns=["repeat","limit","mode","hpf","block","embryos",
                                         "min_panel_umi","adjustment","R","mean_delta_sq"])
    result.to_csv(out/"by-age.csv",index=False,float_format="%.9g")
    summary = result.groupby(["repeat","limit","mode","adjustment"],sort=False).agg(
        ages=("hpf","size"),embryos=("embryos","sum"),R=("R","mean"),
        min_R=("R","min"),max_R=("R","max")).reset_index()
    summary.to_csv(out/"summary.csv", index=False,float_format="%.9g")
    pd.DataFrame(balance,columns=["hpf","feature","mean_absolute_gap_all",
                                  "mean_absolute_gap_nearest"]).to_csv(
                                  out/"balance.csv",index=False,float_format="%.9g")
    p = result.query("repeat==0 and limit==0 and adjustment=='technical'")
    check(len(p)==len(jack)==10, "missing ages")
    se = np.sqrt(sum(jack))/10
    info = dict(embryos=NE, nuclei=NN, panel=len(panel), selected_entries=len(triples),
                umi=int(cells["n.umi"].sum()), masks=ledger, primary=float(p.R.mean()),
                conditional_jackknife_se=float(se),
                conditional_interval_95=[float(p.R.mean()+i*1.96*se) for i in [-1,1]],
                omit_block={k:float(p.loc[p.block!=k,"R"].mean()) for k in sorted(set(p.block))},
                python=platform.python_version(), numpy=np.__version__, pandas=pd.__version__,
                scipy=scipy.__version__)
    (out/"measurement.json").write_text(json.dumps(info,indent=2)+"\n")
    print(summary.to_string(index=False),flush=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data",type=Path)
    parser.add_argument("out",type=Path)
    parser.add_argument("--scratch",type=Path,default=None)
    parser.add_argument("--manifest",type=Path,default=HERE.parent.parent/"normal-split.csv")
    arg = parser.parse_args()
    arg.out.mkdir(parents=True,exist_ok=False)
    with tempfile.TemporaryDirectory(dir=arg.scratch) as d:
        analyse(arg.data.resolve(), arg.manifest, Path(d).resolve(),arg.out)
