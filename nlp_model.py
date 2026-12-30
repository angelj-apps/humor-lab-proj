"""Reproducible genre classification for the Campus Humor NLP Lab."""
import csv
import json
from pathlib import Path

import joblib
import numpy as np
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parent
LABELS = ["discussion", "satire", "caption"]
SEED = 42

def load_rows():
    with (ROOT / "dataset.csv").open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))

def train():
    rows = load_rows()
    train_rows, test_rows = train_test_split(
        rows, test_size=0.3, random_state=SEED,
        stratify=[r["genre"] for r in rows])
    x_train = [r["text"] for r in train_rows]
    y_train = [r["genre"] for r in train_rows]
    x_test = [r["text"] for r in test_rows]
    y_test = [r["genre"] for r in test_rows]
    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)),
        ("classifier", LogisticRegression(max_iter=1000, random_state=SEED)),
    ])
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(np.zeros((len(y_train), 1)), y_train)
    baseline_predictions = baseline.predict(np.zeros((len(y_test), 1)))
    report = classification_report(y_test, predictions, labels=LABELS,
                                   output_dict=True, zero_division=0)
    terms = model.named_steps["tfidf"].get_feature_names_out()
    classifier = model.named_steps["classifier"]
    influential = {}
    for label, weights in zip(classifier.classes_, classifier.coef_):
        influential[label] = [str(terms[i]) for i in np.argsort(weights)[-8:][::-1]]
    results = {
        "seed": SEED, "labels": LABELS, "train_count": len(train_rows),
        "test_count": len(test_rows),
        "train_ids": [r["id"] for r in train_rows],
        "test_ids": [r["id"] for r in test_rows],
        "accuracy": float(accuracy_score(y_test, predictions)),
        "baseline_accuracy": float(accuracy_score(y_test, baseline_predictions)),
        "baseline_label": str(baseline_predictions[0]),
        "report": report,
        "matrix": confusion_matrix(y_test, predictions, labels=LABELS).tolist(),
        "influential": influential,
        "cases": [{"id": r["id"], "text": r["text"], "actual": r["genre"],
                   "predicted": str(p), "correct": r["genre"] == p}
                  for r, p in zip(test_rows, predictions)],
    }
    joblib.dump(model, ROOT / "model.joblib")
    (ROOT / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps({k: results[k] for k in ("train_count", "test_count", "accuracy", "baseline_accuracy")}, indent=2))

def analyze(model, text):
    vectorizer = model.named_steps["tfidf"]
    classifier = model.named_steps["classifier"]
    features = vectorizer.transform([text])
    probabilities = model.predict_proba([text])[0]
    order = np.argsort(probabilities)[::-1]
    best = int(order[0])
    runner = int(order[1])
    names = vectorizer.get_feature_names_out()
    # Explain the predicted class relative to the next most likely class.
    contributions = features.toarray()[0] * (classifier.coef_[best] - classifier.coef_[runner])
    positive = [int(i) for i in np.argsort(contributions)[::-1] if contributions[i] > 0][:8]
    return {
        "label": str(classifier.classes_[best]),
        "runner": str(classifier.classes_[runner]),
        "scores": [{"label": str(classifier.classes_[i]), "value": round(float(probabilities[i]) * 100, 1)}
                   for i in order],
        "terms": [str(names[i]) for i in positive],
        "known_terms": int(features.nnz),
    }

if __name__ == "__main__":
    train()
