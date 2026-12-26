"""Level 4B-1: baselines, candidate, scoring. Corrected after GPT's audit of 4B-0.

Reads only the .npz from prepare.py (ZSCAPE reference, 392 development embryos).
No perturbation data. See README.md for the design and the pass rule.

    python run.py --npz level4b1_halves.npz --out results.json
"""
import argparse, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

from splits import gene_split, embryo_split

SEED = 41036
MIN_COUNTS = 10
N_RFF_GRID = (300, 1500)
ALPHAS = (1e1, 1e2, 1e3, 1e4)
SIGMA_SCALES = (0.5, 1.0, 2.0)
N_BOOT = 2000
N_SHUFFLES = 20


def log_cpm(counts, half, cols):
    """CPM within THIS gene set only, so no denominator is shared across V and H."""
    sub = counts[:, half, :][:, cols].astype(np.float64)
    tot = sub.sum(axis=1, keepdims=True)
    tot[tot == 0] = 1.0
    return np.log2(1.0 + sub / tot * 1e6)


def age_centre(mat, ages, ref_mask):
    out = mat.copy()
    for a in np.unique(ages):
        rows = ages == a
        ref = rows & ref_mask
        if ref.sum():
            out[rows] -= mat[ref].mean(axis=0, keepdims=True)
    return out


def pairs_within_age(idx, ages):
    out = []
    for a in np.unique(ages[idx]):
        g = idx[ages[idx] == a]
        for p in range(len(g)):
            for q in range(p + 1, len(g)):
                out.append((g[p], g[q]))
    return np.array(out, dtype=np.int64).reshape(-1, 2)


def row_corr(P, O):
    P = P - P.mean(axis=1, keepdims=True)
    O = O - O.mean(axis=1, keepdims=True)
    num = (P * O).sum(axis=1)
    den = np.sqrt((P * P).sum(axis=1) * (O * O).sum(axis=1))
    r = np.zeros_like(num)
    ok = den > 0
    r[ok] = num[ok] / den[ok]
    return r


def ridge_fit(DX, DY, alphas):
    G = DX.T @ DX
    B = DX.T @ DY
    eye = np.eye(G.shape[0])
    return {a: np.linalg.solve(G + a * eye, B) for a in alphas}


def rff(X, Om, b):
    return np.sqrt(2.0 / Om.shape[1]) * np.cos(X @ Om + b)


def standardise(fit_rows, X):
    """Fit mean and scale on `fit_rows` only, apply to all rows."""
    mu, sd = X[fit_rows].mean(0), X[fit_rows].std(0)
    sd[sd < 1e-8] = 1.0
    return (X - mu) / sd


def derange(g, rng):
    """A permutation of g with no fixed point."""
    if len(g) < 2:
        return g.copy()
    for _ in range(200):
        p = rng.permutation(g)
        if not np.any(p == g):
            return p
    p = np.roll(g, 1)
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--npz", required=True)
    ap.add_argument("--out", default="results.json")
    a = ap.parse_args()
    rng = np.random.default_rng(SEED)
    t0 = time.time()

    z = np.load(a.npz, allow_pickle=False)
    counts, embryos, gene_ids = z["counts"], z["embryos"], z["gene_ids"]
    ages = np.array([float(x) for x in z["ages"]])
    emb = [str(e) for e in embryos]
    print(f"loaded {counts.shape[0]} embryos, {counts.shape[2]} genes")

    # ---- FIX 1: train/test split BEFORE anything is selected from the data
    tr_ids, _ = embryo_split(emb)
    tr_set = set(tr_ids)
    train_mask = np.array([e in tr_set for e in emb])
    tr, te = np.where(train_mask)[0], np.where(~train_mask)[0]
    print(f"train embryos {len(tr)}, test {len(te)}")

    # ---- FIX 2: panel from TRAINING embryos only
    tot = counts.sum(axis=1)
    thr = int(np.ceil(train_mask.sum() / 2))
    panel = np.where((tot[train_mask] >= MIN_COUNTS).sum(axis=0) >= thr)[0]
    pgenes = [str(gene_ids[i]) for i in panel]
    print(f"panel genes {len(panel)} (train-only rule, >= {MIN_COUNTS} in >= {thr})")

    V, H = gene_split(pgenes)
    pos = {g: k for k, g in enumerate(pgenes)}
    vcols = panel[[pos[g] for g in V]]
    hcols = panel[[pos[g] for g in H]]
    print(f"visible {len(vcols)}, hidden {len(hcols)}")

    # ---- FIX 3: normalise inside each gene set, so V and H share no denominator
    XA = age_centre(log_cpm(counts, 0, vcols), ages, train_mask)
    YA = age_centre(log_cpm(counts, 0, hcols), ages, train_mask)
    YB = age_centre(log_cpm(counts, 1, hcols), ages, train_mask)

    Ptr, Pte = pairs_within_age(tr, ages), pairs_within_age(te, ages)
    rank_tr = int(sum((ages[tr] == x).sum() - 1 for x in np.unique(ages[tr])))
    print(f"train pairs {len(Ptr)}, test pairs {len(Pte)}; "
          f"within-age difference rank <= {rank_tr}")

    def d(M, P):
        return M[P[:, 0]] - M[P[:, 1]]

    DYtr, DYte = d(YB, Ptr), d(YB, Pte)

    # ---- inner split for model selection, train embryos only
    inner = rng.permutation(tr)
    fit_i, val_i = inner[:int(0.75 * len(inner))], inner[int(0.75 * len(inner)):]
    Pf, Pv = pairs_within_age(fit_i, ages), pairs_within_age(val_i, ages)

    # ---- FIX 4: standardisation refit inside the fold
    Xf = standardise(fit_i, XA)
    best_al = max(ALPHAS, key=lambda al: row_corr(
        d(Xf, Pv) @ ridge_fit(d(Xf, Pf), d(YB, Pf), (al,))[al], d(YB, Pv)).mean())
    Xs = standardise(tr, XA)
    W3 = ridge_fit(d(Xs, Ptr), DYtr, (best_al,))[best_al]
    print(f"ridge alpha {best_al}  ({time.time()-t0:.0f}s)")

    # ---- candidate: RFF ridge. FIX 5: keep the draw that selection chose.
    base = rng.integers(1 << 30)
    best = (-np.inf, None)
    sample = d(Xf, Pf)[rng.choice(len(Pf), min(400, len(Pf)), replace=False)]
    med = float(np.median(np.linalg.norm(sample, axis=1)))
    for nf in N_RFF_GRID:
        for s in SIGMA_SCALES:
            g = np.random.default_rng(base + nf * 17 + int(s * 1000))
            Om = g.normal(0, 1.0 / max(med * s, 1e-6), size=(Xf.shape[1], nf))
            bb = g.uniform(0, 2 * np.pi, size=nf)
            F = rff(Xf, Om, bb)
            for al, W in ridge_fit(d(F, Pf), d(YB, Pf), ALPHAS).items():
                sc = row_corr(d(F, Pv) @ W, d(YB, Pv)).mean()
                if sc > best[0]:
                    best = (sc, (nf, s, al))
    nf, s_b, a_b = best[1]
    print(f"rff features {nf}, sigma scale {s_b}, alpha {a_b}, val {best[0]:.4f}")
    g = np.random.default_rng(base + nf * 17 + int(s_b * 1000))   # same draw
    Om = g.normal(0, 1.0 / max(med * s_b, 1e-6), size=(Xs.shape[1], nf))
    bb = g.uniform(0, 2 * np.pi, size=nf)
    F = rff(Xs, Om, bb)
    Wr = ridge_fit(d(F, Ptr), DYtr, (a_b,))[a_b]

    # ---- B2 nearest visible gene, fit on train
    Xc = Xs[tr] - Xs[tr].mean(0); Yc = YA[tr] - YA[tr].mean(0)
    xs = np.sqrt((Xc ** 2).sum(0)); ys = np.sqrt((Yc ** 2).sum(0))
    xs[xs < 1e-12] = 1.0; ys[ys < 1e-12] = 1.0
    pick = np.abs((Xc.T @ Yc) / np.outer(xs, ys)).argmax(axis=0)
    beta = (Xc[:, pick] * Yc).sum(0) / np.maximum((Xc[:, pick] ** 2).sum(0), 1e-12)

    # ---- FIX 6: B4 permutes embryo IDENTITIES within age, averaged over draws
    shuf_scores, overlaps = [], []
    for _ in range(N_SHUFFLES):
        m = {}
        for age in np.unique(ages[te]):
            gidx = te[ages[te] == age]
            for src, dst in zip(gidx, derange(gidx, rng)):
                m[src] = dst
        Ps = np.array([[m[i], m[j]] for i, j in Pte], dtype=np.int64)
        overlaps.append(float(np.mean([len({i, j} & {x, y}) > 0
                                       for (i, j), (x, y) in zip(Pte, Ps)])))
        shuf_scores.append(row_corr(d(F, Ps) @ Wr, DYte))
    B4 = np.mean(shuf_scores, axis=0)

    preds = {
        "B0_zero":        np.zeros_like(DYte),
        "B1_other_half":  d(YA, Pte),
        "B2_nearest":     d(Xs, Pte)[:, pick] * beta,
        "B3_ridge":       d(Xs, Pte) @ W3,
        "candidate_rff":  d(F, Pte) @ Wr,
    }
    per_pair = {k: row_corr(v, DYte) for k, v in preds.items()}
    per_pair["B4_shuffled_identity"] = B4
    names = list(per_pair)
    res = {k: float(v.mean()) for k, v in per_pair.items()}
    print(json.dumps(res, indent=2))

    # ---- FIX 7: bootstrap over embryos, explicit None check, duplicates handled
    key = {}
    for k, (i, j) in enumerate(map(tuple, Pte)):
        key[(i, j)] = k
        key[(j, i)] = k
    boot = {k: [] for k in names}
    diffs = {k: [] for k in ("vs_B2", "vs_B3", "vs_B4")}
    for _ in range(N_BOOT):
        rows = []
        for age in np.unique(ages[te]):
            gidx = te[ages[te] == age]
            s = rng.choice(gidx, len(gidx), replace=True)
            for p in range(len(s)):
                for q in range(p + 1, len(s)):
                    if s[p] == s[q]:
                        continue
                    k = key.get((int(s[p]), int(s[q])))
                    if k is not None:
                        rows.append(k)
        if not rows:
            continue
        rows = np.array(rows)
        m = {k: per_pair[k][rows].mean() for k in names}
        for k in names:
            boot[k].append(m[k])
        diffs["vs_B2"].append(m["candidate_rff"] - m["B2_nearest"])
        diffs["vs_B3"].append(m["candidate_rff"] - m["B3_ridge"])
        diffs["vs_B4"].append(m["candidate_rff"] - m["B4_shuffled_identity"])
    ci = {k: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
          for k, v in {**boot, **diffs}.items() if v}

    # ---- per age and per plate
    plate = np.array([e.split("-")[1].split("_")[0] for e in emb])
    per_age, per_plate = {}, {}
    for age in np.unique(ages[te]):
        r = ages[Pte[:, 0]] == age
        if r.sum():
            per_age[str(age)] = float(per_pair["candidate_rff"][r].mean()
                                      - per_pair["B3_ridge"][r].mean())
    for pl in np.unique(plate[te]):
        r = plate[Pte[:, 0]] != pl
        if r.sum():
            per_plate["drop_" + pl] = float(per_pair["candidate_rff"][r].mean()
                                            - per_pair["B3_ridge"][r].mean())

    out = {
        "n_embryos_train": int(len(tr)), "n_embryos_test": int(len(te)),
        "n_pairs_train": int(len(Ptr)), "n_pairs_test": int(len(Pte)),
        "within_age_difference_rank_max": rank_tr,
        "n_panel": int(len(panel)), "n_visible": int(len(vcols)),
        "n_hidden": int(len(hcols)),
        "ridge_alpha": float(best_al), "rff_features": int(nf),
        "rff_sigma_scale": float(s_b), "rff_alpha": float(a_b),
        "shuffle_mean_overlap_fraction": float(np.mean(overlaps)),
        "mean_pair_correlation": res, "ci95": ci,
        "reference_only_not_a_gate": {
            "B1_other_half": res["B1_other_half"],
            "sqrt_B1_optimistic_upper_bound": float(np.sqrt(max(res["B1_other_half"], 0))),
            "note": "sqrt(mean r) >= mean sqrt(r) by Jensen, so this bounds the mean "
                    "achievable score from above and is not an attainable ceiling.",
        },
        "per_age_margin_over_ridge": per_age,
        "leave_one_plate_out_margin_over_ridge": per_plate,
        "pass_rule": {
            "1_beats_B2_and_B3": bool(ci["vs_B2"][0] > 0 and ci["vs_B3"][0] > 0),
            "2_beats_B4": bool(ci["vs_B4"][0] > 0),
            "3_margin_positive_in_7_of_10_ages":
                bool(sum(v > 0 for v in per_age.values()) >= 7),
        },
        "seconds": round(time.time() - t0, 1),
    }
    out["PASS"] = bool(all(out["pass_rule"].values()))
    with open(a.out, "w") as f:
        json.dump(out, f, indent=2)
    print(json.dumps({"pass_rule": out["pass_rule"], "PASS": out["PASS"]}, indent=2))
    print(f"wrote {a.out} in {out['seconds']}s")


if __name__ == "__main__":
    main()
