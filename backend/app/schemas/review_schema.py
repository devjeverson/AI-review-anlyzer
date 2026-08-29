from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional, List


class ReviewCreate(BaseModel):
    review_text: str = Field(..., min_length=10, max_length=500, description="Texto da avaliação")
    rating: int = Field(..., ge=1, le=5, description="Nota 1-5")
    product_id: Optional[str] = Field(default="default", description="ID do produto")

    @field_validator("review_text")
    @classmethod
    def validate_text(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("review_text não pode ser vazio")
        return v.strip()


class ReviewResponse(BaseModel):
    id: int
    product_id: Optional[str] = None
    review_text: str
    rating: int
    sentiment: str
    created_at: datetime

    model_config = {"from_attributes": True}


class SentimentSummary(BaseModel):
    positive: int
    neutral: int
    negative: int


class AnalyticsResponse(BaseModel):
    average_rating: float
    sentiment_summary: SentimentSummary
    top_topics: List[str]
    # flat compat mantido para frontend atual
    positive: int
    neutral: int
    negative: int
    topics: List[str]
