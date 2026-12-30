"""Measure original excerpts using descriptive features and a frozen sentiment probe."""
import json
import re
from collections import Counter
from pathlib import Path
from statistics import mean

import numpy as np
from representations import load_encoder
from source_corpus import load_corpus

ROOT = Path(__file__).resolve().parent
PRONOUNS = {"i", "me", "my", "we", "us", "our", "you", "your", "he", "she", "they", "their"}

def features(text):
    words = re.findall(r"\b[\w]+\b", text.lower())
    n = max(len(words), 1)
    return {"words": len(words), "unique_words": len(set(words)),
            "type_token_ratio": len(set(words)) / n,
            "questions_per_100_words": text.count("?") * 100 / n,
            "exclamations_per_100_words": text.count("!") * 100 / n,
            "pronouns_per_100_words": sum(w in PRONOUNS for w in words) * 100 / n,
            "question_marks": text.count("?"), "exclamation_marks": text.count("!")}

def main():
    import torch
    rows = load_corpus()
    probe = json.loads((ROOT / "sentiment_probe_layer13.json").read_text(encoding="utf-8"))
    coef = np.asarray(probe["coef"])
    center = np.asarray(probe["scaler_mean"])
    scale = np.asarray(probe["scaler_scale"])
    model, tokenizer, device = load_encoder()
    with torch.inference_mode():
        for row in rows:
            batch = tokenizer(row["text"], return_tensors="pt", truncation=True,
                              max_length=256).to(device)
            hidden = model(**batch, output_hidden_states=True, use_cache=False).hidden_states[13]
            vector = hidden[0, -1].float().cpu().numpy()
            logit = float(np.dot((vector - center) / scale, coef) + probe["intercept"])
            row["positive_score"] = float(1 / (1 + np.exp(-np.clip(logit, -60, 60))))
            row["features"] = features(row["text"])
    summary = []
    for source in ("Reddit", "Federalist", "Humor Lab"):
        group = [r for r in rows if r["source"] == source]
        summary.append({"source": source, "count": len(group),
                        "mean_positive_score": mean(r["positive_score"] for r in group),
                        "means": {key: mean(r["features"][key] for r in group)
                                  for key in group[0]["features"]}})
    output = {"model": "Qwen/Qwen3-1.7B", "probe": "TweetEval sentiment, layer 13",
              "pooling": "final non-padding token", "device": str(device),
              "rows": rows, "summary": summary}
    (ROOT / "source_results.json").write_text(json.dumps(output, indent=2, ensure_ascii=False), encoding="utf-8")
    print("Saved source_results.json", flush=True)

if __name__ == "__main__":
    main()
