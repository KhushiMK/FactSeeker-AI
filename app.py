import sqlite3
from flask import Flask, jsonify, request, render_template

# ✅ Database Setup
def init_db():
    conn = sqlite3.connect("history.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT,
            text_preview TEXT,
            prediction TEXT,
            score REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

init_db()
from model.detector import (
    load_keywords,
    detect_keywords,
    get_sentiment,
    calculate_fake_score,
    load_model,
    predict_fake
)
from newspaper import Article

app = Flask(__name__)

# ✅ Load resources
keywords = load_keywords()
model, vectorizer = load_model()


# 🔗 Extract text from URL
# 🔗 Extract text from URL (robust version)
def extract_text_from_url(url):
    try:
        # ✅ Try newspaper first
        article = Article(url)
        article.download()
        article.parse()

        if article.text and len(article.text) > 200:
            return article.text

    except:
        pass

    # 🔥 Fallback (works for BBC etc.)
    try:
        import requests
        from bs4 import BeautifulSoup

        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=5)

        soup = BeautifulSoup(response.text, "html.parser")
        paragraphs = soup.find_all("p")

        text = " ".join([p.get_text() for p in paragraphs])

        return text

    except:
        return ""
    
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json

    text = data.get("text", "")
    url = data.get("url", "")

    # 🔥 If URL provided → override text
    if url:
        try:
            text = extract_text_from_url(url)
        except:
            return jsonify({"error": "Invalid URL or unable to fetch content"})

    # ❌ Empty check
    if not text.strip():
        return jsonify({"error": "No text provided"})

    # 🔍 Keyword detection
    found_keywords = detect_keywords(text, keywords)

    # 😊 Sentiment
    sentiment, polarity = get_sentiment(text)

    # 🤖 ML Prediction
    prediction, ml_score = predict_fake(text, model, vectorizer)
    # 🛡️ Source trust adjustment (PRO)
    if url:
        trusted_sources = ["bbc.com", "reuters.com", "nytimes.com"]
        if any(source in url for source in trusted_sources):
            ml_score = ml_score * 0.6  # reduce fake probability

        # 🚨 Boost fake for suspicious sites
        suspicious_sources = ["naturalnews", "yournewswire"]
        if any(source in url for source in suspicious_sources):
            ml_score = min(ml_score + 0.2, 1)
    
    # 🧠 Rule-based score
    rule_score = calculate_fake_score(found_keywords, polarity)

    # 🔥 Final hybrid score
    final_score = round((ml_score * 0.7) + (rule_score * 0.3), 2)

    # 🎯 Final decision (PRO)
    if final_score < 0.4:
        final_prediction = "REAL"
    elif final_score > 0.6:
        final_prediction = "FAKE"
    else:
        final_prediction = "UNCERTAIN"

    result = {
        "keywords_found": found_keywords,
        "sentiment": sentiment,
        "polarity": round(polarity, 2),
        "ml_prediction": "FAKE" if prediction == 1 else "REAL",
        "ml_score": ml_score,
        "final_score": final_score,
        "final_prediction": final_prediction
    }

    # ✅ Save to History
    try:
        conn = sqlite3.connect("history.db")
        c = conn.cursor()
        preview = (text[:100] + "...") if len(text) > 100 else text
        c.execute("""
            INSERT INTO history (url, text_preview, prediction, score)
            VALUES (?, ?, ?, ?)
        """, (url, preview, final_prediction, final_score))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"Database error: {e}")

    return jsonify(result)

@app.route("/history")
def get_history():
    conn = sqlite3.connect("history.db")
    c = conn.cursor()

    c.execute("""
        SELECT url, text_preview, prediction, score, created_at 
        FROM history 
        ORDER BY id DESC 
        LIMIT 10
    """)

    rows = c.fetchall()
    conn.close()

    history = []
    for row in rows:
        history.append({
            "url": row[0],
            "text": row[1],
            "prediction": row[2],
            "score": row[3],
            "time": row[4]
        })

    return jsonify(history) 

@app.route("/logout")
def logout():
    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)