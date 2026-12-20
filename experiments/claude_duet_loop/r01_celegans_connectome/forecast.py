"""Freeze forecasts at 50 h from the early file alone."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, forecast, load, save  # noqa: E402

HERE = Path(__file__).resolve().parent
e = load(HERE / "lock" / "early.json")
names = sorted(e["hours"], key=lambda k: e["hours"][k])
t = [e["hours"][n] for n in names]
out = {}
for level, key in (("cells", "column_totals"), ("pairs", "pairs")):
    units = sorted(set().union(*[e["data"][n][key] for n in names]))
    preds = {}
    for u in units:
        y = [e["data"][n][key].get(u, 0) for n in names]
        if max(y) == 0:
            continue
        preds[u] = {"early": y, **{r: forecast(t, y, 50, r) for r in RULES}}
    out[level] = preds
save(HERE / "lock" / "predictions.json", {"forecast_hour": 50, "input_hours": t, "units": out})
print({k: len(v) for k, v in out.items()})
