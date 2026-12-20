"""Freeze R04 forecasts at 50 h from the early file alone."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, forecast, load, save  # noqa: E402

HERE = Path(__file__).resolve().parent
e = load(HERE / "lock" / "early.json")
ds = sorted(e["hours"], key=lambda k: e["hours"][k])
t = [e["hours"][d] for d in ds]
out = {n: {"early": [e["data"][d][n] for d in ds]} for n in e["units"]}
for n in out:
    out[n].update({r: forecast(t, out[n]["early"], 50, r) for r in RULES})
save(HERE / "lock" / "predictions.json", {"forecast_hour": 50, "input_hours": t, "units": out})
print(len(out))
