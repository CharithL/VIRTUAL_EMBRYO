"""Figures of the hidden-stage run. Plain matplotlib.

  python make_figures.py PRIVATE_DIR        (needs the private forecasts and hidden embryos for figure 1)
"""
import csv, json, sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.titlesize": 12, "axes.labelsize": 12, "xtick.labelsize": 10,
                     "ytick.labelsize": 10, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .8, "savefig.dpi": 200})
COL = {"M0": "#A3508F", "M1": "#C84E00", "M2": "#0B62A4"}
NAME = {"M0": "M0: copy the\n13.79 h embryo", "M1": "M1: age-only\ntrend", "M2": "M2: spatial\nmodel"}
SEED = 301226


def load(name):
    return json.loads((RUN / name).read_text())


def ages():
    return {r["id"]: float(r["age_h"]) for r in csv.DictReader((RUN.parents[1] / "split.csv").open())}


def figure_1(clouds, err, age, order):
    """clouds[id, model] = (forecast turned as in the score, hidden embryo), both centred, in um."""
    fig, ax = plt.subplots(len(order), 6, figsize=(10.5, 11.2))
    fig.subplots_adjust(left=.075, right=.995, top=.915, bottom=.045, wspace=.03, hspace=.03)
    for r, n in enumerate(order):
        best = min(COL, key=lambda m: err[m][n])
        for c, (view, m) in enumerate([(v, m) for v in (1, 2) for m in COL]):
            a, (k, y) = ax[r, c], clouds[n, m]
            a.scatter(y[:, 0], y[:, view], s=6, c="#B4B4B4", lw=0, rasterized=True)
            a.scatter(k[:, 0], k[:, view], s=1.6, c=COL[m], lw=0, rasterized=True)
            a.set(xlim=(-292, 292), ylim=(-168, 168), aspect="equal", xticks=[], yticks=[])
            for s in a.spines.values():
                s.set(visible=True, color="#DDDDDD", linewidth=.7)
            if view == 1:
                a.text(.98, .04, f"{err[m][n]:.1f}", transform=a.transAxes, ha="right", va="bottom", fontsize=11, fontweight="bold" if m == best else "normal")
            if r == 0:
                a.set_title(NAME[m], fontsize=11, color=COL[m], pad=4)
        ax[r, 0].text(-.05, .5, f"{age[n]:.2f} h", transform=ax[r, 0].transAxes, ha="right", va="center", fontsize=11)
    b = ax[-1, 0]
    b.plot([-262, -162], [-142, -142], c="k", lw=1.6)
    b.text(-262, -132, "100 µm", ha="left", va="bottom", fontsize=10)
    fig.text(.305, .968, "Seen from the side (head left, back up)", ha="center", fontsize=12)
    fig.text(.768, .968, "Seen from the back (head left)", ha="center", fontsize=12)
    fig.text(.075, .016, "Grey: hidden embryo. Colour: locked forecast. Numbers: mean error in µm, lowest of the three in bold.", fontsize=11)
    return fig


def spread(y, gap):
    """Move label heights apart until neighbours are at least gap apart."""
    y = np.array(y, float)
    o = np.argsort(y)
    z = y[o].copy()
    for _ in range(500):
        d = np.diff(z)
        bad = np.where(d < gap - 1e-9)[0]
        if not len(bad):
            break
        for i in bad:
            m = (gap - (z[i + 1] - z[i])) / 2
            if m > 0:
                z[i] -= m
                z[i + 1] += m
    out = np.empty_like(z)
    out[o] = z
    return out


def figure_2(err, contrasts, extra, age, order):
    fig = plt.figure(figsize=(10, 10.6))
    a, b = fig.add_axes([.075, .595, .91, .365]), fig.add_axes([.365, .065, .54, .43])
    cols = [("M0_medoid", "copy middle\nreference\n(M0 medoid)"), ("M0", "copy latest\nembryo\n(M0)"), ("M1", "age-only\ntrend\n(M1)"),
            ("M2", "spatial\nmodel\n(M2)"), ("M3", "M2 +\ngenes\n(M3)"), ("M4", "M3 + neigh-\nbour genes\n(M4)"), ("M5", "M2 +\nsprings\n(M5)")]
    y = np.array([[err[m][n] for m, _ in cols] for n in order])
    x = np.arange(len(cols))
    for row in y:
        a.plot(x, row, "-o", c="#8C8C8C", lw=1, ms=4, mec="white", mew=.5, zorder=2)
    for k, (m, _) in enumerate(cols):
        a.plot([k - .3, k + .3], [y[:, k].mean()] * 2, c=COL.get(m, "black"), lw=4, solid_capstyle="butt", zorder=3)
        a.text(k, 18.9, f"{y[:, k].mean():.1f}", ha="center", va="bottom", fontsize=11, fontweight="bold", color=COL.get(m, "black"))
    for n, v, h in zip(order, y[:, -1], spread(y[:, -1], 1.35)):
        a.annotate(f"{age[n]:.2f} h", (x[-1], v), (x[-1] + .3, h), va="center", fontsize=10, arrowprops=dict(arrowstyle="-", lw=.6, color="#8C8C8C", shrinkA=0, shrinkB=3))
    a.set(xticks=x, xlim=(-.45, 6.85), ylim=(18.6, 48), ylabel="Mean error per hidden embryo (µm)")
    a.set_xticklabels([t for _, t in cols], fontsize=10)
    a.set_title("Error on every hidden embryo (grey lines) and the mean (bar, number)", loc="left", pad=10)

    rows = [("Registered main test", None, None), ("M2 vs M1", contrasts, "spatial model vs age-only trend"), ("M2 vs M0", contrasts, "spatial model vs copy latest"),
            ("M2 vs M0_medoid", contrasts, "spatial model vs copy middle"), ("Registered, secondary", None, None), ("M1 vs M0", contrasts, "age-only trend vs copy latest"),
            ("M3 vs M2", contrasts, "adding genes vs M2"), ("M3 vs M3_shuffle", contrasts, "genes vs shuffled genes"), ("M4 vs M3", contrasts, "adding neighbour genes vs M3"),
            ("M4 vs M4_null_neighbors", contrasts, "neighbours vs shuffled neighbours"), ("M5 vs M2", contrasts, "adding springs vs M2"),
            ("Extra controls, exploratory", None, None), ("M2 vs C_still", extra, "M2 vs noise smoothing only"), ("M2 vs C_position", extra, "M2 vs M2 without neighbours"),
            ("M2 vs C_linear", extra, "M2 vs one uniform stretch")]
    h = len(rows)
    b.axvline(0, c="#8C8C8C", lw=.8, zorder=1)
    for key, src, label in rows:
        h -= 1
        if src is None:
            b.text(-.02, h, key, transform=b.get_yaxis_transform(), ha="right", va="center", fontsize=11, fontweight="bold")
            continue
        c = src[key]
        col = "#9A9A9A" if c["bootstrap95_um"][0] <= 0 <= c["bootstrap95_um"][1] else "black"
        b.plot(c["bootstrap95_um"], [h, h], c=col, lw=2, solid_capstyle="butt")
        b.plot(c["delta_um"], h, "o", c=col, ms=6)
        b.text(-.02, h, label, transform=b.get_yaxis_transform(), ha="right", va="center", fontsize=10)
        b.text(1.01, h, f"{c['wins']} of 9", transform=b.get_yaxis_transform(), ha="left", va="center", fontsize=10)
    b.text(1.01, len(rows) - .1, "wins", transform=b.get_yaxis_transform(), ha="left", va="center", fontsize=10)
    b.set(ylim=(-.7, len(rows) - .2), xlim=(-12, 5.5), yticks=[], xlabel="Difference in mean error (µm)\nleft of zero: the first forecast is better")
    b.spines["left"].set_visible(False)
    b.set_title("Paired differences with 95% intervals (grey: the interval includes zero)", loc="left", pad=10, x=-.66)
    return fig


def figure_3(pairs, split, a):
    """pairs: mean distance of each of the 120 late pairs. a: historical-audit.json."""
    fig = plt.figure(figsize=(10, 9.2))
    p, q = fig.add_axes([.075, .545, .91, .4]), fig.add_axes([.375, .075, .59, .37])
    old = {"E18-20h_d", "E20-22h_a"}
    kind = [("with a stage 15–16 reference embryo", "o", "#0B62A4", "#0B62A4"), ("with one of the two oldest (low depth)", "s", "white", "#C84E00"), ("other stage 17 pairs", "o", "#A9A9A9", "#A9A9A9")]
    group = [[], [], []]
    for i, j, d in pairs:
        g = abs(split[i][0] - split[j][0])
        group[0 if "anchor" in (split[i][1], split[j][1]) else 1 if {i, j} & old else 2].append((g, d))
    for (label, m, face, edge), v in zip(kind, group):
        v = np.array(v)
        p.scatter(v[:, 0], v[:, 1], s=24, marker=m, facecolor=face, edgecolor=edge, lw=1, label=f"{label} ({len(v)})", zorder=2)
    r2 = a["A_reproduced"]["rule_2"]
    g = np.linspace(0, 7.6, 200)
    p.plot(g, np.sqrt(r2["same"] ** 2 + (r2["speed"] * g) ** 2), c="black", lw=1.6, label="fitted curve behind the 4.5 h", zorder=3)
    h = a["A_reproduced"]["hours_at_30pct"]
    p.plot([h, h], [10, np.sqrt(r2["same"] ** 2 + (r2["speed"] * h) ** 2)], c="black", lw=1, ls=(0, (4, 3)), zorder=1)
    p.text(h + .06, 12.4, "4.5 h", fontsize=11, va="center")
    p.set(xlim=(-.15, 7.9), ylim=(10, 72), xlabel="Age gap between two embryos (h, gene-based clock)", ylabel="Difference in CNS shape (µm)")
    p.legend(loc="upper left", frameon=False, fontsize=10, ncols=2, borderaxespad=.2)
    p.set_title("Shape difference against age gap, 120 pairs of 16 embryos", loc="left", pad=8)

    c, o = a["C_crossing"], a["C_other_lines_h"]
    iv = lambda k: (c[k]["hours_at_30pct"], c[k]["bootstrap_2.5_50_97.5_h"][0], c[k]["bootstrap_2.5_50_97.5_h"][2], c[k]["max_observed_gap_h"])
    rows = [("as reported (16 embryos, curve, 30% line)", iv("all_16")), ("20% line instead of 30%", (o["20%"], None, None, None)), ("40% line instead of 30%", (o["40%"], None, None, None)),
            ("straight line instead of a curve", (a["C_straight_line_instead_of_curve"]["hours_at_30pct"], None, None, None)), ("without the two oldest embryos", iv("without_two_oldest")),
            ("stage 17 embryos only", iv("stage17_only")), ("stage 17 without the two oldest", iv("stage17_without_two_oldest")), ("collection-window clock", iv("all_16_collection_window_clock"))]
    top = 11.
    q.axvspan(1.96, 3.82, color="#EFEFEF", lw=0, zorder=0)
    q.text(2.89, len(rows) - .35, "steps forecast\nin this experiment", ha="center", va="bottom", fontsize=10)
    for k, (label, (v, lo, hi, reach)) in enumerate(rows):
        y = len(rows) - 1 - k
        q.text(-.02, y, label, transform=q.get_yaxis_transform(), ha="right", va="center", fontsize=11)
        if lo is not None:
            q.plot([lo, top if hi is None or hi > top else hi], [y, y], c="#6B6B6B", lw=1.8, solid_capstyle="butt")
            if hi is None or hi > top:
                q.annotate("", (top + .35, y), (top - .2, y), arrowprops=dict(arrowstyle="-|>", color="#6B6B6B", lw=1.8, shrinkA=0, shrinkB=0))
        if v <= top:
            q.plot(v, y, "o", c="black", ms=7, zorder=3)
        else:
            q.text(top - .3, y + .2, f"estimate {v:.0f} h", ha="right", va="bottom", fontsize=10)
        if reach is not None and reach <= top:
            q.plot([reach, reach], [y - .3, y + .3], c="#C84E00", lw=2.4, zorder=4)
    q.plot([], [], c="#C84E00", lw=2.4, label="longest gap that was observed")
    q.legend(loc="lower right", frameon=False, fontsize=10, bbox_to_anchor=(1., .99), borderaxespad=0)
    q.set(xlim=(0, top + .4), ylim=(-.6, len(rows) - .4), yticks=[], xticks=range(0, 12, 2), xlabel="Hours until shapes differ by the chosen amount (dot: estimate, line: 95% interval)")
    q.spines["left"].set_visible(False)
    return fig


def main():
    sys.path.insert(0, str(RUN.parents[1]))
    import models, run
    private = Path(sys.argv[1])
    age, s, x = ages(), load("forecast/summary.json"), load("forecast/controls-summary.json")
    order = sorted(s["target_order"], key=age.get)
    err = {m: dict(zip(s["target_order"], v["target_means_um"])) for m, v in s["scores"].items()}
    stores, _ = run.read_panel(private / "target", run.panel("target"), False)
    clouds = {}
    for n in order:
        y = run.sample(stores, n, None, SEED).xyz
        y = y - y.mean(0)
        for m in COL:
            k = np.load(private / "pred" / f"{m}_{SEED}.npy")
            k = k - k.mean(0)
            best = np.inf
            for i in range(7):                    # same alternation as the registered score
                q, c = models.match(k, y)
                if c < best:
                    best, keep = c, k
                u, _, vt = np.linalg.svd(k.T @ q)
                u[:, -1] *= np.sign(np.linalg.det(u @ vt))
                k = k @ (u @ vt)
            clouds[n, m] = (keep, y)
    figure_1(clouds, err, age, order).savefig(HERE / "forecast_vs_hidden_embryos.png")
    figure_2(err, s["contrasts"], x["contrasts"], age, order).savefig(HERE / "errors_and_comparisons.png")
    info = {r["id"]: (float(r["age_h"]), r["role"]) for r in csv.DictReader((RUN.parents[1] / "split.csv").open())}
    pairs = [(r["id_a"], r["id_b"], float(r["distance_um"])) for r in csv.DictReader((RUN / "audit/original-pairs.csv").open())]
    figure_3(pairs, info, load("audit/historical-audit.json")).savefig(HERE / "how_firm_is_4_5_hours.png")


if __name__ == "__main__":
    main()
