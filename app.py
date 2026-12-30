"""Local web interface for the trained NLP study."""
import json
from statistics import mean

import joblib
from flask import Flask, render_template, request, redirect, url_for
from nlp_model import ROOT, LABELS, analyze, load_rows, train
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

def public_source_data():
    """Use study IDs in the interface; retain source IDs only in local files."""
    data = json.loads((ROOT / "source_results.json").read_text(encoding="utf-8"))
    caption_number = 0
    for row in data["rows"]:
        if row["source"] == "Humor Lab":
            caption_number += 1
            row["reference"] = f"Humor Lab caption HL-{caption_number:02}"
    return data

if not (ROOT / "model.joblib").exists() or not (ROOT / "results.json").exists():
    train()
model = joblib.load(ROOT / "model.joblib")
results = json.loads((ROOT / "results.json").read_text(encoding="utf-8"))

@app.route("/analyzer", methods=["GET", "POST"])
def legacy_analyzer():
    text = request.form.get("text", "")[:4000] if request.method == "POST" else ""
    prediction = analyze(model, text) if text.strip() else None
    return render_template("analyzer.html", page="analyzer", text=text, prediction=prediction)

def study_data():
    return json.loads((ROOT / "matched_results.json").read_text(encoding="utf-8"))

@app.route("/analysis", methods=["GET", "POST"])
def analysis():
    data = public_source_data()
    rows = data["rows"]
    by_id = {r["id"]: r for r in rows}
    defaults = [next(r["id"] for r in rows if r["source"] == source)
                for source in ("Reddit", "Federalist", "Humor Lab")]
    selected = [by_id.get(request.args.get(f"p{i}"), by_id[defaults[i]]) for i in range(3)]
    corpus_vectors = TfidfVectorizer(ngram_range=(1, 2)).fit_transform([r["text"] for r in rows])
    indices = [rows.index(r) for r in selected]
    similarities = cosine_similarity(corpus_vectors[indices], corpus_vectors[indices]).tolist()
    text = request.form.get("text", "")[:4000] if request.method == "POST" else ""
    matches = []
    if text.strip():
        corpus = [r["text"] for r in data["rows"]]
        vectorizer = TfidfVectorizer(ngram_range=(1, 2))
        vectors = vectorizer.fit_transform(corpus)
        scores = cosine_similarity(vectorizer.transform([text]), vectors)[0]
        matches = [{**data["rows"][i], "score": float(scores[i])}
                   for i in scores.argsort()[::-1][:5] if scores[i] > 0]
    return render_template("research_analysis.html", page="analysis", text=text, matches=matches,
                           rows=rows, selected=selected, similarities=similarities)

@app.route("/corpus")
def corpus():
    data = public_source_data()
    style = request.args.get("style", "all")
    rows = data["rows"]
    if style in ("Reddit", "Federalist", "Humor Lab"):
        rows = [r for r in rows if r["source"] == style]
    else:
        style = "all"
    return render_template("research_corpus.html", page="corpus", rows=rows, style=style)

@app.route("/evaluation")
def research_evaluation():
    data = public_source_data()
    return render_template("source_evaluation.html", page="evaluation", data=data)

@app.route("/guide")
def measurement_guide():
    data = public_source_data()
    return render_template("measurement_guide.html", page="guide", example=data["rows"][0])

@app.route("/references")
def references():
    data = public_source_data()
    return render_template("references.html", page="references", rows=data["rows"])

@app.route("/paper")
def paper():
    return redirect(url_for("study", _anchor="research-methods"))

@app.route("/")
def study():
    data = json.loads((ROOT / "source_results.json").read_text(encoding="utf-8"))
    return render_template("source_study.html", page="study", data=data)

@app.route("/dataset")
def dataset():
    genre = request.args.get("genre", "all")
    rows = load_rows()
    caption_labels = {r["text"]: r["reference"] for r in public_source_data()["rows"]
                      if r["source"] == "Humor Lab"}
    for row in rows:
        if row["genre"] == "caption":
            row["reference"] = caption_labels.get(row["text"], "Humor Lab caption")
    if genre in LABELS:
        rows = [r for r in rows if r["genre"] == genre]
    return render_template("dataset.html", page="dataset", rows=rows, genre=genre, labels=LABELS)

@app.route("/results")
def evaluation():
    return render_template("results.html", page="results", results=results)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
