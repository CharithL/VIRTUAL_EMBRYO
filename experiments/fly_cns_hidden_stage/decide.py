"""Mechanical reading of the decision rules in PROTOCOL.md, section 4. Frozen before any real score existed.

  python decide.py SUMMARY.json OUT.json
"""
import json
import sys
from pathlib import Path

PRIMARY = ("M1", "M0", "M0_medoid")
SECONDARY = {"M3": ("M2", "M2_depth", "M3_shuffle"), "M4": ("M3", "M4_null_neighbors", "M4_shuffle"), "M5": ("M2", "M0", "M1")}


def one(c):
    lo, hi = c["bootstrap95_um"]
    return {"delta_um": c["delta_um"], "reduction_pct": c["reduction_pct"], "wins": c["wins"], "losses": c["losses"],
            "meets_10_pct": c["reduction_pct"] is not None and c["reduction_pct"] >= 10,
            "meets_6_wins": c["wins"] >= 6,
            "interval_spans_zero": lo <= 0 <= hi,
            "a_left_out_target_reverses_it": any(v >= 0 for v in c["loo_delta_um"]) if c["delta_um"] < 0 else None,
            "better_in_every_seed": all(v < 0 for v in c["seed_deltas_um"])}


def decide(summary):
    con = summary["contrasts"]
    first = {b: one(con["M2 vs " + b]) for b in PRIMARY}
    out = {"rule": "Prioritize replication only if M2 has at least 10% lower mean error and at least 6 of 9 wins against each "
                   "of M1, M0 and M0_medoid. Fragile if any interval spans zero or any left-out target reverses a benefit.",
           "primary": {"against": first,
                       "prioritize_replication": all(v["meets_10_pct"] and v["meets_6_wins"] for v in first.values()),
                       "fragile": any(v["interval_spans_zero"] or v["a_left_out_target_reverses_it"] for v in first.values())},
           "secondary": {}}
    for m, controls in SECONDARY.items():
        if any(f"{m} vs {c}" not in con for c in controls):
            out["secondary"][m] = {"status": "BLOCKED"}
            continue
        rows = {c: one(con[f"{m} vs {c}"]) for c in controls}
        out["secondary"][m] = {"status": "scored", "against": rows,
                               "interesting": all(v["delta_um"] < 0 and v["better_in_every_seed"] for v in rows.values())}
    return out


if __name__ == "__main__":
    result = decide(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    with Path(sys.argv[2]).open("x", encoding="utf-8") as f:
        json.dump(result, f, indent=2, sort_keys=True)
        f.write("\n")
    print("prioritize replication:", result["primary"]["prioritize_replication"], "| fragile:", result["primary"]["fragile"])
