from textblob import TextBlob
import joblib

# =========================
# 🤖 Load ML model
# =========================
def load_model():
    model = joblib.load("model/model.pkl")
    vectorizer = joblib.load("model/vectorizer.pkl")
    return model, vectorizer


# =========================
# 🤖 ML Prediction
# =========================
def predict_fake(text, model, vectorizer):
    text_vec = vectorizer.transform([text])
    prediction = model.predict(text_vec)[0]
    prob = model.predict_proba(text_vec)[0][1]  # fake probability

    return prediction, round(prob, 2)


# =========================
# 🔍 Load Keywords
# =========================
def load_keywords(path="data/fake_keywords.txt"):
    with open(path, "r") as f:
        keywords = [line.strip().lower() for line in f]
    return keywords


# =========================
# 🔎 Detect Keywords (Improved)
# =========================
def detect_keywords(text, keywords):
    text_lower = f" {text.lower()} "
    found = []

    for word in keywords:
        if f" {word} " in text_lower:
            found.append(word)

    return found


# =========================
# 😊 Sentiment Analysis
# =========================
def get_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        return "positive", polarity
    elif polarity < 0:
        return "negative", polarity
    else:
        return "neutral", polarity


# =========================
# 🧠 Rule-based Score
# =========================
def calculate_fake_score(found_keywords, polarity):
    keyword_score = len(found_keywords) / 10

    sentiment_score = 0
    if polarity < 0:
        sentiment_score = 0.3
    elif polarity > 0:
        sentiment_score = 0.1

    final_score = keyword_score + sentiment_score

    if final_score > 1:
        final_score = 1

    return round(final_score, 2)    