from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.database.database import get_db
from app.services.review_service import create_review, get_all_reviews
from app.schemas.review_schema import ReviewCreate, ReviewResponse

router = APIRouter(prefix="/reviews", tags=["reviews"])


@router.get("/", response_model=List[ReviewResponse])
@router.get("", response_model=List[ReviewResponse], include_in_schema=False)
def list_reviews(db: Session = Depends(get_db)):
    return get_all_reviews(db)


@router.post("/", response_model=ReviewResponse, status_code=status.HTTP_201_CREATED)
@router.post("", response_model=ReviewResponse, status_code=status.HTTP_201_CREATED, include_in_schema=False)
def add_review(payload: ReviewCreate, db: Session = Depends(get_db)):
    return create_review(db, payload.review_text, payload.rating, payload.product_id)