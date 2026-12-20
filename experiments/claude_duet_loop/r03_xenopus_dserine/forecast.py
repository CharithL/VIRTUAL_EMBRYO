"""Freeze R03 forecasts at 72 h from the early file alone."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, forecast, load, save  # noqa: E402

HERE = Path(__file__).resolve().parent
e = load(HERE / "lock" / "early.json")
out = {}
for u, d in e["units"].items():
    out[u] = {k: {"early": y, **{r: forecast(e["hours"], y, 72, r) for r in RULES}} for k, y in d.items()}
save(HERE / "lock" / "predictions.json", {"forecast_hour": 72, "input_hours": e["hours"], "units": out})
print(len(out))
