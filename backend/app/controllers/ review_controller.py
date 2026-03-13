from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.database import SessionLocal
from app.services.review_service import create_review

router = APIRouter(prefix="/reviews")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def add_review(review: dict, db: Session = Depends(get_db)):
    return create_review(db, review["review_text"], review["rating"])