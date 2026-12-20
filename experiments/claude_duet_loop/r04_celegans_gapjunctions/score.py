"""Score R04 after the lock was verified on GitHub (commit e1917f3)."""
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, load, paired_boot, save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1])
subprocess.run(["sha256sum", "-c", "SHA256SUMS"], cwd=HERE / "lock", check=True)
for rel, h in load(HERE / "lock" / "source.json")["sha256"].items():
    if sha(SRC / rel) != h:
        raise ValueError("Hash changed: " + rel)
pred = load(HERE / "lock" / "predictions.json")["units"]


def totals(d):
    c = Counter()
    for g in json.loads((SRC / "data/synapses" / (d + "_gapjunctions.json")).read_text()):
        for n in {g["n1"], g["n2"]}:
            c[n] += 1
    return c


adult = {d: totals(d) for d in ("Dataset7", "Dataset8")}
units = sorted(pred)
names = set(units)


def cluster(n):
    if n[-1] in "LR" and (n[:-1] + ("R" if n[-1] == "L" else "L")) in names:
        return n[:-1]
    return n


out = {}
for tgt, f in (("Dataset8", lambda n: adult["Dataset8"][n]), ("Dataset7", lambda n: adult["Dataset7"][n]),
               ("mean78", lambda n: (adult["Dataset7"][n] + adult["Dataset8"][n]) / 2)):
    actual = np.array([f(n) for n in units], float)
    err = {r: np.abs(np.array([pred[n][r] for n in units]) - actual) for r in RULES}
    out[tgt] = {"by_unit": paired_boot(err, units, 20261223),
                "by_lr_pair": paired_boot(err, [cluster(n) for n in units], 20261223),
                "mean_actual": float(actual.mean()),
                "mean_signed_error": {r: float(np.mean(np.array([pred[n][r] for n in units]) - actual)) for r in RULES}}
    if tgt == "Dataset8":
        with (HERE / "results" / "observations.csv").open("x") as fh:
            fh.write("cell,actual_Dataset8,M0,M1,M2\n")
            for i, n in enumerate(units):
                fh.write("%s,%g,%.4f,%.4f,%.4f\n" % (n, actual[i], pred[n]["M0"], pred[n]["M1"], pred[n]["M2"]))
save(HERE / "results" / "scores.json", out)
for k, v in out.items():
    for kk in ("by_unit", "by_lr_pair"):
        vv = v[kk]
        print(k, kk, vv["units"], {r: round(x, 3) for r, x in vv["mae"].items()},
              "M2-M0", round(vv["M2_minus_M0"]["lo"], 3), round(vv["M2_minus_M0"]["hi"], 3),
              "M2-M1", round(vv["M2_minus_M1"]["lo"], 3), round(vv["M2_minus_M1"]["hi"], 3),
              "PASS" if vv["pass"] else "no")
    print("  mean", round(v["mean_actual"], 2), "bias", {r: round(x, 2) for r, x in v["mean_signed_error"].items()})
