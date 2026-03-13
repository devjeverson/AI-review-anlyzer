from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database.database import Base

class Review(Base):
      __tablename__ = "reviews"
   
      id = Column(Integer, primary_key=True, index=True)
      product_id = Column(String, index=True)
      review_text = Column(String)
      rating = Column(Integer)
      created_at = Column(DateTime, default=datetime.utcnow)