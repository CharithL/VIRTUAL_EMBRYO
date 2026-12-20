"""Score R02 after the lock was verified on GitHub (commit 8873ef1)."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, load, paired_boot, save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1])
subprocess.run(["sha256sum", "-c", "SHA256SUMS"], cwd=HERE / "lock", check=True)
src = load(HERE / "lock" / "source.json")
for rel, h in src["sha256"].items():
    if sha(SRC / rel) != h:
        raise ValueError("Hash changed: " + rel)
pred = load(HERE / "lock" / "predictions.json")["units"]
adult = {d: json.loads((SRC / "data/skeletons" / (d + "_skeletons.json")).read_text())
         for d in ("Dataset7", "Dataset8")}


def val(d, n, key):
    s = adult[d][n]
    return s["length"] if key == "length" else len(s["ends"])


def cluster(n, names):
    if n[-1] in "LR" and (n[:-1] + ("R" if n[-1] == "L" else "L")) in names:
        return n[:-1]
    return n


units = sorted(pred["length"])
names = set(units)
out, rows = {}, []
for key in ("length", "ends"):
    for tgt, f in (("Dataset8", lambda n, k: val("Dataset8", n, k)),
                   ("Dataset7", lambda n, k: val("Dataset7", n, k)),
                   ("mean78", lambda n, k: (val("Dataset7", n, k) + val("Dataset8", n, k)) / 2)):
        actual = np.array([f(n, key) for n in units], float)
        err = {r: np.abs(np.array([pred[key][n][r] for n in units]) - actual) for r in RULES}
        out[key + "_" + tgt] = {"by_unit": paired_boot(err, units, 20261221),
                                "by_lr_pair": paired_boot(err, [cluster(n, names) for n in units], 20261221)}
        if key == "length" and tgt == "Dataset8":
            rows = [(n, actual[i], *[pred[key][n][r] for r in RULES]) for i, n in enumerate(units)]
            bias = {r: float(np.mean(np.array([pred[key][n][r] for n in units]) - actual)) for r in RULES}
            out["length_Dataset8"]["mean_actual"] = float(actual.mean())
            out["length_Dataset8"]["mean_signed_error"] = bias
save(HERE / "results" / "scores.json", out)
with (HERE / "results" / "observations.csv").open("x") as fh:
    fh.write("cell,actual_length_Dataset8,M0,M1,M2\n")
    for r in rows:
        fh.write("%s,%.3f,%.3f,%.3f,%.3f\n" % r)
for k, v in out.items():
    for kk in ("by_unit", "by_lr_pair"):
        vv = v[kk]
        print(k, kk, vv["units"], {r: round(x, 2) for r, x in vv["mae"].items()},
              "M2-M0", round(vv["M2_minus_M0"]["lo"], 2), round(vv["M2_minus_M0"]["hi"], 2),
              "M2-M1", round(vv["M2_minus_M1"]["lo"], 2), round(vv["M2_minus_M1"]["hi"], 2),
              "PASS" if vv["pass"] else "no")
print("bias", out["length_Dataset8"]["mean_signed_error"], "mean", out["length_Dataset8"]["mean_actual"])
