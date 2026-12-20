"""Score R03 after the lock was verified on GitHub (commit 7e445de)."""
import subprocess
import sys
from pathlib import Path

import numpy as np
import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, load, paired_boot, save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
BOOK = Path(sys.argv[1])
subprocess.run(["sha256sum", "-c", "SHA256SUMS"], cwd=HERE / "lock", check=True)
src = load(HERE / "lock" / "source.json")
if sha(BOOK) != src["sha256"]:
    raise ValueError("Workbook hash changed")
pred = load(HERE / "lock" / "predictions.json")["units"]
b = openpyxl.load_workbook(BOOK, read_only=True, data_only=True)
day3 = {}
for key, sheets in src["sheets"].items():
    for s in sheets:
        rows = list(b[s].iter_rows(min_row=1, max_row=6, values_only=True))
        assert rows[5][0] == "Day 3", s
        for j in range(1, len(rows[5])):
            u = ("immature" if "immature" in s else "mature") + "_" + \
                ("control" if j <= 16 else "dserine") + "_col%02d" % j
            if u in pred and isinstance(rows[5][j], (int, float)):
                day3.setdefault(u, {})[key] = float(rows[5][j])
out, lines = {}, []
for key in ("length", "tips"):
    units = sorted(u for u in pred if key in pred[u] and key in day3.get(u, {}))
    missing = sorted(u for u in pred if key in pred[u] and u not in units)
    actual = np.array([day3[u][key] for u in units])
    err = {r: np.abs(np.array([pred[u][key][r] for u in units]) - actual) for r in RULES}
    res = {"all": paired_boot(err, units, 20261222), "missing_day3": missing,
           "mean_actual": float(actual.mean()),
           "mean_signed_error": {r: float(np.mean(np.array([pred[u][key][r] for u in units]) - actual)) for r in RULES}}
    for grp in ("control", "dserine", "immature", "mature"):
        idx = [i for i, u in enumerate(units) if grp in u.split("_")[:2]]
        res["mae_" + grp] = {"n": len(idx), **{r: float(err[r][idx].mean()) for r in RULES}}
    out[key] = res
    if key == "length":
        lines = [(u, actual[i], *[pred[u][key][r] for r in RULES]) for i, u in enumerate(units)]
save(HERE / "results" / "scores.json", out)
with (HERE / "results" / "observations.csv").open("x") as fh:
    fh.write("cell,actual_day3_length_um,M0,M1,M2\n")
    for r in lines:
        fh.write("%s,%.3f,%.3f,%.3f,%.3f\n" % r)
for key, res in out.items():
    a = res["all"]
    print(key, a["units"], {r: round(x, 2) for r, x in a["mae"].items()},
          "M2-M0", [round(a["M2_minus_M0"][k], 2) for k in ("diff", "lo", "hi")],
          "M2-M1", [round(a["M2_minus_M1"][k], 2) for k in ("diff", "lo", "hi")],
          "PASS" if a["pass"] else "no pass", "missing", res["missing_day3"])
    print("  bias", {r: round(x, 1) for r, x in res["mean_signed_error"].items()}, "mean", round(res["mean_actual"], 1))
    for g in ("control", "dserine", "immature", "mature"):
        print("  ", g, {k: (round(v, 1) if isinstance(v, float) else v) for k, v in res["mae_" + g].items()})
