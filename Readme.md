# 🧠 FactSeeker AI

### *Seeking truth in every headline.*

---

## 📌 Overview

**FactSeeker AI** is a hybrid fake news detection system that analyzes news content using both **machine learning** and **NLP-based heuristic techniques**.
It evaluates the credibility of an article and provides an **interpretable fake probability score along with reasoning**.

---

## 🚀 Features

* 🧾 Analyze news/article text
* 🤖 Machine Learning-based prediction (trained model)
* 🧠 NLP analysis:

  * Keyword (clickbait) detection
  * Sentiment analysis
* 📊 Fake probability scoring
* 💡 Explainable output (reasons behind prediction)
* 🗂️ History tracking using database

---

## 🏗️ System Architecture

```
Frontend (HTML, CSS, JavaScript)
        ↓
Flask Backend (API)
        ↓
Hybrid Analysis Engine
   - ML Model (TF-IDF + Classifier)
   - Keyword Detection
   - Sentiment Analysis
        ↓
Database (SQLite / MySQL)
        ↓
Result (Score + Explanation)
```

---

## 🧠 How It Works

1. User inputs news/article text
2. Text is preprocessed and analyzed
3. System performs:

   * ML-based prediction
   * Keyword detection
   * Sentiment scoring
4. A combined score is generated
5. Output includes:

   * Fake probability
   * Sentiment
   * Explanation

---

## 🛠️ Tech Stack

* **Frontend:** HTML, CSS, JavaScript
* **Backend:** Python (Flask)
* **Machine Learning:** Scikit-learn (TF-IDF + Classifier)
* **NLP:** TextBlob
* **Database:** SQLite / MySQL

---

## 📂 Project Structure

```
factseeker-ai/
│
├── backend/
│   ├── app.py
│   ├── detector.py
│   ├── train_model.py
│   ├── model.pkl
│   ├── vectorizer.pkl
│   ├── fake_keywords.txt
│   └── history.db
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/factseeker-ai.git
cd factseeker-ai
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run the application

```bash
python app.py
```

---

### 5️⃣ Open in browser

```
http://127.0.0.1:5000
```

---

## 🧪 Example

**Input:**

```
Breaking! You won’t believe what scientists discovered!!!
```

**Output:**

* Fake Probability: High
* Sentiment: Emotional
* Reason: Clickbait + exaggerated tone

---

## 🎯 Future Improvements

* 🌐 URL-based news analysis
* 📈 Advanced ML / Deep Learning models
* 🔍 Fact-check API integration
* 📊 Dashboard with analytics
* 🧩 Browser extension

---

## 👤 Author

**Khushi**
Aspiring Software Engineer | AI Enthusiast

---

## ⭐ Acknowledgment

This project was developed as part of a learning and portfolio-building journey focused on solving real-world problems using AI.

---
