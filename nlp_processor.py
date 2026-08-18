"""
nlp_processor.py

Lightweight NLP module: turns free-text symptom descriptions into a set of
matched symptom keywords from the knowledge base.

This mirrors Section 5.2, Component 2 of the report (tokenization ->
stopword removal -> keyword extraction -> symptom mapping), implemented
with plain Python string matching rather than NLTK/spaCy, so the whole
project runs with zero external dependencies. Swapping in real NLTK/spaCy
pipelines later is a drop-in replacement for `extract_symptoms()`.
"""

import re
from knowledge_base import ALL_SYMPTOM_KEYWORDS

# Small stopword list (the report explicitly calls out "the, is, a" as an
# example — this extends that idea slightly without pulling in NLTK's corpus)
STOPWORDS = {
    "i", "im", "i'm", "a", "an", "the", "is", "am", "are", "was", "were",
    "have", "has", "had", "and", "or", "but", "my", "me", "of", "to", "in",
    "on", "at", "it", "feel", "feeling", "feels", "since", "for", "with",
    "very", "really", "little", "bit", "also", "some", "been",
}


def tokenize(text: str) -> list[str]:
    """Lowercase and split into word tokens, stripping punctuation."""
    text = text.lower()
    tokens = re.findall(r"[a-z]+", text)
    return tokens


def remove_stopwords(tokens: list[str]) -> list[str]:
    return [t for t in tokens if t not in STOPWORDS]


def extract_symptoms(user_text: str) -> set[str]:
    """
    Match the user's free-text input against known multi-word and
    single-word symptom keywords.

    Multi-word keywords (e.g. "chest pain") are checked against the raw
    lowercased text directly, since tokenizing would break the phrase apart.
    Single-word keywords are checked against the stopword-filtered token list.
    """
    lowered = user_text.lower()
    tokens = remove_stopwords(tokenize(user_text))
    token_set = set(tokens)

    matched = set()
    for keyword in ALL_SYMPTOM_KEYWORDS:
        if " " in keyword:
            if keyword in lowered:
                matched.add(keyword)
        else:
            if keyword in token_set:
                matched.add(keyword)

    return matched
