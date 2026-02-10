from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.analyze import router as analyze_router

# =============================
# Create FastAPI app
# =============================
app = FastAPI(
    title="AI Product Review Analyzer",
    description="Analyze Amazon product reviews using ML & NLP",
    version="1.0.0",
)

# =============================
# CORS Configuration (FINAL FIX)
# =============================
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://symphonious-twilight-3de459.netlify.app",
        "https://ai-product-review-analyzer-34ok.onrender.com",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =============================
# Routes
# =============================
app.include_router(analyze_router, prefix="/api")

# =============================
# Health Check
# =============================
@app.get("/")
def root():
    return {"status": "Backend running successfully"}
