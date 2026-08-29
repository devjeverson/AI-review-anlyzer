from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.services.analytics_service import get_analytics
from app.schemas.review_schema import AnalyticsResponse

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/", response_model=AnalyticsResponse)
@router.get("", response_model=AnalyticsResponse, include_in_schema=False)
def analytics(db: Session = Depends(get_db)):
    return get_analytics(db)