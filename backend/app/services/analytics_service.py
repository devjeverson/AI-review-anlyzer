from sqlalchemy import func
from collections import Counter
from app.models.review_model import Review
from app.nlp.topic_extractor import extract_topics


def get_analytics(db):
    reviews = db.query(Review).all()

    if not reviews:
        return {
            "average_rating": 0.0,
            "sentiment_summary": {"positive": 0, "neutral": 0, "negative": 0},
            "top_topics": [],
            "positive": 0,
            "neutral": 0,
            "negative": 0,
            "topics": [],
        }

    # Average via SQL for performance, fallback to python
    avg_rating = db.query(func.avg(Review.rating)).scalar() or 0

    sentiments = [r.sentiment for r in reviews]
    total = len(sentiments)
    counts = Counter(sentiments)

    positive = counts.get("positive", 0)
    neutral = counts.get("neutral", 0)
    negative = counts.get("negative", 0)

    sentiment_summary = {
        "positive": round((positive / total) * 100) if total else 0,
        "neutral": round((neutral / total) * 100) if total else 0,
        "negative": round((negative / total) * 100) if total else 0,
    }

    texts = [r.review_text for r in reviews]
    topics = extract_topics(texts)

    return {
        "average_rating": round(float(avg_rating), 2),
        "sentiment_summary": sentiment_summary,
        "top_topics": topics,
        # flat compat for frontend atual
        "positive": positive,
        "neutral": neutral,
        "negative": negative,
        "topics": topics,
    }