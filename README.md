# Columbia Language and Humor Study

An exploratory NLP study comparing language across r/Columbia discussions, Columbia Federalist satire and Humor Lab captions.

The project examines 30 selected excerpts using linguistic features, TF-IDF similarity and a transferred sentiment probe. It does not train or validate a humor detector.

## Explore the website

The local Flask app includes Study Overview, Text Analysis, Research Corpus, Study Evaluation, Measurement Guide and References.

### Windows setup

With Python 3.11 installed, run from this folder

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000). Stop the server with Ctrl+C.

After setup, double-click `Open Campus Humor Lab.vbs` to launch without a terminal. The launcher requires the local `.venv` environment.

## Deploy on Vercel

Import this repository as a Vercel project. Select **Flask** as the framework preset and use the repository root as the Root Directory. Leave the Build Command and Output Directory at their defaults. Remove any previous custom build or output settings.

The entrypoint is `app.py` with its Flask `app` object. Python 3.12 is specified in `.python-version`. The deployed app reads the committed `source_results.json`; it does not train models, write files at startup or require GPU packages.

See [Vercel's Flask deployment guide](https://vercel.com/docs/frameworks/backend/flask). If a deployment still returns 500, open the deployment's **Runtime Logs** and check the Python traceback.

## Research materials

- [Project specification](PROJECT_SPEC.md)
- [Research report](RESEARCH_REPORT.md)
- [Source excerpts and references](source_corpus.py)
- [Saved measurements](source_results.json)
- [Analysis script](source_analysis.py)
- [Model extraction code](representations.py)
- [Saved sentiment probe](sentiment_probe_layer13.json)

The website uses saved Qwen measurements. The interface does not require a GPU or a live model download.

## Reproduce the measurements

To regenerate model scores, install `requirements-analysis.txt` in a separate Python environment and use locally cached Qwen3-1.7B weights. Run `source_analysis.py` from this folder. It writes `source_results.json`. Restart the website to view updated results.

The sentiment probe is a separate saved linear classifier using Qwen layer-13 representations. TweetEval supplies the sentiment benchmark. Its paper does not supply these probe weights.

## Limitations

The sample is small and hand-selected. Excerpts differ in length, topic and context. Captions may depend on images. Sentiment scores have not been validated against human labels for these texts and do not measure humor. Caption IDs have been replaced with study labels in the project files. Exact caption wording may still be searchable.
