"""Freeze R13 forecasts (M9 new; M0, M1, M2 with half-life one spacing) from lock/early.json."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import load, save  # noqa: E402

HERE = Path(__file__).resolve().parent
e = load(HERE / "lock" / "early.json")
K = e["k"]


def ols(t, y, to, f):
    X = np.column_stack([np.ones(3), f(np.asarray(t, float))])
    c, *_ = np.linalg.lstsq(X, np.asarray(y, float), rcond=None)
    return max(0.0, float(c[0] + c[1] * f(np.asarray([to], float))[0]))


def m9(y):
    d1, d2 = y[1] - y[0], y[2] - y[1]
    r = 0.0 if d1 <= 0 else min(1.0, max(0.0, d2 / d1))
    return max(0.0, y[2] + r * d2), r


out = {}
for st, w in e["windows"].items():
    t = [0.0, K, 2.0 * K]
    to = 3.0 * K
    out[st] = {}
    for f, y in w["units"].items():
        p9, r = m9(y)
        out[st][f] = {"M0": max(0.0, y[2]), "M1": ols(t, y, to, lambda x: x / K),
                      "M2": ols(t, y, to, lambda x: 1 - 2.0 ** (-x / K)), "M9": p9, "r": r}
save(HERE / "lock" / "predictions.json", {"windows": out})
print({k: len(v) for k, v in out.items()})
