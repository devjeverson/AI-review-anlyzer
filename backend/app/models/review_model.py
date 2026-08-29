from sqlalchemy import Column, Integer, String, Text, DateTime, CheckConstraint
from datetime import datetime
from app.database.database import Base


class Review(Base):
    __tablename__ = "reviews"
    __table_args__ = (
        CheckConstraint("rating >= 1 AND rating <= 5", name="ck_rating_range"),
    )

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(String(100), index=True, nullable=False, default="default")
    review_text = Column(Text, nullable=False)
    rating = Column(Integer, nullable=False)
    sentiment = Column(String(20), nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)