import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.controllers.review_controller import router as review_router
from app.controllers.analytics_controller import router as analytics_router
from app.database.database import engine, Base
import app.models.review_model  # noqa: F401 - ensure models are registered


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="NLP Review Analyzer",
    version="1.0.0",
    description="NLP review analyzer (TextBlob enriched) with sentiment and topic extraction",
    redirect_slashes=False,
    lifespan=lifespan,
)

origins = os.getenv("CORS_ORIGINS", "http://localhost:4200").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in origins],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}


@app.get("/", tags=["health"])
def root():
    return {"message": "NLP Review Analyzer API (TextBlob enriched)", "docs": "/docs"}


app.include_router(review_router)
app.include_router(analytics_router)