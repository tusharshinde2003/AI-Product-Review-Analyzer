import pandas as pd
import os

# --------------------------------------------------
# Resolve BASE_DIR = backend/
# Current file path:
# backend/app/services/review_source.py
# --------------------------------------------------
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

DATA_PATH = os.path.join(BASE_DIR, "data", "Reviews.csv")

print("📄 Loading reviews from:", DATA_PATH)

if not os.path.exists(DATA_PATH):
    raise FileNotFoundError(f"Reviews.csv not found at {DATA_PATH}")

def get_reviews_for_product(url: str, limit=300):
    df = pd.read_csv(DATA_PATH)
    df = df[["Score", "Text"]].dropna()

    sample_size = min(limit, len(df))
    df = df.sample(sample_size, random_state=42)

    reviews = []
    for _, row in df.iterrows():
        reviews.append({
            "rating": int(row["Score"]),
            "text": row["Text"],
            "date": "2023-01-01"
        })

    return reviews
