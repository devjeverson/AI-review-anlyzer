from collections import Counter
import re

# Stopwords EN + PT minimal para portfólio (evita NLTK download em runtime)
STOPWORDS = {
    "the", "is", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for",
    "of", "with", "by", "this", "that", "it", "its", "it", "as", "are", "was",
    "were", "be", "been", "have", "has", "had", "i", "you", "we", "they", "he",
    "she", "o", "a", "os", "as", "de", "do", "da", "dos", "das", "em", "no", "na",
    "nos", "nas", "um", "uma", "uns", "umas", "e", "ou", "mas", "que", "com",
    "por", "para", "isso", "este", "esta", "produto", "product"
}


def extract_topics(reviews, top_n: int = 5):
    words = []
    for review in reviews:
        tokens = re.findall(r"\b[a-z]{3,}\b", review.lower())
        filtered = [t for t in tokens if t not in STOPWORDS]
        words.extend(filtered)

    if not words:
        return []

    common = Counter(words).most_common(top_n)
    return [topic for topic, _ in common]
