from collections import Counter
import re

def extract_topics(reviews):
   
   words = []

   for review in reviews:

      tokens = re.findall(r'\b\w+\b', review.lower())

      words.extend(tokens)

   common = Counter(words).most_common(5)

   return [topic for topic, _ in common]
