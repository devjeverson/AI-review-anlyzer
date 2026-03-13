from sqlalchemy.orm import Session
from sqlalchemy import func
from collections import Counter
import re

from app.models.review_model import Review
from app.nlp.topic_extractor import extract_topics


def get_analytics(db: Session):

    reviews = db.query(Review).all()

    if not reviews:
        return {
            "average_rating": 0,
            "sentiment_summary": {
                "positive": 0,
                "neutral": 0,
                "negative": 0
            },
            "top_topics": []
        }

    # média de rating
    avg_rating = db.query(func.avg(Review.rating)).scalar()

    # contagem de sentimentos
    sentiments = [review.sentiment for review in reviews]

    total = len(sentiments)

    sentiment_counts = Counter(sentiments)

    sentiment_summary = {
        "positive": round((sentiment_counts.get("positive", 0) / total) * 100),
        "neutral": round((sentiment_counts.get("neutral", 0) / total) * 100),
        "negative": round((sentiment_counts.get("negative", 0) / total) * 100)
    }

    # extração de tópicos
    texts = [review.review_text for review in reviews]

    topics = extract_topics(texts)

    return {
        "average_rating": round(avg_rating, 2),
        "sentiment_summary": sentiment_summary,
        "top_topics": topics
    }