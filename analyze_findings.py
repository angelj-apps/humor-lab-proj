"""Descriptive paired analysis of the saved representation study."""
import json
import re
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / "matched_results.json").read_text(encoding="utf-8"))
texts = data["texts"]
styles = ["serious", "dry", "satirical"]
lengths = {style: [len(re.findall(r"\b\w+\b", t["text"])) for t in texts if t["style"] == style]
           for style in styles}
out = {"n_scenarios": len(texts)//3,
       "word_counts": {s: {"mean": mean(v), "min": min(v), "max": max(v)} for s,v in lengths.items()},
       "comparisons": []}
for layer, rows in data["representations"].items():
    # Within-scenario contrast: proximity to serious of dry vs. satirical text.
    deltas = [r["serious_dry"] - r["serious_satirical"] for r in rows]
    out["comparisons"].append({
        "layer": int(layer), "mean_difference": mean(deltas),
        "median_difference": median(deltas), "min_difference": min(deltas),
        "max_difference": max(deltas), "positive": sum(d > 0 for d in deltas),
        "negative": sum(d < 0 for d in deltas), "ties": sum(d == 0 for d in deltas),
        "scenarios": [{"name": r["scenario"], "difference": d} for r,d in zip(rows,deltas)]
    })
(ROOT / "findings.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
print(json.dumps({k:v for k,v in out.items() if k != "comparisons"}, indent=2))
for c in out["comparisons"]:
    print(c["layer"], c["mean_difference"], c["positive"], c["negative"], c["ties"])
