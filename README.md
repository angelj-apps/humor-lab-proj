# Campus Humor NLP Lab

A local, exploratory NLP study for Design with Gen AI. The Flask website uses a trained TF-IDF and logistic regression pipeline to distinguish discussion, satire and short captions.

## Run on Windows

Double-click **Open Campus Humor Lab.vbs** to open the website without a terminal. The launcher uses the existing Python environment and opens your browser. If that environment is missing, use the setup commands below.

From this folder, with Python 3.11 installed, run

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe nlp_model.py
.\.venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5000 in your browser. Stop the server with Ctrl+C.

The existing environment in this folder is ready to use. If it is already installed, run only the last command. The earlier standalone HTML prototype remains in `index.html` and is separate from the Python app.

## Demonstrate the project

1. On **Analyzer**, paste a short passage and select **Analyze passage**.
2. Inspect the predicted category, model scores and influential terms.
3. On **Dataset**, filter the 30 records by source category and inspect their annotations.
4. On **Evaluation**, review the held-out metrics, baseline, confusion matrix and errors.

## Reproduce

`prepare_data.py` writes the curated `dataset.csv`. Run it only when you intend to regenerate the CSV from the curated entries. Then run `nlp_model.py` to rebuild the model and evaluation. Restart the website after retraining.

The split uses seed 42, 21 training examples and 9 test examples. Feature extraction is fitted on training text only. The saved model uses the training split for consistency with the evaluation.

## Files

- `PROJECT_SPEC.md` — approved scope
- `dataset.csv` — 30 annotated records
- `prepare_data.py` — curated dataset generator
- `nlp_model.py` — training, evaluation and prediction
- `app.py`, `templates/`, `static/` — website
- `results.json` — actual held-out evaluation
- `RESEARCH_REPORT.md` — findings and limitations

## Important limits

This is classical NLP. It uses no live generative model or paid API. The categories describe source genres, and the small sample cannot establish whether a passage is funny. The discussion and satire examples are paraphrases of material supplied for the project. Caption text comes from the local teaching snapshot and lacks image context.
