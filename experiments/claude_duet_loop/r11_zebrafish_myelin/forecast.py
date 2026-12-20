"""Freeze R11 forecasts from lock/early.json alone."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, forecast, load, save  # noqa: E402

HERE = Path(__file__).resolve().parent


def m6(t, y, to):
    r1 = (y[1] - y[0]) / (t[1] - t[0])
    r2 = (y[2] - y[1]) / (t[2] - t[1])
    if r1 * r2 > 0:
        return forecast(t, y, to, "M2" if abs(r2) < abs(r1) else "M1")
    return forecast(t, y, to, "M0")


e = load(HERE / "lock" / "early.json")
out = {}
for g, cells in e["groups"].items():
    out[g] = {}
    for c, u in cells.items():
        p = {r: forecast(u["t_hours"], u["y_in"], u["t_target"], r) for r in RULES}
        p["M6"] = m6(u["t_hours"], u["y_in"], u["t_target"])
        p["M7"] = (p["M0"] + p["M1"] + p["M2"]) / 3
        out[g][c] = p
save(HERE / "lock" / "predictions.json", {"groups": out})
print({g: len(v) for g, v in out.items()})
