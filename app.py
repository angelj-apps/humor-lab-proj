"""Flask interface for the Columbia Language and Humor Study."""
import json
from pathlib import Path

from flask import Flask, render_template, request, redirect, url_for
from lexical import TfidfSpace, cosine

ROOT = Path(__file__).resolve().parent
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

@app.route("/analyzer", methods=["GET", "POST"])
def legacy_analyzer():
    return redirect(url_for("analysis"), code=307 if request.method == "POST" else 302)

@app.route("/analysis", methods=["GET", "POST"])
def analysis():
    data = public_source_data()
    rows = data["rows"]
    by_id = {r["id"]: r for r in rows}
    defaults = [next(r["id"] for r in rows if r["source"] == source)
                for source in ("Reddit", "Federalist", "Humor Lab")]
    selected = [by_id.get(request.args.get(f"p{i}"), by_id[defaults[i]]) for i in range(3)]
    space = TfidfSpace([r["text"] for r in rows])
    indices = [rows.index(r) for r in selected]
    similarities = [[cosine(space.vectors[i], space.vectors[j]) for j in indices] for i in indices]
    text = request.form.get("text", "")[:4000] if request.method == "POST" else ""
    matches = []
    if text.strip():
        vector = space.transform(text)
        scores = [cosine(vector, v) for v in space.vectors]
        indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:5]
        matches = [{**data["rows"][i], "score": scores[i]}
                   for i in indices if scores[i] > 0]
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
    return redirect(url_for("corpus"))

@app.route("/results")
def evaluation():
    return redirect(url_for("research_evaluation"))

@app.route("/favicon.ico")
def favicon():
    return app.send_static_file("favicon.svg")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
