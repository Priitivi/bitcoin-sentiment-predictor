# 🪙 Bitcoin Sentiment Predictor  
### *Predicting Bitcoin price movements from Reddit social sentiment using NLP + Deep Learning (GRU & LSTM)*  

This project explores how **social sentiment on Reddit** influences **Bitcoin price movements**, combining **Natural Language Processing (NLP)** with **time-series deep learning models**.

It’s a practical reconstruction of my final-year Computer Science dissertation, where I built a full Python pipeline that:  
1. **Collects and cleans social discussion data** from Reddit,  
2. **Performs sentiment analysis** using the VADER lexicon (enhanced with crypto-specific slang), and  
3. **Trains GRU and LSTM neural networks** to forecast Bitcoin price trends based on aggregated sentiment.  

The project demonstrates how public opinion in online communities can correlate with market dynamics — a concept increasingly relevant in the age of **meme stocks** and **retail-driven markets**.  

---

## 🎯 Objectives
- Collect and preprocess historical Reddit discussions and Bitcoin price data.  
- Quantify public sentiment using **VADER sentiment analysis** with a **custom lexicon** (e.g., “bullish”, “rekt”, “lambo”).  
- Merge sentiment data with Bitcoin’s financial indicators (price, volume, market cap).  
- Train **LSTM** and **GRU** deep learning models to predict Bitcoin price fluctuations.  
- Evaluate model accuracy and discuss limitations of sentiment-based prediction.  

---

## 🧩 Tech Stack

| Category | Technologies |
|-----------|---------------|
| **Language** | Python 3 |
| **Data & APIs** | Reddit API (PRAW), Pushshift, CryptoCompare API, Kaggle datasets |
| **Libraries** | Pandas, NumPy, NLTK, VADER Sentiment, WordCloud, Matplotlib |
| **ML / DL Frameworks** | TensorFlow / Keras, Scikit-Learn |
| **Modelling** | GRU (Gated Recurrent Unit), LSTM (Long Short-Term Memory) |
| **Visualization** | Matplotlib, WordCloud |
| **Project Management** | Agile methodology with iterative sprint planning |

---

## 📊 Methodology Overview

### 1️⃣ Data Collection
- **Reddit Comments:** Collected via the **PRAW API** and later Pushshift datasets.  
- **Price Data:** Pulled daily via the **CryptoCompare API** and historical data from Kaggle.  

### 2️⃣ Data Preprocessing
- Removed URLs, deleted comments, non-English text, and low-engagement posts.  
- Filtered only posts containing *Bitcoin* discussions.  
- Kept comments above a minimum upvote threshold to ensure quality sentiment signals.  

### 3️⃣ Sentiment Analysis
- Used **VADER (Valence Aware Dictionary and sEntiment Reasoner)** for sentiment scoring.  
- Identified missing crypto slang via **WordClouds** and manually added custom weights for domain-specific words.  
- Calculated **weighted daily sentiment averages** (using upvotes as weights).  

### 4️⃣ Feature Engineering
- Combined Bitcoin’s daily **closing price**, **trading volume**, and **market cap** with the computed daily sentiment scores.  

### 5️⃣ Machine Learning
- Built and trained two deep learning models:  
  - **LSTM (Long Short-Term Memory):** captures long-term dependencies.  
  - **GRU (Gated Recurrent Unit):** simpler, faster alternative.  
- Evaluated models using **Mean Squared Error (MSE)** and **Root Mean Squared Error (RMSE)** metrics.  
- Visualized actual vs predicted prices using Matplotlib.  

---

## 📈 Results Summary
- GRU and LSTM models captured short-term sentiment–price correlations.  
- Models performed best on smaller time windows with distinct sentiment swings.  
- Limitations stemmed from data noise, slang interpretation, and Bitcoin’s volatility.  
- Demonstrates both the **potential and challenges** of sentiment-driven crypto prediction.  

---

## 💡 Key Learnings
- **Sentiment is powerful but noisy:** Crypto discussions are full of slang and hype — domain adaptation was essential.  
- **Data quality > quantity:** Filtering and weighting by upvotes improved predictive power.  
- **Neural architecture trade-offs:** GRUs train faster; LSTMs capture longer trends.  
- **Explainability:** Statistical validation and visualisation were key to ensure credible results.  

---

## 🚀 Future Improvements
- Extend to multi-asset sentiment tracking (Ethereum, Dogecoin, etc.).  
- Integrate **transformer-based NLP models** (BERT, FinBERT) for richer context.  
- Deploy a **real-time dashboard** with live Reddit streams and predictions.  
- Explore **transfer learning** for improved generalisation across assets.  

---

## 🧭 Repository Structure
```
bitcoin-sentiment-predictor/
├─ README.md
├─ requirements.txt
├─ .gitignore
├─ data/
│  ├─ raw/          # raw CSVs (reddit comments & price data)
│  ├─ interim/      # cleaned/intermediate CSVs
│  └─ processed/    # merged features and model outputs
├─ src/
│  ├─ config.py
│  ├─ data_collection/
│  │  ├─ cryptocompare_fetch.py
│  │  └─ reddit_praw_scrape.py
│  ├─ preprocessing/
│  │  └─ reddit_clean.py
│  ├─ nlp/
│  │  ├─ newWords.py
│  │  ├─ wordcloud_terms.py
│  │  └─ sentiment_scoring.py
│  ├─ features/
│  │  ├─ aggregate_daily.py
│  │  └─ merge_sentiment_prices.py
│  └─ models/
│     ├─ train_gru.py
│     └─ train_lstm.py
└─ run_all.py
```

---

## ⚙️ Quickstart
```bash
# 1) Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate   # (Windows: .venv\Scripts\activate)

# 2) Install dependencies
pip install -r requirements.txt

# 3) (Optional) Fetch price data via CryptoCompare
python src/data_collection/cryptocompare_fetch.py --days 2000 --outfile data/raw/bitcoin_prices.csv

# 4) (Optional) Scrape Reddit (requires Reddit API keys)
python src/data_collection/reddit_praw_scrape.py --sub CryptoCurrency --limit 1000 --outfile data/raw/reddit_comments.csv

# 5) Clean Reddit comments
python src/preprocessing/reddit_clean.py --in data/raw/reddit_comments.csv --out data/interim/reddit_clean.csv

# 6) Score sentiment (VADER + custom slang lexicon)
python src/nlp/sentiment_scoring.py --in data/interim/reddit_clean.csv --out data/interim/reddit_with_sentiment.csv

# 7) Aggregate daily weighted sentiment
python src/features/aggregate_daily.py --in data/interim/reddit_with_sentiment.csv --out data/processed/daily_sentiment.csv

# 8) Merge with Bitcoin price data
python src/features/merge_sentiment_prices.py --sent data/processed/daily_sentiment.csv --price data/raw/bitcoin_prices.csv --out data/processed/merged_features.csv

# 9) Train models
python src/models/train_gru.py --in data/processed/merged_features.csv --epochs 50
python src/models/train_lstm.py --in data/processed/merged_features.csv --epochs 50
```

---

## 🧠 Author
**Priitivi Ravi** — *Creative Developer & Computer Science Graduate*  
🌐 [www.priitivi.com](https://www.priitivi.com) | 🐙 [github.com/priitivi](https://github.com/priitivi)
