from app.nlp.sentiment_analyzer import analyze_sentiment
from app.models.review_model import Review

def create_review(db, review_text, rating, product_id="default"):
    sentiment = analyze_sentiment(review_text, rating)

    review = Review(
        product_id=product_id,
        review_text=review_text,
        rating=rating,
        sentiment=sentiment
    )

    try:
        db.add(review)
        db.commit()
        db.refresh(review)
    except Exception:
        db.rollback()
        raise

    return review

def get_all_reviews(db):
    return db.query(Review).all()