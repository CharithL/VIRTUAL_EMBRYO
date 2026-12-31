"""How often would the registered rules fire when the extra information truly adds nothing?

  python null_calibration.py OUT.json [REPLICATES] [WORKERS]

Invented embryos only. Ages, number of bins, models, scorer and decision rule are those of the real run.
still      No change with age. Any gain of a fitted model over a copied embryo is smoothing of sampling noise.
template   Every template position moves in a straight line with age. An age-only forecast has the right form here,
           so a gain of M2 over M1 shows pooling of noisy points, not information held in local geometry.
rna_proxy  The same motion. Genes depend on position alone, so M3 and M4 have nothing true to add.
"""
import json
import multiprocessing as mp
import sys
from pathlib import Path

import numpy as np

import decide
import extra_controls
import metrics
import models
import run

EARLY = [t for _, t in run.panel("early", "anchor")]
LATE = run.panel("target")
SCENARIOS = {"still": (0., 1), "template": (.045, 1), "rna_proxy": (.045, 3)}     # shortening per hour, seeds


def embryo(rng, t, rate, n):
    """A cord and two brain lobes in micrometres. Every embryo has its own size, bend, tilt and offset."""
    u, cord = rng.random(n), rng.random(n) < .7
    side = rng.choice([-1., 1.], n)
    noise = rng.normal(size=(n, 3))
    x = np.where(cord[:, None],
                 np.column_stack((-150 + 360 * u, -60 + 25 * (2 * u - 1) ** 2, 12 * side)) + noise * [0, 7, 8],
                 np.column_stack((np.full(n, -165.), np.full(n, -5.), 30 * side)) + noise * [18, 20, 14])
    place = x.copy()                                             # template address, used only to draw genes
    x[:, 0] = -150 + (x[:, 0] + 150) * (1 - rate * (t - 7.33))
    x *= np.exp(rng.normal(0, .05, 3))
    x[:, 1] += rng.normal(0, 8) * (x[:, 0] / 200) ** 2
    a = np.deg2rad(rng.normal(0, 3))
    turn = np.array([[np.cos(a), np.sin(a), 0], [-np.sin(a), np.cos(a), 0], [0, 0, 1.]])
    return x @ turn + rng.normal(0, 8, 3), place


def genes(rng, place, centre, width):
    """Half the genes are smooth domains along the body, half are flat. Capture depth varies between bins."""
    hill = np.exp(-.5 * ((place[:, None, :2] - centre) / width) ** 2).prod(2)
    rate = np.column_stack((.2 + 6 * hill, np.full((len(place), len(centre)), 1.)))
    return rng.poisson(rate * np.exp(rng.normal(0, .4, (len(place), 1))))


def replicate(job):
    name, number = job
    rate, n_seeds = SCENARIOS[name]
    rng = np.random.default_rng([11, list(SCENARIOS).index(name), number])
    centre = np.column_stack((rng.uniform(-180, 210, 30), rng.uniform(-70, 10, 30)))
    width = np.column_stack((rng.uniform(30, 90, 30), rng.uniform(15, 40, 30)))
    pool = 4 * models.N

    def draw(t, molecular):
        x, place = embryo(rng, t, rate, pool)
        return x, genes(rng, place, centre, width) if molecular else None
    early = [draw(t, name == "rna_proxy") for t in EARLY]
    late = [draw(t, False)[0] for _, t in LATE]
    rows = []
    for seed in models.SEEDS[:n_seeds]:
        pick = lambda: rng.choice(pool, models.N, replace=False)
        train = []
        for t, (x, c) in zip(EARLY, early):
            i = pick()
            train.append(models.Sample(t, x[i], None if c is None else c[i]))
        pred = models.forecasts(train, seed)
        if name != "rna_proxy":
            twins = [x[rng.choice(pool, models.N, replace=False)] for x, _ in early]
            pred.update(extra_controls.fit(train, twins))
        for (target, _), x in zip(LATE, late):
            truth = x[pick()]
            rows += [{"id": target, "method": m, "seed": seed, "rigid_um": metrics.rigid_cost(p, truth)}
                     for m, p in pred.items()]
    s = metrics.summary(rows)
    d = decide.decide(s)
    mean = {m: v["mean_um"] for m, v in s["scores"].items()}
    extra = {f"{a} vs {b}": 100 * (1 - mean[a] / mean[b]) for a, b in extra_controls.CONTRASTS if a in mean and b in mean}
    return name, {"mean_um": mean,
                  "reduction_pct": {**{k: v["reduction_pct"] for k, v in s["contrasts"].items()}, **extra},
                  "wins": {k: v["wins"] for k, v in s["contrasts"].items()},
                  "primary": d["primary"]["prioritize_replication"], "fragile": d["primary"]["fragile"],
                  "beats_by_10_pct_and_6_wins": {k: v["meets_10_pct"] and v["meets_6_wins"]
                                                 for k, v in d["primary"]["against"].items()},
                  "interesting": {m: v.get("interesting") for m, v in d["secondary"].items()}}


def digest(rows):
    share = lambda v: float(np.mean(v))
    out = {"replicates": len(rows), "primary_rule_fires": share([r["primary"] for r in rows]),
           "primary_rule_fires_and_not_fragile": share([r["primary"] and not r["fragile"] for r in rows]),
           "m2_beats_by_10_pct_and_6_wins": {k: share([r["beats_by_10_pct_and_6_wins"][k] for r in rows])
                                             for k in rows[0]["beats_by_10_pct_and_6_wins"]},
           "secondary_called_interesting": {m: share([r["interesting"][m] for r in rows])
                                            for m, v in rows[0]["interesting"].items() if v is not None},
           "mean_um": {m: share([r["mean_um"][m] for r in rows]) for m in rows[0]["mean_um"]}, "reduction_pct": {}}
    for k in rows[0]["reduction_pct"]:
        v = np.array([r["reduction_pct"][k] for r in rows])
        out["reduction_pct"][k] = dict(mean=float(v.mean()), p5=float(np.quantile(v, .05)), p95=float(np.quantile(v, .95)))
    return out


def main():
    out, reps = Path(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 40
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    jobs = [(name, i) for name in SCENARIOS for i in range(reps if name != "rna_proxy" else max(2, reps // 2))]
    rows = {name: [] for name in SCENARIOS}
    with mp.Pool(workers) as p:
        for name, r in p.imap(replicate, jobs):
            rows[name].append(r)
    result = {"note": "Invented embryos. These rates describe the rules, not any fly.",
              "scenarios": {k: digest(v) for k, v in rows.items()}, "replicates": rows}
    with out.open("x", encoding="utf-8") as f:
        json.dump(result, f, indent=1, sort_keys=True)
        f.write("\n")
    for k, v in result["scenarios"].items():
        print(k, json.dumps({a: b for a, b in v.items() if a != "reduction_pct"}))
        print("   reduction %", {a: round(b["mean"], 1) for a, b in v["reduction_pct"].items()})


if __name__ == "__main__":
    main()
