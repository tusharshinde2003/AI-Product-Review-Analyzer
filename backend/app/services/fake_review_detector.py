from difflib import SequenceMatcher
from collections import Counter

def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()

def detect_fake_reviews(reviews):
    risk_score = 0
    signals = []

    dates = [r["date"] for r in reviews]
    common_day, count = Counter(dates).most_common(1)[0]
    if count / len(reviews) > 0.4:
        risk_score += 0.3
        signals.append("Many reviews posted on same day")

    similar = 0
    for i in range(len(reviews)):
        for j in range(i + 1, len(reviews)):
            if similarity(reviews[i]["text"], reviews[j]["text"]) > 0.85:
                similar += 1

    if similar > len(reviews) * 0.3:
        risk_score += 0.3
        signals.append("Highly similar review wording")

    ratings = [r["rating"] for r in reviews]
    if ratings.count(5) / len(ratings) > 0.85:
        risk_score += 0.2
        signals.append("Too many 5-star reviews")

    short = [r for r in reviews if len(r["text"].split()) < 8]
    if len(short) / len(reviews) > 0.5:
        risk_score += 0.2
        signals.append("Too many short reviews")

    risk = "LOW"
    if risk_score > 0.6:
        risk = "HIGH"
    elif risk_score > 0.3:
        risk = "MEDIUM"

    return {
        "risk": risk,
        "score": round(risk_score * 100),
        "signals": signals
    }
