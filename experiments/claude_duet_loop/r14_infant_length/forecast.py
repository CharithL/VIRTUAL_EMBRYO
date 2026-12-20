"""Freeze R14 forecasts from lock/early.json alone. t in years."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import load, save  # noqa: E402

HERE = Path(__file__).resolve().parent
e = load(HERE / "lock" / "early.json")
BASIS = {"M1": lambda t: t, "M2": lambda t: 1 - 2.0 ** (-t), "M2q": lambda t: 1 - 2.0 ** (-t / 0.25)}


def ols(t, y, to, f):
    t0 = t[0]
    X = np.column_stack([np.ones(3), f(np.asarray(t, float) - t0)])
    c, *_ = np.linalg.lstsq(X, np.asarray(y, float), rcond=None)
    return max(0.0, float(c[0] + c[1] * f(np.asarray([to - t0], float))[0]))


def m9(t, y, to):
    v1 = (y[1] - y[0]) / (t[1] - t[0])
    v2 = (y[2] - y[1]) / (t[2] - t[1])
    r = 0.0 if v1 <= 0 else min(1.0, max(0.0, v2 / v1))
    return max(0.0, y[2] + r * v2 * (to - t[2]))


out = {}
for name, w in e["windows"].items():
    out[name] = {}
    for c, u in w["units"].items():
        t, y, to = u["t"], u["y"], u["t_target"]
        p = {"M0": y[2], **{k: ols(t, y, to, f) for k, f in BASIS.items()}, "M9": m9(t, y, to)}
        out[name][c] = p
save(HERE / "lock" / "predictions.json", {"windows": out})
print({k: len(v) for k, v in out.items()})
