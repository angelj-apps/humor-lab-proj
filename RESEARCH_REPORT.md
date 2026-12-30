# Columbia Language and Humor Study

## Abstract

This exploratory study compares 30 selected texts from r/Columbia, the Columbia Federalist and the Humor Lab teaching snapshot. It describes surface linguistic features, lexical similarity and scores from a transferred sentiment probe. It does not evaluate humor detection.

## Aim

Investigate how language varies across student discussion, intentional campus satire and short humor captions.

The three settings offer different relationships to humor. Reddit posts may use lighthearted language while seeking genuine advice. Federalist pieces deliberately use parody and exaggeration. Humor Lab captions use compressed phrasing that may depend on an image. Comparing observable language features provides a starting point for examining the linguistic context of humor.

## Research questions

1. How do word counts, punctuation and pronoun rates vary in the selected material?
2. What scores does a pretrained sentiment probe assign to these excerpts?
3. Which excerpts share weighted vocabulary?

## Materials

Ten excerpts per source were selected by hand. The intended recent-campus window was approximately six months. Publication dates were not independently verified for every record. Excerpts omit surrounding context, and captions may depend on images.

## Methodology

The study counts words and punctuation and measures pronouns using a fixed list. Counts are normalized per 100 words within each record and averaged by source. TF-IDF unigram and bigram vectors support lexical cosine comparisons.

Qwen3-1.7B supplies the final token's layer-13 representation. A pretrained scaler and logistic regression probe produce a positive-sentiment score. Layer 13 was selected using validation F1 on TweetEval. No model was trained on the 30 excerpts.

## Findings

| Source | n | Mean words | Mean positive score |
|---|---:|---:|---:|
| Reddit | 10 | 23.8 | 0.380 |
| Federalist | 10 | 27.7 | 0.364 |
| Humor Lab | 10 | 11.3 | 0.195 |

The selected captions are shorter on average. The transferred probe assigns a lower mean positive score to captions in this sample. The scores have not been validated against human sentiment judgments for these sources.

## Limitations

The sample is small and hand-selected. Source conventions, topic, length and excerpt selection may explain differences. Normalization does not remove these confounds. Rates are unstable for short texts. Sentiment is distinct from humor, and irony may reverse literal sentiment.

## Conclusion

The study provides a reproducible way to inspect language across three Columbia-related settings. Broader claims would require independent sampling and human annotation of humor and sentiment.

## References

- Barbieri et al. (2020). [TweetEval](https://aclanthology.org/2020.findings-emnlp.148/).
- [Qwen3 Technical Report](https://arxiv.org/abs/2505.09388).
- [scikit-learn TF-IDF documentation](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html).
- Primary source records and local probe provenance are listed on the website's References page.

## Reproducibility

See `source_corpus.py`, `source_analysis.py`, `sentiment_probe_layer13.json` and `source_results.json` in this folder.
