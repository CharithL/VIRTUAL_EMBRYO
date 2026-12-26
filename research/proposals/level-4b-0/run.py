"""Level 4B-0: baselines, candidate, scoring.

Reads only the .npz written by prepare.py (ZSCAPE reference, 392 development embryos).
No perturbation data. See README.md for the design and the pass rule.

    python run.py --npz level4b0_halves.npz --out results.json
"""
import argparse, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

from splits import gene_split, embryo_split

SEED = 41036                      # the seed fixed in ../level-4/PROTOCOL.md
MIN_COUNTS, MIN_EMBRYOS = 10, 196  # the Level 4 panel rule (DATA.md)
N_RFF = 1500
ALPHAS = (1e1, 1e2, 1e3, 1e4)
SIGMA_SCALES = (0.5, 1.0, 2.0)
N_BOOT = 2000


# ---------------------------------------------------------------- utilities
def log_cpm(counts, panel):
    """counts: (n_emb, 2, n_genes) -> (n_emb, 2, |panel|) as log2(1 + CPM)."""
    sub = counts[:, :, panel].astype(np.float64)
    tot = sub.sum(axis=2, keepdims=True)
    tot[tot == 0] = 1.0
    return np.log2(1.0 + sub / tot * 1e6)


def age_centre(mat, ages, train_mask):
    """Subtract each age's mean, computed on training embryos only."""
    out = mat.copy()
    for a in np.unique(ages):
        rows = ages == a
        ref = rows & train_mask
        if ref.sum() == 0:
            continue
        out[rows] -= mat[ref].mean(axis=0, keepdims=True)
    return out


def pairs_within_age(idx, ages):
    """All unordered pairs of embryos sharing an age."""
    out = []
    for a in np.unique(ages[idx]):
        g = idx[ages[idx] == a]
        for p in range(len(g)):
            for q in range(p + 1, len(g)):
                out.append((g[p], g[q]))
    return np.array(out, dtype=np.int64).reshape(-1, 2)


def row_corr(P, O):
    """Pearson correlation per row, between prediction P and observation O."""
    P = P - P.mean(axis=1, keepdims=True)
    O = O - O.mean(axis=1, keepdims=True)
    num = (P * O).sum(axis=1)
    den = np.sqrt((P * P).sum(axis=1) * (O * O).sum(axis=1))
    r = np.zeros_like(num)
    ok = den > 0
    r[ok] = num[ok] / den[ok]
    return r                      # a constant forecast scores 0, as PROTOCOL.md says


def ridge_fit(DX, DY, alphas):
    """Return {alpha: W} for the differenced design, Gram computed once."""
    G = DX.T @ DX
    B = DX.T @ DY
    eye = np.eye(G.shape[0])
    return {a: np.linalg.solve(G + a * eye, B) for a in alphas}


def rff(X, Omega, b):
    return np.sqrt(2.0 / Omega.shape[1]) * np.cos(X @ Omega + b)


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--npz", required=True)
    ap.add_argument("--out", default="results.json")
    a = ap.parse_args()
    rng = np.random.default_rng(SEED)
    t0 = time.time()

    z = np.load(a.npz, allow_pickle=False)
    counts, embryos, ages, gene_ids = z["counts"], z["embryos"], z["ages"], z["gene_ids"]
    ages = np.array([float(x) for x in ages])
    print(f"loaded {counts.shape[0]} embryos, {counts.shape[2]} genes")

    # ---- panel: Level 4's rule, applied to both halves summed -------------
    tot = counts.sum(axis=1)
    panel = np.where((tot >= MIN_COUNTS).sum(axis=0) >= MIN_EMBRYOS)[0]
    print(f"panel genes: {len(panel)}  (DATA.md reports 8,153)")

    pgenes = [str(gene_ids[i]) for i in panel]
    V, H = gene_split(pgenes)
    pos = {g: k for k, g in enumerate(pgenes)}
    vi = np.array([pos[g] for g in V]); hi = np.array([pos[g] for g in H])
    print(f"visible {len(vi)}, hidden {len(hi)}, targets dropped "
          f"{len(pgenes) - len(vi) - len(hi)}")

    tr_ids, te_ids = embryo_split([str(e) for e in embryos])
    tr_set = set(tr_ids)
    train_mask = np.array([str(e) in tr_set for e in embryos])
    print(f"train embryos {train_mask.sum()}, test {(~train_mask).sum()}")

    # ---- normalise, then age-centre on training embryos only --------------
    L = log_cpm(counts, panel)
    XA = age_centre(L[:, 0, :][:, vi], ages, train_mask)
    YA = age_centre(L[:, 0, :][:, hi], ages, train_mask)
    YB = age_centre(L[:, 1, :][:, hi], ages, train_mask)

    mu, sd = XA[train_mask].mean(0), XA[train_mask].std(0)
    sd[sd < 1e-8] = 1.0
    XAs = (XA - mu) / sd

    tr = np.where(train_mask)[0]; te = np.where(~train_mask)[0]
    Ptr, Pte = pairs_within_age(tr, ages), pairs_within_age(te, ages)
    print(f"train pairs {len(Ptr)}, test pairs {len(Pte)}")

    def d(M, P):
        return M[P[:, 0]] - M[P[:, 1]]

    DYtr, DYte = d(YB, Ptr), d(YB, Pte)

    # ---- B3 ridge, alpha chosen on held-out TRAIN embryos -----------------
    inner = rng.permutation(tr)
    cut = int(0.75 * len(inner))
    fit_i, val_i = inner[:cut], inner[cut:]
    Pf, Pv = pairs_within_age(fit_i, ages), pairs_within_age(val_i, ages)
    Wc = ridge_fit(d(XAs, Pf), d(YB, Pf), ALPHAS)
    best_a = max(ALPHAS, key=lambda al: row_corr(d(XAs, Pv) @ Wc[al], d(YB, Pv)).mean())
    W3 = ridge_fit(d(XAs, Ptr), DYtr, (best_a,))[best_a]
    print(f"ridge alpha {best_a}  ({time.time()-t0:.0f}s)")

    # ---- candidate: random Fourier features, nested with the ridge --------
    med = np.median(np.linalg.norm(d(XAs, Pf)[rng.choice(len(Pf), min(400, len(Pf)),
                                                         replace=False)], axis=1))
    best = (-np.inf, None)
    for s in SIGMA_SCALES:
        sig = max(med * s, 1e-6)
        Om = rng.normal(0, 1.0 / sig, size=(XAs.shape[1], N_RFF))
        bb = rng.uniform(0, 2 * np.pi, size=N_RFF)
        Ff, Fv = rff(XAs[fit_i], Om, bb), rff(XAs[val_i], Om, bb)
        mf = {e: k for k, e in enumerate(fit_i)}; mv = {e: k for k, e in enumerate(val_i)}
        DFf = Ff[[mf[i] for i in Pf[:, 0]]] - Ff[[mf[i] for i in Pf[:, 1]]]
        DFv = Fv[[mv[i] for i in Pv[:, 0]]] - Fv[[mv[i] for i in Pv[:, 1]]]
        for al, W in ridge_fit(DFf, d(YB, Pf), ALPHAS).items():
            sc = row_corr(DFv @ W, d(YB, Pv)).mean()
            if sc > best[0]:
                best = (sc, (s, al))
    s_best, a_best = best[1]
    print(f"rff sigma scale {s_best}, alpha {a_best}, val {best[0]:.4f}")
    sig = max(med * s_best, 1e-6)
    Om = rng.normal(0, 1.0 / sig, size=(XAs.shape[1], N_RFF))
    bb = rng.uniform(0, 2 * np.pi, size=N_RFF)
    F = rff(XAs, Om, bb)
    Wr = ridge_fit(d(F, Ptr), DYtr, (a_best,))[a_best]

    # ---- predictions on the held-out embryos ------------------------------
    shuf = Pte.copy()                       # B4: swap the INPUT embryos only
    for age in np.unique(ages[te]):
        rows = np.where(ages[Pte[:, 0]] == age)[0]
        if len(rows) > 1:
            shuf[rows] = Pte[rng.permutation(rows)]

    # B2: each hidden gene copies its most-correlated visible gene
    Xt, Yt = XAs[tr], YA[tr]
    Xc = Xt - Xt.mean(0); Yc = Yt - Yt.mean(0)
    xs = np.sqrt((Xc ** 2).sum(0)); ys = np.sqrt((Yc ** 2).sum(0))
    xs[xs < 1e-12] = 1.0; ys[ys < 1e-12] = 1.0
    Cm = (Xc.T @ Yc) / np.outer(xs, ys)
    pick = np.abs(Cm).argmax(axis=0)
    beta = (Xc[:, pick] * Yc).sum(0) / np.maximum((Xc[:, pick] ** 2).sum(0), 1e-12)

    preds = {
        "B0_zero":        np.zeros_like(DYte),
        "B1_reliability": d(YA, Pte),
        "B2_nearest":     d(XAs, Pte)[:, pick] * beta,
        "B3_ridge":       d(XAs, Pte) @ W3,
        "B4_shuffled":    d(F, shuf) @ Wr,
        "candidate_rff":  d(F, Pte) @ Wr,
    }
    per_pair = {k: row_corr(v, DYte) for k, v in preds.items()}
    res = {k: float(v.mean()) for k, v in per_pair.items()}
    print(json.dumps(res, indent=2))

    # ---- bootstrap over EMBRYOS, never over pairs -------------------------
    names = list(preds)
    boot = {k: [] for k in names}
    diffs = {k: [] for k in ("vs_B2", "vs_B3", "vs_B4")}
    key = {(i, j): k for k, (i, j) in enumerate(map(tuple, Pte))}
    for _ in range(N_BOOT):
        rows = []
        for age in np.unique(ages[te]):
            g = te[ages[te] == age]
            s = rng.choice(g, len(g), replace=True)
            for p in range(len(s)):
                for q in range(p + 1, len(s)):
                    k = key.get((s[p], s[q])) or key.get((s[q], s[p]))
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
        diffs["vs_B4"].append(m["candidate_rff"] - m["B4_shuffled"])
    ci = {k: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
          for k, v in {**boot, **diffs}.items() if v}

    # ---- per-age margin over the ridge ------------------------------------
    per_age = {}
    for age in np.unique(ages[te]):
        rows = ages[Pte[:, 0]] == age
        if rows.sum():
            per_age[str(age)] = float(per_pair["candidate_rff"][rows].mean()
                                      - per_pair["B3_ridge"][rows].mean())

    out = {
        "n_embryos_train": int(train_mask.sum()),
        "n_embryos_test": int((~train_mask).sum()),
        "n_pairs_train": int(len(Ptr)), "n_pairs_test": int(len(Pte)),
        "n_panel": int(len(panel)), "n_visible": int(len(vi)), "n_hidden": int(len(hi)),
        "ridge_alpha": float(best_a), "rff_sigma_scale": float(s_best),
        "rff_alpha": float(a_best),
        "mean_pair_correlation": res, "ci95": ci, "per_age_margin_over_ridge": per_age,
        "pass_rule": {
            "1_beats_B2_and_B3": bool(ci["vs_B2"][0] > 0 and ci["vs_B3"][0] > 0),
            "2_beats_B4": bool(ci["vs_B4"][0] > 0),
            "3_below_reliability_ceiling":
                bool(res["candidate_rff"] <= res["B1_reliability"]),
            "4_margin_holds_in_7_of_10_ages":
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
