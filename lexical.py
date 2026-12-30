"""TF-IDF cosine comparison, matching the study's sklearn defaults."""
import math
import re
from collections import Counter

def terms(text):
    words = re.findall(r"\b\w\w+\b", text.lower())
    return Counter(words + [a + " " + b for a, b in zip(words, words[1:])])

class TfidfSpace:
    def __init__(self, corpus):
        counts = [terms(text) for text in corpus]
        frequencies = Counter(term for row in counts for term in row)
        self.idf = {term: math.log((1 + len(counts)) / (1 + n)) + 1
                    for term, n in frequencies.items()}
        self.vectors = [self.transform_counts(row) for row in counts]

    def transform_counts(self, counts):
        values = {term: count * self.idf[term] for term, count in counts.items()
                  if term in self.idf}
        norm = math.sqrt(sum(v*v for v in values.values()))
        return {term: value/norm for term, value in values.items()} if norm else {}

    def transform(self, text):
        return self.transform_counts(terms(text))

def cosine(left, right):
    return sum(value * right.get(term, 0) for term, value in left.items())
