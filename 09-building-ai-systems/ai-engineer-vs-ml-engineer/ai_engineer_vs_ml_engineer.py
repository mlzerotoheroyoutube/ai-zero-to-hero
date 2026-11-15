"""AI Engineer vs ML Engineer: code from the AI Zero to Hero explainer.

Video: https://www.youtube.com/@aizerotoherousa
"""

# Same task, two approaches: train a classifier (MLE) vs prompt a model (AI eng).
# pip install scikit-learn anthropic
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

np.random.seed(0)
train = [("love it, works great", 1), ("terrible, broke in a day", 0),
         ("fantastic value", 1), ("waste of money", 0),
         ("really happy with this", 1), ("awful support", 0)]
X, y = zip(*train)
vec = TfidfVectorizer().fit(X)
clf = LogisticRegression().fit(vec.transform(X), y)
print("MLE model:", clf.predict(vec.transform(["works great, happy"]))[0])

import anthropic
client = anthropic.Anthropic()
resp = client.messages.create(
    model="claude-haiku-5-5", max_tokens=5, temperature=0,
    system="Reply 1 if the review is positive, 0 if negative. Digit only.",
    messages=[{"role": "user", "content": "works great, happy"}],
)
print("AI eng system:", resp.content[0].text.strip())
