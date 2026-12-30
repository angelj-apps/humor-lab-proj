# Columbia Language and Humor Study

## Goal

Describe linguistic differences across selected r/Columbia discussions, Columbia Federalist satire and Humor Lab captions. Use original excerpts and public teaching captions.

## Research question

How do observable language features and pretrained sentiment representations vary across these three communication settings?

## Materials

Ten Reddit excerpts, ten Federalist excerpts and ten public captions. The sample is hand-selected, with recent Columbia material as the intended focus. Dates are not independently verified for every record. Excerpts are not complete articles or threads.

## Method

1. Record source references and original excerpt text in `source_corpus.py`.
2. Measure word count, punctuation and pronoun frequency. Report rates per 100 words within records.
3. Apply the existing TweetEval sentiment probe from the NLP final to Qwen3 layer 13 final-token representations. Layer 13 was selected by validation F1 in the earlier project. The probe estimates sentiment, not humor.
4. Compare source-level descriptive summaries. Use TF-IDF similarity for interactive lexical comparison.
5. Inspect individual records and discuss length, selection, source conventions and missing image context.

## Limits

Thirty selected records cannot establish population-level differences or validate humor detection. Short captions have unstable normalized rates. The probe may behave differently across genres. No classifier is trained on these 30 records.

## Deliverables

The local website presents the source corpus, lexical analysis and measured comparisons. `source_analysis.py` reproduces the model measurements using the locally cached Qwen model and copied sentiment probe. Earlier experiments remain in the folder as archived work.
