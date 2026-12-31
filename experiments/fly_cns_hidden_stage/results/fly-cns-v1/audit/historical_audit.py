"""Audit of the earlier same-age analysis (30 December 2026). Reads only derived distances and the archived functions.

  python historical_audit.py OUT.json

Part A reruns the archived rule unchanged. Everything else is new and was specified in ANALYSIS_PLAN.md, section 7.
"""
import csv, json, re, sys
from pathlib import Path
import numpy as np
from scipy.stats import rankdata, spearmanr

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "archive"))
import cns_same_age_check as old

SPLIT = HERE.parents[2] / "split.csv"
LINE = .30                                         # the earlier "GO" line, a choice made before the data were seen
REACH = np.sqrt(1 / (1 - LINE) ** 2 - 1)           # hours at the line = REACH * same / speed. 1.0202 for 30%


def load():
    split = {r["id"]: r for r in csv.DictReader(SPLIT.open())}
    rows = list(csv.DictReader((HERE / "pairs.csv").open()))
    ids = sorted({r["id_a"] for r in rows} | {r["id_b"] for r in rows}, key=lambda i: float(split[i]["age_h"]))
    ages = np.array([float(split[i]["age_h"]) for i in ids])
    total, n = np.zeros((len(ids),) * 2), np.zeros((len(ids),) * 2)
    for r in rows:
        a, b = ids.index(r["id_a"]), ids.index(r["id_b"])
        for i, j in ((a, b), (b, a)):
            total[i, j] += float(r["distance_um"])
            n[i, j] += 1
    with np.errstate(invalid="ignore"):
        d = total / n
    mid = np.array([np.mean([float(v) for v in re.fullmatch(r"E([\d.]+)-([\d.]+)h_\w", i).groups()]) for i in ids])
    return ids, ages, mid, d, [split[i]["role"] for i in ids]


def edges(ages, d, keep):
    i, j = np.triu_indices(len(keep), 1)
    i, j = np.asarray(keep)[i], np.asarray(keep)[j]
    return i, j, np.abs(ages[i] - ages[j]), d[i, j]


def permutation(ages, d, keep, repeats=10000, seed=5):
    """Whole-embryo label permutation, two-sided, rank correlation of distance and age gap."""
    i, j, g, y = edges(ages, d, keep)
    z = lambda v: (lambda r: (r - r.mean()) / np.linalg.norm(r - r.mean()))(rankdata(v))
    u, obs = z(y), None
    obs = float(u @ z(g))
    rng, hit = np.random.default_rng(seed), 0
    for _ in range(repeats):
        a = ages.copy()
        a[keep] = ages[rng.permutation(keep)]
        hit += abs(u @ z(np.abs(a[i] - a[j]))) >= abs(obs) - 1e-12
    return {"rho": obs, "p_two_sided": (hit + 1) / (repeats + 1), "p_if_pairs_were_independent": float(spearmanr(y, g).pvalue),
            "pairs": len(y), "embryos": len(keep), "max_gap_h": float(g.max())}


def crossing(ages, d, keep, repeats=5000, seed=17):
    """Where the archived curve reaches the 30% line, with whole-embryo resampling (no self-pairs)."""
    i, j, g, y = edges(ages, d, keep)
    same, speed = old.fit_speed(y, g)
    at = lambda s, v: REACH * s / v if v > 1e-9 else np.inf
    rng, draws = np.random.default_rng(seed), []
    keep = np.asarray(keep)
    for _ in range(repeats):
        m = np.bincount(rng.choice(keep, len(keep)), minlength=len(ages))
        w = (m[i] * m[j]).astype(float)
        k = w > 0
        if len(np.unique(g[k])) < 3:
            continue
        s, v = old.fit_speed(y[k], g[k], w[k])
        draws.append((at(s, v), g[k].max()))
    h, reach = np.array(draws).T
    q = np.quantile(h, [.025, .5, .975])
    loo = {}
    for e in keep:
        k = (i != e) & (j != e)
        loo[int(e)] = float(at(*old.fit_speed(y[k], g[k])))
    return {"same_um": float(same), "speed_um_per_h": float(speed), "hours_at_30pct": float(at(same, speed)),
            "resamples": len(h), "bootstrap_2.5_50_97.5_h": [float(v) if np.isfinite(v) else None for v in q],
            "share_of_resamples_that_never_cross": float(np.mean(~np.isfinite(h))),
            "share_crossing_only_beyond_their_longest_observed_gap": float(np.mean(h > reach)),
            "max_observed_gap_h": float(g.max()), "leave_one_out_h": loo}


def by_gap(ages, d, keep, bins, repeats=5000, seed=23):
    """No curve. Medians per gap bin and the reduction from each bin to the closest-age bin."""
    i, j, g, y = edges(ages, d, keep)
    rng, keep = np.random.default_rng(seed), np.asarray(keep)
    masks = [(g >= lo) & (g < hi) for lo, hi in bins]
    med = [float(np.median(y[m])) if m.any() else None for m in masks]
    count = [np.bincount(rng.choice(keep, len(keep)), minlength=len(ages)) for _ in range(repeats)]

    def boot(m):
        out = np.full(repeats, np.nan)
        for k, c in enumerate(count):
            v = np.repeat(y[m], (c[i] * c[j])[m])
            if len(v):
                out[k] = np.median(v)
        return out
    b = [boot(m) for m in masks]
    rows = []
    for k, (lo, hi) in enumerate(bins):
        r = 1 - b[0] / b[k]
        ok = np.isfinite(r)
        rows.append({"gap_h": [lo, hi], "pairs": int(masks[k].sum()), "embryos": int(len(np.unique(np.r_[i[masks[k]], j[masks[k]]]))),
                     "median_um": med[k], "reduction_to_closest_bin": 1 - med[0] / med[k] if med[k] else None,
                     "bootstrap95": np.quantile(r[ok], [.025, .975]).tolist() if ok.sum() > 100 else None,
                     "share_of_resamples_at_or_above_30pct": float(np.mean(r[ok] >= LINE)) if ok.any() else None, "valid_resamples": int(ok.sum())})
    return rows


def main():
    ids, ages, mid, d, role = load()
    late = [k for k, r in enumerate(role) if r != "early"]
    old_win = np.array([old.window_of(a) for a in ages])
    assert [k for k in range(len(ids)) if old_win[k] == 1] == late
    out = {"embryos": ids}
    # A. Reported numbers
    r2 = old.judge2(ages, d, np.random.default_rng(5), n_perm=10000, n_boot=2000)
    r1 = old.judge(ages, d, np.random.default_rng(5))
    out["A_reproduced"] = {"rule_1": r1, "rule_2": r2, "hours_at_30pct": float(REACH * r2["same"] / r2["speed"]),
                           "range_h": [float(REACH * r2["hours_lo"]), float(REACH * r2["hours_hi"])],
                           "pairs_behind_the_reported_p": int(sum((old_win[i] == old_win[j]) and old_win[i] >= 0
                                                                  for i in range(len(ids)) for j in range(i)))}
    # B. Association of distance with age gap, embryo-level
    stage17 = late[3:]
    sets = {"all_16": late, "without_two_oldest": late[:-2], "stage17_only": stage17, "stage17_without_two_oldest": stage17[:-2]}
    out["B_association"] = {k: permutation(ages, d, v) for k, v in sets.items()}
    out["B_association"]["all_16_collection_window_clock"] = permutation(mid, d, late)
    # C. Crossing
    out["C_crossing"] = {k: crossing(ages, d, v) for k, v in sets.items()}
    out["C_crossing"]["all_16_collection_window_clock"] = crossing(mid, d, late)
    for k in out["C_crossing"].values():
        k["leave_one_out_h"] = {ids[int(e)]: (v if np.isfinite(v) else None) for e, v in k["leave_one_out_h"].items()}
        k["hours_at_30pct"] = k["hours_at_30pct"] if np.isfinite(k["hours_at_30pct"]) else None
    s, v = r2["same"], r2["speed"]
    out["C_other_lines_h"] = {f"{int(100*q)}%": float(np.sqrt(1 / (1 - q) ** 2 - 1) * s / v) for q in (.1, .2, .3, .4)}
    i, j, g, y = edges(ages, d, late)
    b = np.polyfit(g, y, 1)
    out["C_straight_line_instead_of_curve"] = {"same_um": float(b[1]), "um_per_h": float(b[0]), "hours_at_30pct": float(b[1] * (1 / (1 - LINE) - 1) / b[0])}
    out["C_by_gap"] = by_gap(ages, d, late, [(0, .301), (.301, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7.7)])
    out["C_by_gap_reported_bins"] = by_gap(ages, d, late, [(0, .301), (.301, 1), (1, 2), (2, 4), (4, 8)])
    a, t = [k for k in late if role[k] == "anchor"], [k for k in late if role[k] == "target"]
    gaps = np.array([[ages[q] - ages[p] for q in t] for p in a])
    out["C_anchor_to_target_gaps"] = {"count": int(gaps.size), "min_h": float(gaps.min()), "max_h": float(gaps.max()),
                                      "at_least_4.469_h": int((gaps >= REACH * s / v).sum()), "at_least_4.5_h": int((gaps >= 4.5).sum()),
                                      "from_the_13.79_h_origin_h": [float(gaps[-1].min()), float(gaps[-1].max())]}
    # D. The 5% ceiling
    h = 1.5
    copy = np.sqrt(s ** 2 + (v * h) ** 2)
    out["D_ceiling"] = {"formula": "1 - same / sqrt(same^2 + (speed*h)^2)", "h": h, "reported": float(1 - s / copy),
                        "hidden_assumption": "the best forecast is as far from an embryo as a second random embryo of the same age",
                        "typical_shape_in_the_ideal_case": float(1 - s / np.sqrt(2) / copy),
                        "same_at_zero_gap": {"reported_formula": 0., "typical_shape_in_the_ideal_case": float(1 - 1 / np.sqrt(2))}}
    # E. The 46%
    rows = list(csv.DictReader((HERE / "hidden-stage-table.csv").open()))
    typ, cop = (np.array([float(r[k]) for r in rows]) for k in ("typical_same_stage", "copy_earlier"))
    ratio = 1 - typ / cop
    out["E_46_percent"] = {"per_embryo_pct": {r["id"]: float(100 * q) for r, q in zip(rows, ratio)}, "typical_um": typ.tolist(), "copied_group_um": cop.tolist(),
                           "median_of_nine_ratios_pct": float(100 * np.median(ratio)), "mean_of_nine_ratios_pct": float(100 * ratio.mean()),
                           "ratio_of_means_pct": float(100 * (1 - typ.mean() / cop.mean())), "means_um": [float(cop.mean()), float(typ.mean())],
                           "ratio_of_medians_pct": float(100 * (1 - np.median(typ) / np.median(cop))), "medians_um": [float(np.median(cop)), float(np.median(typ))],
                           "from_rounded_41_and_24_pct": 100 * (41 - 24) / 41,
                           "note": "Copied group = pooled shape of the three anchors. Typical shape = pooled shape of the other eight hidden embryos, so it uses the outcome."}
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1, default=float) + "\n")
    return out


if __name__ == "__main__":
    main()
