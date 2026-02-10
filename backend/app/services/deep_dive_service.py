from collections import Counter
import re

STOPWORDS = {
    "the","and","is","was","this","that","it","to","for","of","in","on",
    "with","very","but","not","are","have","has","had",
    "they","you","them","these","from","can","like"
}


def tokenize(text):
    words = re.findall(r"[a-zA-Z]{3,}", text.lower())
    return [w for w in words if w not in STOPWORDS]

def extract_deep_dive(reviews):
    all_words = []
    complaints = []

    for r in reviews:
        words = tokenize(r["text"])
        all_words.extend(words)
        if r["rating"] <= 2:
            complaints.extend(words)

    return {
        "keywords": [k for k, _ in Counter(all_words).most_common(10)],
        "complaints": [k for k, _ in Counter(complaints).most_common(5)]
    }
