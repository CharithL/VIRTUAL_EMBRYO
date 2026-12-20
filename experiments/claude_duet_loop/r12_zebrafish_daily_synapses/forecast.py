"""Freeze R12 forecasts from lock/early.json alone."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, forecast, load, save  # noqa: E402

HERE = Path(__file__).resolve().parent
e = load(HERE / "lock" / "early.json")
out = []
for w in e["windows"]:
    t = [24.0 * (d - w["inputs"][0]) for d in w["inputs"]]
    to = 24.0 * (w["target"] - w["inputs"][0])
    out.append({"inputs": w["inputs"], "target": w["target"],
                "units": {c: {r: forecast(t, y, to, r) for r in RULES} for c, y in w["units"].items()}})
save(HERE / "lock" / "predictions.json", {"windows": out})
print([len(w["units"]) for w in out])
