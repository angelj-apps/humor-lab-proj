# Matched study notes

## Observed results

The saved run used Qwen3-1.7B on CUDA. The table contains mean cosine similarities across ten matched scenarios.

| Representation | Serious / dry | Serious / satire | Dry / satire |
|---|---:|---:|---:|
| TF-IDF | 0.1066 | 0.0703 | 0.0369 |
| Qwen layer 0 | 0.5467 | 0.4972 | 0.4302 |
| Qwen layer 14 | 0.9986 | 0.9981 | 0.9979 |
| Qwen layer 28 | 0.9621 | 0.9548 | 0.9473 |

The serious/dry pair had the highest mean similarity at each measured layer. The middle-layer values were very close to one for all pairs. This makes their differences difficult to interpret. Shared directions in hidden-state space can produce high cosine scores.

The lexical and hidden-state spaces have different geometries. Their absolute cosine values are not directly comparable. The lexical baseline provides context for word overlap.

## Construction

The researcher's selection focused on recent Columbia material across r/Columbia, the Columbia Federalist and Humor Lab captions, with an intended six-month window. Dates were not independently verified for every record. The supplied Reddit text included a post marked seven months old, so the window should be treated as approximate.

The selected Reddit posts often seek practical advice or share experiences. Federalist pieces provide intentional satire. Captions provide a compact form that may depend on images. These observations motivate the comparison without making claims about other subreddits.

The passages in `matched_study.py` are original experimental rewrites inspired by the supplied campus discussions, Federalist pieces and public teaching captions. Registration, seating, finals, film crews, gym access, clubs, advising and graduation derive from discussion themes. Wi-Fi and dining draw on caption themes. These are authored examples and have not been independently rated for humor.

## Limitations

Ten scenarios are a convenience sample. Wording, length and punctuation vary across versions. Some satirical passages introduce details absent from the serious version. The layer comparisons cannot isolate humor from these differences. No statistical significance or generalization is claimed.

## Reproduction

Run `matched_study.py` with Python from the existing NLP final project's environment. It requires PyTorch, Transformers, NumPy, scikit-learn and locally cached Qwen3-1.7B weights. The script writes only `matched_results.json` in this project. Restart the Flask app to display newly saved results.
