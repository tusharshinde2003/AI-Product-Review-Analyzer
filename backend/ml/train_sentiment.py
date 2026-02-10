# ==========================================
# AI Product Review Analyzer
# Sentiment Model Training Script
# ==========================================

import pandas as pd
from pathlib import Path
import pickle

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report


# ------------------------------------------
# STEP 1: Resolve base directory safely
# ------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "Reviews.csv"

print("Loading data from:", DATA_PATH)


# ------------------------------------------
# STEP 2: Load dataset
# ------------------------------------------
df = pd.read_csv(DATA_PATH)

print("\nDataset loaded successfully!")
print("Columns:")
print(df.columns)


# ------------------------------------------
# STEP 3: Clean & select columns
# ------------------------------------------
df = df[['Score', 'Text']]
df.dropna(inplace=True)

print("\nAfter cleaning:")
print(df.head())


# ------------------------------------------
# STEP 4: Convert score → sentiment
# ------------------------------------------
def label_sentiment(score):
    if score >= 4:
        return "Positive"
    elif score == 3:
        return "Neutral"
    else:
        return "Negative"


df['Sentiment'] = df['Score'].apply(label_sentiment)

print("\nSentiment distribution:")
print(df['Sentiment'].value_counts())


# ------------------------------------------
# STEP 5: TF-IDF Vectorization
# ------------------------------------------
X = df['Text']
y = df['Sentiment']

vectorizer = TfidfVectorizer(
    stop_words='english',
    max_features=5000
)

X_vec = vectorizer.fit_transform(X)

print("\nTF-IDF vectorization complete!")
print("Feature shape:", X_vec.shape)


# ------------------------------------------
# STEP 6: Train-Test Split (FIXED)
# ------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X_vec,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTrain-test split complete!")
print("Training samples:", X_train.shape[0])
print("Testing samples:", X_test.shape[0])


# ------------------------------------------
# STEP 7: Train Logistic Regression
# ------------------------------------------
model = LogisticRegression(
    max_iter=1000,
    class_weight="balanced",
    n_jobs=-1
)

model.fit(X_train, y_train)

print("\nModel training completed!")


# ------------------------------------------
# STEP 8: Evaluate model
# ------------------------------------------
y_pred = model.predict(X_test)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))


# ------------------------------------------
# STEP 9: Save model & vectorizer
# ------------------------------------------
MODEL_PATH = BASE_DIR / "ml" / "sentiment_model.pkl"
VECTORIZER_PATH = BASE_DIR / "ml" / "vectorizer.pkl"

with open(MODEL_PATH, "wb") as f:
    pickle.dump(model, f)

with open(VECTORIZER_PATH, "wb") as f:
    pickle.dump(vectorizer, f)

print("\nModel saved at:", MODEL_PATH)
print("Vectorizer saved at:", VECTORIZER_PATH)

print("\n✅ Sentiment training pipeline finished successfully!")
