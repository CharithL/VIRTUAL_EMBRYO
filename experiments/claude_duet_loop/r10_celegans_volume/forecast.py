"""Freeze R10 forecasts at 50 h from the early file alone."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, forecast, load, save  # noqa: E402

HERE = Path(__file__).resolve().parent
e = load(HERE / "lock" / "early.json")
ds = sorted(e["hours"], key=lambda k: e["hours"][k])
t = [e["hours"][d] for d in ds]
out = {}
for key, scale in (("volume", 1.0), ("volume_d6x1.331", 1.331), ("contact", 1.0)):
    src = e["volume" if key.startswith("volume") else "contact"]
    out[key] = {}
    for n in e["units"]:
        y = [src[d][n] * (scale if d == "Dataset6" else 1.0) for d in ds]
        out[key][n] = {"early": y, **{r: forecast(t, y, 50, r) for r in RULES}}
save(HERE / "lock" / "predictions.json", {"forecast_hour": 50, "input_hours": t, "units": out})
print({k: len(v) for k, v in out.items()})
