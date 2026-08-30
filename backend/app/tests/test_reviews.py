import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database.database import Base, get_db

# Test DB - in-memory sqlite
SQLALCHEMY_DATABASE_URL = "sqlite://"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_create_review_valid():
    # valid review
    r = client.post(
        "/reviews",
        json={"review_text": "I love this product amazing quality", "rating": 5},
    )
    assert r.status_code == 201
    data = r.json()
    assert data["sentiment"] == "positive"
    assert data["rating"] == 5
    assert "id" in data


def test_create_review_invalid_short_text():
    r = client.post("/reviews", json={"review_text": "short", "rating": 5})
    assert r.status_code == 422


def test_create_review_invalid_rating():
    r = client.post(
        "/reviews", json={"review_text": "This is a great product love it", "rating": 10}
    )
    assert r.status_code == 422


def test_list_reviews():
    r = client.get("/reviews")
    assert r.status_code == 200
    assert isinstance(r.json(), list)
    assert len(r.json()) >= 1


def test_analytics():
    # ensure at least one review exists (created above)
    r = client.get("/analytics")
    assert r.status_code == 200
    data = r.json()
    assert "average_rating" in data
    assert "sentiment_summary" in data
    assert "top_topics" in data
    # flat compat
    assert "positive" in data
    assert "topics" in data


def test_sentiment_analyzer_direct():
    from app.nlp.sentiment_analyzer import analyze_sentiment

    assert analyze_sentiment("I love this product amazing", 5) == "positive"
    assert analyze_sentiment("Terrible awful experience", 1) == "negative"
    # weak polarity fallback to rating
    assert analyze_sentiment("The product arrived.", 5) == "positive"
    assert analyze_sentiment("The product arrived.", 1) == "negative"
    assert analyze_sentiment("The product arrived.", 3) == "neutral"


def test_topic_extractor():
    from app.nlp.topic_extractor import extract_topics

    # stopwords filtered
    assert extract_topics(["this is the and product great great great product"]) == [
        "great"
    ]
    topics = extract_topics(["love quality amazing product", "love quality"])
    assert "love" in topics
