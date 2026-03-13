from app.nlp.sentiment_analyzer import analyze_sentiment
from app.models.review_model import Review

def create_review(db, review_text, rating):

    sentiment = analyze_sentiment(review_text)

    review = Review(
        review_text=review_text,
        rating=rating,
        sentiment=sentiment
    )

    db.add(review)
    db.commit()

    return review