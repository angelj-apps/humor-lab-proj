"""Run the matched-style representation study on locally cached Qwen weights."""
import json
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from representations import MODEL_ID, load_encoder, extract_layers

ROOT = Path(__file__).resolve().parent
STYLES = ["serious", "dry", "satirical"]
PAIRS = [(0, 1), (0, 2), (1, 2)]

# Original matched passages inspired by the supplied campus topics.
SCENARIOS = [
    ("Campus seating", "I cannot find a comfortable seat in the library.",
     "My library research now focuses on locating a chair with padding.",
     "The university has commissioned a committee to study the feasibility of cushions."),
    ("Registration", "The registration system does not recognize my prerequisite.",
     "Apparently my prerequisite needs its own prerequisite.",
     "The registrar is pleased to announce a new prerequisite for checking prerequisites."),
    ("Finals travel", "My final exam ends just before my holiday flight.",
     "My exam and my flight are competing for the same afternoon.",
     "The university has extended finals to offer students an immersive holiday experience."),
    ("Film crew", "A film crew redirected me on my way to class.",
     "I went to class and accidentally became a background actor.",
     "The university has added mandatory pedestrian detours to its film curriculum."),
    ("Shared gym", "A private class reserved the gym room I wanted to use.",
     "Today's workout was waiting outside the workout room.",
     "The gym announces expanded access to viewing the weight room through its doors."),
    ("Club choice", "I have time to join only one campus club.",
     "I need to update my résumé before joining the professional gaming club.",
     "The new leisure society requires three references and an internship."),
    ("Academic advising", "A student built a tool to help with course advising.",
     "My backup plan for getting advising help is to become an engineer.",
     "The advising office is delighted to introduce an automated message directing students to advising."),
    ("Graduation dinner", "The graduation dinner invitation does not list a time.",
     "Graduation is confirmed. Time is still under review.",
     "The university invites graduates to a ceremony at a time to be determined after graduation."),
    ("Campus wifi", "The campus Wi-Fi failed during a video discussion.",
     "The Wi-Fi chose my answer as its moment to retire.",
     "Campus IT celebrates connectivity by scheduling a pause whenever students speak."),
    ("Dining hall", "The dining hall closed before I arrived for dinner.",
     "I made it to dinner just in time to see the lights turn off.",
     "The dining office announces an exciting new meal option consisting entirely of a closed door."),
]


def texts_and_metadata():
    return ([text for row in SCENARIOS for text in row[1:]],
            [{"scenario": row[0], "style": style}
             for row in SCENARIOS for style in STYLES])


def pair_summary(vectors):
    vectors = vectors.reshape(len(SCENARIOS), len(STYLES), -1)
    return [
        {"scenario": row[0],
         **{f"{STYLES[a]}_{STYLES[b]}": float(cosine_similarity(
             vectors[i, a][None, :], vectors[i, b][None, :])[0, 0])
            for a, b in PAIRS}}
        for i, row in enumerate(SCENARIOS)
    ]


def main():
    texts, metadata = texts_and_metadata()
    model, tokenizer, device = load_encoder()
    last = model.config.num_hidden_layers
    layers = sorted({0, last // 2, last})
    reps = extract_layers(model, tokenizer, device, texts, layers)
    lexical = TfidfVectorizer(ngram_range=(1, 2)).fit_transform(texts).toarray()
    result = {
        "model": MODEL_ID, "device": str(device), "pooling": "mean_non_padding",
        "layers": layers, "texts": [{**m, "text": t} for m, t in zip(metadata, texts)],
        "tfidf": pair_summary(lexical),
        "representations": {str(layer): pair_summary(reps[layer]) for layer in layers},
    }
    (ROOT / "matched_results.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    print("Saved matched_results.json", flush=True)


if __name__ == "__main__":
    main()
