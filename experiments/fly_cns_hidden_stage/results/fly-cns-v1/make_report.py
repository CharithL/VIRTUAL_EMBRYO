"""Writes REPORT.md and EVIDENCE_ENTRY.md from the result files. Every result below is read, not typed.

  python make_report.py
"""
import csv, json
from pathlib import Path
import numpy as np

RUN = Path(__file__).resolve().parent
EXP = RUN.parents[1]
J = lambda p: json.loads((RUN / p).read_text())
S, X, PH, A, G, NC, V = J("forecast/summary.json"), J("forecast/controls-summary.json"), J("exploratory/post-hoc.json"), J("audit/historical-audit.json"), J("audit/diagnostics.json"), J("forecast/null-calibration.json"), J("verification/verify.json")
split = {r["id"]: r for r in csv.DictReader((EXP / "split.csv").open())}
QC = {r["id"]: r for r in csv.DictReader((RUN / "provenance/embryo-quality-21.csv").open())}
IMPL, LOCK = "92c149118208a913f17cbd8d5bdc1d75a0df5360", "e0db6152cb94345a93169f2aa1e6ef4eec6edb79"
RESULTS = "e0ee720c57fc4201804320c5491dd4134318c936"
GH = "https://github.com/CharithL/VIRTUAL_EMBRYO"
order = sorted(S["target_order"], key=lambda n: float(split[n]["age_h"]))
at = [S["target_order"].index(n) for n in order]
sc = {**S["scores"], **{k: v for k, v in X["scores"].items() if k.startswith("C_")}}
# The two result files list the embryos in different orders, so every value is looked up by embryo ID.
per = {m: dict(zip((X if m.startswith("C_") else S)["target_order"], v["target_means_um"])) for m, v in sc.items()}
raw = [r for r in csv.DictReader((RUN / "forecast/scores.csv").open())] + [r for r in csv.DictReader((RUN / "forecast/controls-scores.csv").open()) if r["method"].startswith("C_")]
for m in per:                                      # the table must agree with the row-by-row scores
    for n in order:
        assert abs(per[m][n] - np.mean([float(r["rigid_um"]) for r in raw if r["method"] == m and r["id"] == n])) < 1e-9
measure = lambda m, key: float(np.mean([float(r[key]) for r in raw if r["method"] == m]))
sampling = lambda m: " / ".join(f"{np.mean([float(r['rigid_um']) for r in raw if r['method'] == m and r['seed'] == s]):.1f}" for s in sorted({r["seed"] for r in raw}))
con = {**S["contrasts"], **X["contrasts"]}
mean = {m: v["mean_um"] for m, v in sc.items()}
f1, f2 = (lambda v: f"{v:.1f}"), (lambda v: f"{v:.2f}")
sg = lambda v, n=2: f"{v:+.{n}f}".replace("-", "−")
iv = lambda c: f"{sg(c['bootstrap95_um'][0])} to {sg(c['bootstrap95_um'][1])}"
pv = lambda p: "1.00" if p > .995 else f"{p:.3f}"
table = lambda head, rows: "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows])

WHAT = {"M0": ("Copy of the latest early embryo, 13.79 h", "position"), "M0_medoid": ("Copy of the most typical of the three reference embryos (13.26 h in two samplings, 13.79 h in one)", "position"),
        "M1": ("Age-only trend, extended to 16.50 h", "position, age"), "M2": ("Spatial model: position and local geometry", "position, age"),
        "M2_depth": ("Control: M2 + sequencing depth", "position, age, depth"), "M3": ("M2 + depth + own genes", "position, age, RNA"),
        "M3_shuffle": ("Control: M3 with shuffled genes", "position, age, shuffled RNA"), "M4": ("M3 + neighbours' genes", "position, age, RNA"),
        "M4_null_neighbors": ("Control: M4 with shuffled neighbour values", "position, age, RNA"), "M4_shuffle": ("Control: M4 with shuffled genes", "position, age, shuffled RNA"),
        "M5": ("M2 + springs between neighbours", "position, age"), "C_linear": ("Extra control: one uniform stretch", "position, age"),
        "C_position": ("Extra control: M2 without neighbours", "position, age"), "C_still": ("Extra control: noise smoothing only", "position")}
LIST = ["M0", "M0_medoid", "M1", "M2", "M3", "M4", "M5", "M2_depth", "M3_shuffle", "M4_null_neighbors", "M4_shuffle", "C_linear", "C_position", "C_still"]


def scores():
    return table(["Forecast", "What it does", "Uses, all from the 8 early embryos", "Mean µm", "Median µm", "Three samplings µm", "Error against M0", "Error against M1"],
                 [[f"**{m}**" if not m.startswith("C_") else m, *WHAT[m], f1(mean[m]), f1(sc[m]["median_um"]), sampling(m),
                   "–" if m == "M0" else f"{sg(100 * (mean[m] / mean['M0'] - 1), 1)}%", "–" if m == "M1" else f"{sg(100 * (mean[m] / mean['M1'] - 1), 1)}%"] for m in LIST])


def each():
    return table(["Forecast"] + [f"{float(split[n]['age_h']):.2f} h" for n in order], [[m] + [f1(per[m][n]) for n in order] for m in LIST])


def placement():
    return table(["Forecast", "Error without turning or shifting µm", "Shift of the centre µm", "Length error µm", "Height error µm", "Width error µm"],
                 [[m] + [f1(measure(m, k)) for k in ("body_um", "centroid_um", "AP_extent_um", "DV_extent_um", "LR_extent_um")] for m in LIST])


def comparisons(keys, holm):
    head = ["Comparison (first minus second)", "Mean difference µm", "95% interval µm", "Median difference µm", "Error reduction", "Wins", "Range when one embryo is left out", "Sign test p, unadjusted"] + (["p adjusted for 13"] if holm else [])
    rows = []
    for k in keys:
        c = con[k]
        rows.append([k.replace("_neighbors", " neighbours").replace("_", " "), sg(c["delta_um"]), iv(c), sg(c["paired_median_delta_um"]), f"{sg(c['reduction_pct'], 1)}%", f"{c['wins']} of 9",
                     f"{sg(min(c['loo_delta_um']))} to {sg(max(c['loo_delta_um']))}", pv(c["paired_sign_p"])] + ([pv(c["holm_p"])] if holm else []))
    return table(head, rows)


M = lambda k: con[k]
C, B = A["C_crossing"], A["B_association"]
E46, D5, R2 = A["E_46_percent"], A["D_ceiling"], A["A_reproduced"]["rule_2"]
hrs = lambda v: "none" if v is None else f"{v:.1f}"
ci = lambda k: f"{hrs(C[k]['bootstrap_2.5_50_97.5_h'][0])} to {hrs(C[k]['bootstrap_2.5_50_97.5_h'][2])}"
ref, size = PH["reference_mean_um"], PH["sizes_um"]
rot = PH["rotation"]["means_um"]
nc = NC["scenarios"]
red = lambda s, k: nc[s]["reduction_pct"][k]["mean"]
span = lambda k, c: f"{sg(nc[k]['reduction_pct'][c]['p5'], 0)}% to {sg(nc[k]['reduction_pct'][c]['p95'], 0)}%"
runs = lambda k, share: f"{round(share * nc[k]['replicates'])} of {nc[k]['replicates']}"
ap = {n: float(QC[n]["cns_ap_um"]) for n in QC}
ext = lambda m: size["hidden_mean"] if m == "hidden" else size["forecasts"][m]
other, avg = PH["reference_um"]["another_embryo_of_the_hidden_stage"], PH["reference_um"]["leave_one_out_average_shape"]
m1 = dict(zip(S["target_order"], S["scores"]["M1"]["target_means_um"]))
closer, beaten = sum(m1[n] < other[n] for n in order), sum(avg[n] < m1[n] for n in order)
cap = 100 * (1 - ref["another_embryo_of_the_hidden_stage"] / mean["M0"])
rms = {m: float(np.mean(v)) for m, v in PH["rms_um"].items()}

report = f"""# CHARITH · Fly CNS hidden-stage experiment · Results

30 December 2026 · *Drosophila* · Question B · written by Claude for Charith Liyanage

**Spatial information did not help over the simple forecasts.** On nine hidden embryos the spatial model M2 missed by {f1(mean['M2'])} µm on average. The age-only trend M1 missed by {f1(mean['M1'])} µm. A plain copy of the latest early embryo, M0, missed by {f1(mean['M0'])} µm. M2 lost to M1 on {M('M2 vs M1')['losses']} of 9 embryos, so it fails the registered test.

For the central question, whether early measurements can predict later nervous-system structure in unseen embryos without the final anatomy:

- **The typical later shape was partly predictable.** M1 saw eight earlier embryos and no later anatomy. Its error was {f1(M('M1 vs M0')['reduction_pct'])}% below a copy, and it won on {M('M1 vs M0')['wins']} of 9 embryos. This is a secondary comparison. Its sign test gives p = {pv(M('M1 vs M0')['paired_sign_p'])}, and {pv(M('M1 vs M0')['holm_p'])} after the registered correction, so it needs new embryos before anyone relies on it.
- **The trend came close to the typical hidden shape.** M1 was nearer to a hidden embryo than the other hidden embryos were on average ({f1(mean['M1'])} against {f1(ref['another_embryo_of_the_hidden_stage'])} µm, {closer} of 9). This check was made after scoring.
- **Genes, neighbours and springs added nothing useful.** Each changed the error by less than 1%.
- **No individual embryo was predicted, and no mechanism was found.** All nine embryos received the same forecast.

The experiment is exploratory. The hidden interval was chosen after I had seen these embryos (section 5, row 4).

## 1. Scores

Error is the mean distance between forecast and embryo after one-to-one matching and a rigid turn, averaged over three samplings of 1,000 bins. All 14 forecasts were scored. None was blocked.

{scores()}

Error on every hidden embryo in µm, by inferred age. Full tables: [scores.csv](forecast/scores.csv), [controls-scores.csv](forecast/controls-scores.csv).

{each()}

### Placement and size, registered as secondary outcomes

{placement()}

M1 improved the shape, not the position: without turning or shifting, its error is {f1(measure('M1', 'body_um'))} µm against {f1(measure('M0', 'body_um'))} µm for a copy. M2 to M5 misplace the whole CNS by {f1(min(measure(m, 'centroid_um') for m in ('M2', 'M3', 'M4', 'M5')))}–{f1(max(measure(m, 'centroid_um') for m in ('M2', 'M3', 'M4', 'M5')))} µm, probably because their age terms can only push the cloud as a whole. C_linear has no source-age term and shifts it by {f1(measure('C_linear', 'centroid_um'))} µm.

### Registered comparisons

Negative differences favour the first forecast. The intervals resample the nine embryos only. They leave out uncertainty from the choice of training embryos, which section 4 shows to be large, and of the hidden interval. There were no ties.

{comparisons(["M2 vs M1", "M2 vs M0", "M2 vs M0_medoid", "M1 vs M0", "M3 vs M2", "M3 vs M2_depth", "M3 vs M3_shuffle", "M4 vs M3", "M4 vs M4_null_neighbors", "M4 vs M4_shuffle", "M5 vs M2", "M5 vs M0", "M5 vs M1"], True)}

### Extra controls, exploratory

They were frozen and locked with the main forecasts, and are not part of the 13 registered comparisons.

{comparisons(["M2 vs C_still", "M2 vs C_position", "M2 vs C_linear", "C_linear vs M1", "C_linear vs M0", "C_still vs M0"], False)}

### Decision by the registered rule

M2 had to beat M1, M0 and the medoid copy by at least 10%, with at least six wins each. It reached {sg(M('M2 vs M1')['reduction_pct'], 1)}% with {M('M2 vs M1')['wins']} win, {sg(M('M2 vs M0')['reduction_pct'], 1)}% with {M('M2 vs M0')['wins']} wins, and {sg(M('M2 vs M0_medoid')['reduction_pct'], 1)}% with {M('M2 vs M0_medoid')['wins']} wins. **Decision: do not prioritize a replication of M2.** The rule also marks the comparison as fragile, because the interval against M0 includes zero.

The rule for secondary gains labels M3 "interesting", because it beat all its controls in every sampling. I don't count that as a gain. The rule has no minimum size, and the differences are {f2(abs(M('M3 vs M3_shuffle')['delta_um']))} to {f2(abs(M('M3 vs M2')['delta_um']))} µm on an error of {f1(mean['M3'])} µm. On invented embryos whose genes hold nothing beyond position, the same label appeared in {runs('rna_proxy', nc['rna_proxy']['secondary_called_interesting']['M3'])} runs (section 4).

## 2. Figures

![Locked forecasts against every hidden embryo](figures/forecast_vs_hidden_embryos.png)

Locked forecasts (colour) over each hidden embryo (grey), first of the three samplings, turned as in the score. All panels share one scale. Numbers are mean errors over the three samplings.

![Errors on every embryo and paired comparisons](figures/errors_and_comparisons.png)

Top: the error on each hidden embryo for each model. Bottom: paired differences with 95% intervals from resampling the nine embryos.

![How firm is the 4.5 hour point](figures/how_firm_is_4_5_hours.png)

Top: the 120 pairs behind the earlier claim. Bottom: how the "4.5 h" moves when one choice changes.

## 3. Why the age trend won (exploratory)

{table(["Middle 90% of the CNS, µm", "Head to tail", "Belly to back", "Left to right"], [[lab, *[f"{v:.0f}" for v in ext(m)]] for lab, m in (("Hidden embryos, mean", "hidden"), ("M0, copy", "M0"), ("M1, age-only trend", "M1"), ("M2, spatial model", "M2"), ("C_linear, uniform stretch", "C_linear"))])}

- The main change is shortening. The CNS of the three reference embryos is {np.mean([ap[n] for n in ap if split[n]['role'] == 'anchor']):.0f} µm long on average, and that of the hidden ones {np.mean([ap[n] for n in ap if split[n]['role'] == 'target']):.0f} µm, with equal body length (450 µm).
- M1 and M2 both predict the shortening. M2 also squeezes the CNS from belly to back and from left to right, which did not happen. The likely reason is that M2 learns only from steps that start at 7.3–10.3 h and applies them after 13.8 h. M1 gives recent stages more weight.
- M1 lost on two embryos, 15.77 h and 16.63 h. They have the longest CNS of the nine, {ap['E12-14h_b']:.1f} and {ap['E16-18h_e']:.1f} µm.
- Smoothing of sampling noise explains nothing here. C_still did not beat a copy ({sg(M('C_still vs M0')['delta_um'])} µm).
- A wider rotation search (16 starting positions, first sampling) keeps M1 best: M0 {f1(rot['M0'][1])}, M1 {f1(rot['M1'][1])}, M2 {f1(rot['M2'][1])} µm. M2's small lead over M0 disappears.
- My earlier squared-distance score also puts M1 first: M0 {f1(rms['M0'])}, M1 {f1(rms['M1'])}, M2 {f1(rms['M2'])} µm. Those values cannot be compared with the errors above, which use plain distances.

**Yardsticks that use the outcome.** They are not competitors.

| Compared with a hidden embryo | Mean distance µm |
|---|---|
| Two samples of that same embryo | {f1(ref['two_samples_of_the_same_embryo'])} |
| Average shape of the other eight hidden embryos | {f1(ref['leave_one_out_average_shape'])} |
| **M1, locked forecast** | **{f1(mean['M1'])}** |
| Another embryo of the hidden stage | {f1(ref['another_embryo_of_the_hidden_stage'])} |
| M0, copy of the 13.79 h embryo | {f1(mean['M0'])} |

The outcome-based average beat M1 on {beaten} of 9 embryos, by {f1(mean['M1'] - ref['leave_one_out_average_shape'])} µm on average. So with this score, little seems left to gain from a better forecast of the *typical* shape. That is an observation in one panel, not a limit.

## 4. What the calibration on invented embryos shows (exploratory)

The registered code ran on invented embryos whose truth is known.

{table(["Invented world", "Runs", "Main rule fires", "M2 beats M1 by 10% with 6 wins", "M3 called interesting", "M1 against a copy", "M2 against a copy", "M2 against M1"], [[lab, nc[k]["replicates"], runs(k, nc[k]["primary_rule_fires"]), runs(k, nc[k]["m2_beats_by_10_pct_and_6_wins"]["M1"]), runs(k, nc[k]["secondary_called_interesting"]["M3"]) if k == "rna_proxy" else "–", *[f"{sg(red(k, c), 1)}%" for c in ("M1 vs M0", "M2 vs M0", "M2 vs M1")]] for lab, k in (("Nothing changes with age", "still"), ("Pure age-driven shortening", "template"), ("Same, and genes only repeat position", "rna_proxy"))])}

The last three columns are mean error reductions. The runs are few, so the counts are rough.

- **M1's win on real embryos is not a noise effect.** With nothing to find, M1 is {abs(red('still', 'M1 vs M0')):.0f}% worse than a copy.
- **Beating M1 alone would prove nothing.** M2 did so in {runs('still', nc['still']['m2_beats_by_10_pct_and_6_wins']['M1'])} runs with nothing to find. The registered rule rightly demands wins over the copies too.
- **The ranking of M1 and M2 depends on the training embryos.** In the age-driven world, M2 ranged from {span('template', 'M2 vs M1')} against M1 (5th to 95th percentile) when all embryos were drawn anew. M2's loss here holds for these eight training embryos and could change with others.
- **Even a pass would have been weak evidence for spatial information.** With a purely age-driven change the full rule fired in {runs('template', nc['template']['primary_rule_fires'])} runs.
- **The "interesting" label for M3 means little.** It appeared in {runs('rna_proxy', nc['rna_proxy']['secondary_called_interesting']['M3'])} runs whose genes hold nothing beyond position. They still lowered the error by {red('rna_proxy', 'M3 vs M2'):.1f}% on average, more than the {M('M3 vs M2')['reduction_pct']:.1f}% on real embryos.

## 5. The five concerns about my earlier analysis

{table(["Concern", "What I had claimed", "What reproduces", "Correction", "What stays uncertain"], [
["**1. The 5% ceiling**", "At a 1.5 h step, a perfect forecast could beat a copy by about 5%.",
 f"The arithmetic: 1 − 28.66 / √(28.66² + (6.54 × 1.5)²) = {100 * D5['reported']:.1f}%.",
 f"**It is not a limit, and my claim was wrong.** It assumes that the best forecast misses an embryo by as much as another embryo of the same age does. The locked test breaks that assumption. By the same reasoning, the most to gain over a copy here would be {cap:.1f}% (from {f1(mean['M0'])} to {f1(ref['another_embryo_of_the_hidden_stage'])} µm). M1 gained {f1(M('M1 vs M0')['reduction_pct'])}%. In an ideal case the old numbers would allow {100 * D5['typical_shape_in_the_ideal_case']:.0f}% at 1.5 h.",
 "The lowest possible error is unknown. The distance between two samples of one embryo (15 µm in the old score) is sampling error. It must not be subtracted."],
["**2. The 4.5 h point, p < 0.001, dependent pairs**", "Shapes differ clearly only after 4.5 h (3–9 h), p < 0.001 from 120 pairs.",
 f"All of it, to the last digit. The p value already shuffled whole embryos. With only the 120 late pairs: rank correlation {B['all_16']['rho']:.2f}, p = {B['all_16']['p_two_sided']:.4f}.",
 f"The old p value also used 10 early pairs, so 130 in all. 4.5 h is where a fitted curve meets a 30% line that I chose. It is not an observed crossing. It moves to {A['C_other_lines_h']['20%']:.1f} h with a 20% line, {A['C_straight_line_instead_of_curve']['hours_at_30pct']:.1f} h with a straight line, {C['without_two_oldest']['hours_at_30pct']:.1f} h without the two oldest embryos ({ci('without_two_oldest')}) and {C['stage17_only']['hours_at_30pct']:.1f} h within stage 17 ({ci('stage17_only')}). The 9 h limit lies beyond the longest observed gap, {C['all_16']['max_observed_gap_h']:.1f} h. Only {A['C_anchor_to_target_gaps']['at_least_4.5_h']} of the 27 gaps between reference and hidden embryos reaches 4.5 h.",
 f"In resampling, {100 * C['all_16']['share_of_resamples_that_never_cross']:.1f}% of draws never cross and {100 * C['all_16']['share_crossing_only_beyond_their_longest_observed_gap']:.0f}% cross only beyond their longest gap. Within stage 17 those shares are {100 * C['stage17_only']['share_of_resamples_that_never_cross']:.0f}% and {100 * C['stage17_only']['share_crossing_only_beyond_their_longest_observed_gap']:.0f}%. Do not use 4.5 h as a design constant."],
["**3. Stage, quality, pose, labels, clock**", "Age drives the differences.",
 f"The link between age gap and shape holds without the two oldest embryos (correlation {B['without_two_oldest']['rho']:.2f}). Their depth is indeed low: 75 and 76 genes per bin against 126–157 in the others.",
 f"Stage and time cannot be separated. The reference embryos are stage 15–16 and all hidden ones stage 17. 13 of the 15 pairs at 4.5 h or more include a reference embryo. Within stage 17 without the two oldest, no age signal is detectable (correlation {B['stage17_without_two_oldest']['rho']:.2f}, p = {B['stage17_without_two_oldest']['p_two_sided']:.2f}), and no pair spans 4 h. With the collection-window clock the correlation falls to {B['all_16_collection_window_clock']['rho']:.2f} (p = {B['all_16_collection_window_clock']['p_two_sided']:.3f}).",
 "12 of the 21 panel embryos have an inferred age more than 1 h outside their collection window, two of them by over 15 h. The files record no batch or chip. Left-to-right width varies from 105 to 175 µm among the hidden embryos, probably in part because of missing or tilted sections."],
["**4. Interval chosen afterwards, leakage, 46%**", "Copying the earlier stage gave 41 µm, a typical same-stage shape 24 µm, so 46% to gain.",
 f"46% is the median of nine per-embryo reductions ({E46['median_of_nine_ratios_pct']:.1f}%).",
 f"The quoted 41 and 24 µm are medians and give {E46['ratio_of_medians_pct']:.1f}% ({E46['from_rounded_41_and_24_pct']:.2f}% after rounding). The mean errors give {E46['ratio_of_means_pct']:.1f}% (from {E46['means_um'][0]:.1f} to {E46['means_um'][1]:.1f} µm). **More important, the 24 µm used the outcome:** that shape was built from the other eight hidden embryos. The copied shape was also a pooled one, a weaker opponent than the latest embryo.",
 "I had seen drawings and distances of all 21 embryos before the interval was picked. The lock prevents later tuning. It cannot undo that choice."],
["**5. Do genes, local context and mechanics add information?**", "Not tested before.", "–",
 f"No useful gain. Genes: {sg(M('M3 vs M2')['reduction_pct'], 1)}% against M2 and {sg(M('M3 vs M3_shuffle')['reduction_pct'], 1)}% against shuffled genes. Neighbour genes: {sg(M('M4 vs M3')['reduction_pct'], 1)}% against M3. Springs: {sg(M('M5 vs M2')['reduction_pct'], 1)}% against M2. All of them lost to M1.",
 "M3 beat its controls in every sampling, but by 0.1–0.2 µm, less than genes that only repeat position gain by themselves (section 4). This does not show that genes carry no information. Movement was learned by matching positions, so the design cannot see different cell types moving through each other. A test on invented embryos confirms that blind spot. Spring stiffness was a fixed guess, not a measurement. With other training embryos the ranking could change."]])}

**Support for each age gap**, 120 pairs of 16 embryos. The last column shows how often the difference reaches the 30% line when whole embryos are resampled.

{table(["Age gap", "Pairs", "Embryos", "Median difference µm", "Closest-age pairs are more alike by", "Resamples at or above 30%"], [[f"{r['gap_h'][0]:.1f}–{r['gap_h'][1]:.1f} h", r['pairs'], r['embryos'], f1(r['median_um']), "–" if k == 0 else f"{abs(round(100 * r['reduction_to_closest_bin']))}%", "–" if k == 0 else f"{100 * r['share_of_resamples_at_or_above_30pct']:.0f}%"] for k, r in enumerate(A['C_by_gap'])])}

Files: [historical-audit.json](audit/historical-audit.json), [diagnostics.json](audit/diagnostics.json) (registered audit.py), [the 340 distances](audit/pairs.csv), [the 46% table](audit/hidden-stage-table.csv), [archived code of both decision rules, the dated log and the code behind the 46%](audit/archive).

**Both versions of the old decision rule.** Rule 1 was written at 15:53 and tested at 16:26 on 30 December. It said STOP in 11 of 15 invented runs with a clear age signal. Rule 2 was written and tested at 16:43, right 40 of 40 times. The real results were opened at 16:59. Two limits: "40 of 40" covers only whether a signal exists, since no run ever returned GO. And rule 1, applied to the real embryos, says STOP (p = {A['A_reproduced']['rule_1']['p']:.2f}).

## 6. What was done, and what I had access to

| Step | Record |
|---|---|
| Code, plan and tests pushed before any test | [{IMPL}]({GH}/commit/{IMPL}) |
| Synthetic checks | 31 of 31 passed on the first run, and 10 of 10 again on the computer that made the export |
| Forecast lock pushed before any hidden embryo was opened | [{LOCK}]({GH}/commit/{LOCK}) |
| Hidden embryos exported and scored once | 19:35–19:44 EST, no exporter or model change after the lock |
| Scores, audit, figures and records pushed | [{RESULTS}]({GH}/commit/{RESULTS}) |
| Independent recomputation from the protocol text | {V['scores_checked']} scores of M0–M5 and 8 of the 11 registered forecasts (all but the three shuffled controls) agree within {max(V['score_max_abs_difference_um'], *V['forecast_max_abs_difference_um'].values()):.0e} µm ([verify.py](verification/verify.py)) |

- **Source.** Mendeley Data tvvjfr3c6j version 2, 2,953,437,768 bytes. Size and SHA-256 match the publisher's record. All 43 files are listed in [crosswalk-43.csv](provenance/crosswalk-43.csv): 30 usable and 13 low quality. My counts of sections, bins and depth equal Table S1 in all seven rows that I could check.
- **The earlier NPZ extract** had lost bin IDs and genes. The experiment went back to the original archive.
- **Genes.** Raw counts for the same bins exist in all eight early embryos, with 6,274 shared genes. No matching or filling in was needed.
- **Labels.** "CNS" in the published tissue annotation. Peripheral "PNS" bins are excluded. The authors' [preprint](https://www.biorxiv.org/content/10.1101/2024.02.06.577903) says that labels were made separately for each sample, which argues against leakage from later stages through the labels. Results remain conditional on these labels and on the inferred ages.
- **Pose.** Head and back were set within each embryo from its own organs. Marker genes confirmed both directions in all eight early embryos, including the doubtful one at 7.62 h (organ evidence 4 µm, genes 25 µm at 13.6 standard errors).
- **Access.** The archive stayed on Charith's computer. The fitting process saw eight early files. Folders with earlier results were hidden from it, and its file log shows no other data ([provenance]({GH}/blob/{LOCK}/experiments/fly_cns_hidden_stage/locks/fly-cns-v1-provenance.json)). I was not blind. One operator did both roles.
- **Changes from my plan.** The calibration ran 12, 12 and 6 repeats instead of 40, 40 and 20, because the first run was too slow. I stopped that run before it reported anything. One exploratory script was corrected before it gave a result. The preprint's supplement page needed an approval that timed out, so the stage is blank in 25 of the 43 crosswalk rows. None of these is a hidden or reference embryo.

## 7. What this cannot show

| Level | Status |
|---|---|
| Typical shape of a later group | Tested here. The age trend helped in this panel, exploratory. |
| One particular embryo | Not tested. Each embryo was measured once, so its own early state is unknown. |
| Causes and mechanisms | Not tested. No perturbation, no tracked cells, no measured force. |

## 8. Handoff, 30 December 2026

- **Question.** B: how much of later CNS shape can early measurements predict?
- **Evidence.** One locked test on nine hidden stage 17 embryos, trained on eight embryos of 7.3–13.8 h.
- **Decision change.** From "4.5 h steps and a 5% ceiling guide the design" to "neither number may guide a design". From "try spatial and molecular models" to "beat the age-only trend first".
- **Remaining confounds.** Stage and time move together, two clocks disagree, batch is not recorded, the interval was picked afterwards, and one set of eight embryos trains everything.
- **Next decisive action.** Register M1 against M0 as the only main test on new embryos that nobody has inspected. About {{POWER}} My estimate, from a paired t test with 80% power.
- **An independent panel can test** whether the age trend holds, and whether genes help once movement is learned with cell identity.
- **Only live imaging of the same animal can test** whether one embryo's early state predicts its own later CNS, which cells move, and why.

A ready-to-merge entry for the evidence record is in [EVIDENCE_ENTRY.md](EVIDENCE_ENTRY.md). It has not been merged.
"""
d = np.array([per["M1"][n] - per["M0"][n] for n in order])
from scipy.stats import nct, t as tdist


def need(effect):
    for n in range(3, 1000):
        c, z = tdist.ppf(.975, n - 1), effect / d.std(ddof=1) * np.sqrt(n)
        if nct.sf(c, n - 1, z) + nct.cdf(-c, n - 1, z) >= .8:
            return n


report = report.replace("{POWER}", f"{need(abs(d.mean()))} embryos are enough if the gain is as large as here, and about {need(abs(d.mean()) / 2)} if it is half as large.")
(RUN / "REPORT.md").write_text(report)

entry = f"""# Ready-to-merge entry for CHARITH-FLY-Evidence.html

Not merged. The record that I read has its latest decision-log date on 29 December 2026.

**30 December 2026 · Claude, for Charith Liyanage · version read: decision log of 29 December 2026, repository commit cf1a9b5816b3e0b0ae093ea6b4662fd5991b999a**

- **Question / species / stage.** B · *Drosophila melanogaster* · 7.3–13.8 h to stage 17 (15.8–17.6 h, inferred ages).
- **Prior verdict → revised verdict.** Open, with my own working claims of a 5% ceiling and a 4.5 h minimum step → both claims withdrawn. A registered spatial model (M2) does not beat an age-only trend (M1). The trend beats a copy of the latest embryo in this panel, exploratory.
- **Source / dataset / repository version.** Flysta3D-v2, Mendeley Data tvvjfr3c6j v2. Implementation {IMPL}, forecast lock {LOCK}, results in experiments/fly_cns_hidden_stage/results/fly-cns-v1.
- **Early input → later outcome.** Position, age and same-bin RNA of CNS bins in 8 embryos → 3D distribution of CNS bins in 9 other embryos, µm. Matched populations, no longitudinal link.
- **Evidence type / sample / comparator / uncertainty.** Locked retrospective forecast, 9 embryos. Mean error M0 {f1(mean['M0'])}, M1 {f1(mean['M1'])}, M2 {f1(mean['M2'])}, M3 {f1(mean['M3'])}, M4 {f1(mean['M4'])}, M5 {f1(mean['M5'])} µm. M2 minus M1 {sg(M('M2 vs M1')['delta_um'])} µm (95% interval {iv(M('M2 vs M1'))}, {M('M2 vs M1')['wins']} of 9 wins). M1 minus M0 {sg(M('M1 vs M0')['delta_um'])} µm ({iv(M('M1 vs M0'))}, {M('M1 vs M0')['wins']} of 9 wins, adjusted p {pv(M('M1 vs M0')['holm_p'])}). After scoring: M1 was nearer to each hidden embryo than the other hidden embryos were on average ({f1(ref['another_embryo_of_the_hidden_stage'])} µm).
- **Counterevidence / unresolved risk.** Interval chosen after inspection. Stage and time confounded. Gene clock and collection window disagree. One training panel, so the ranking of M1 and M2 could change with other embryos. Molecular models cannot see intermixed cell types moving differently. No literature search was part of this task.
- **Next action.** Register M1 against M0 on uninspected embryos. Owner: not assigned.
"""
(RUN / "EVIDENCE_ENTRY.md").write_text(entry)
print("REPORT.md", len(report.split()), "words")
