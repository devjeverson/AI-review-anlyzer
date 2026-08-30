from textblob import TextBlob


def analyze_sentiment(text: str, rating: int | None = None) -> str:
    """
    Hybrid sentiment: TextBlob polarity primary, rating fallback for weak polarity.
    Polarity in [-1, 1]: >0.1 positive, <-0.1 negative, otherwise neutral.
    """
    if not text or not text.strip():
        # fallback to rating if text empty
        if rating is not None:
            if rating >= 4:
                return "positive"
            elif rating == 3:
                return "neutral"
            else:
                return "negative"
        return "neutral"

    try:
        polarity = TextBlob(text).sentiment.polarity
    except Exception:
        polarity = 0.0

    if polarity > 0.1:
        return "positive"
    if polarity < -0.1:
        return "negative"

    # weak polarity -> use rating as fallback if available
    if rating is not None:
        if rating >= 4:
            return "positive"
        elif rating == 3:
            return "neutral"
        else:
            return "negative"

    return "neutral"