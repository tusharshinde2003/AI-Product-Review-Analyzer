import joblib
import os

# --------------------------------------------------
# Resolve BASE_DIR = backend/
# --------------------------------------------------
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

MODEL_PATH = os.path.join(BASE_DIR, "ml", "sentiment_model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "ml", "vectorizer.pkl")

print("📦 Loading sentiment model from:", MODEL_PATH)
print("📦 Loading vectorizer from:", VECTORIZER_PATH)

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model not found at {MODEL_PATH}")

if not os.path.exists(VECTORIZER_PATH):
    raise FileNotFoundError(f"Vectorizer not found at {VECTORIZER_PATH}")

model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)

print("✅ Model and vectorizer loaded successfully")

def analyze_sentiment(reviews):
    # Extract raw text
    texts = [r["text"] for r in reviews]

    if not texts:
        return {"positive": 0, "negative": 0}

    # 🔴 THIS IS THE MISSING STEP (CRITICAL)
    X = vectorizer.transform(texts)

    predictions = model.predict(X)

    positive = sum(1 for p in predictions if p == "Positive")
    negative = sum(1 for p in predictions if p == "Negative")
    total = len(predictions)

    return {
        "positive": round((positive / total) * 100, 2),
        "negative": round((negative / total) * 100, 2)
    }
