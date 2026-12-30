# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

The primary audience is the course instructor and Humor Lab readers reviewing the independent study. They need to understand the research question, inspect the source material and verify how the measurements were produced.

## Product Purpose

Present a reproducible exploratory comparison of language across r/Columbia, the Columbia Federalist and Humor Lab captions. A successful visit lets a reader understand the rationale, inspect examples, interpret scores and recognize the study's limitations.

## Positioning

The site combines a concise research overview with an interactive source corpus and passage comparison. It exposes the evidence behind the descriptive analysis.

## Operating Context

The site runs locally as a Flask application. Readers move between Study Overview, Text Analysis, Research Corpus, Study Evaluation, Measurement Guide and References.

## Capabilities and Constraints

- The corpus contains ten selected records per source.
- The analysis measures surface language features, TF-IDF similarity and scores from a previously trained Qwen sentiment probe.
- Sentiment scores are not humor ratings. The study makes exploratory claims about the selected texts.
- The website must preserve source provenance and distinguish original excerpts from earlier experimental rewrites.
- The user requested concise, non-repetitive research content and no middle-dot separators.
- Public deployment is not part of the confirmed scope.

## Evidence on Hand

- `source_corpus.py` and `dataset.csv` identify the selected source texts.
- `source_analysis.py`, `sentiment_probe_layer13.json` and `source_results.json` document the transferred probe and saved measurements.
- `PROJECT_SPEC.md` and `RESEARCH_REPORT.md` describe the study.
- References include the source records, Qwen, TweetEval and scikit-learn.

## Product Principles

1. Keep the research rationale and methods in Study Overview.
2. Give each section a distinct job and link to definitions instead of repeating them.
3. Make measurements traceable to actual records.
4. State uncertainty and limitations where readers interpret results.
5. Provide useful preselected comparisons before asking readers to enter text.

## Accessibility & Inclusion

Use readable text, semantic headings, labeled form controls, keyboard-operable navigation and responsive layouts. Explain numerical scores in plain language.
