from fastapi import APIRouter, HTTPException
from app.schemas.request import AnalyzeRequest
from app.services.review_source import get_reviews_for_product
from app.services.sentiment_service import analyze_sentiment
from app.services.fake_review_detector import detect_fake_reviews
from app.services.deep_dive_service import extract_deep_dive

router = APIRouter()

@router.post("/analyze")
def analyze_product(request: AnalyzeRequest):
    try:
        reviews = get_reviews_for_product(request.url)

        if not reviews:
            raise HTTPException(status_code=400, detail="No reviews found")

        sentiment = analyze_sentiment(reviews)
        fake_review = detect_fake_reviews(reviews)
        deep_dive = extract_deep_dive(reviews)

        return {
            "sentiment": sentiment,
            "summary": "Analysis generated from customer reviews using ML and NLP",
            "keywords": deep_dive["keywords"],
            "complaints": deep_dive["complaints"],
            "fake_review_analysis": fake_review
        }

    except Exception as e:
        print("🔥 ERROR:", e)
        raise HTTPException(status_code=500, detail=str(e))
