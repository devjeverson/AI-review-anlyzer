from textblob import TextBlob

def analyze_sentiment(text):

   analysis = TextBlob(text)

   polarity = analysis.sentiment.polarity

   if polarity > 4:
      return "positive"
   elif polarity < -2:
      return "negative"
   else:
      return "neutral"