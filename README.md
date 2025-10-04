# Bitcoin Price Prediction from Reddit Sentiment (GRU/LSTM)

Reconstruction of my CS310 dissertation project in a GitHub‑ready, reproducible form.  
**Goal:** Collect Bitcoin prices + Reddit sentiment, engineer daily sentiment features, and train GRU/LSTM models to predict price.

## Repo Structure
```
bitcoin-sentiment-predictor/
├─ README.md
├─ requirements.txt
├─ .gitignore
├─ data/
│  ├─ raw/          # put raw CSVs here (reddit comments & price data)
│  ├─ interim/      # cleaned/intermediate CSVs
│  └─ processed/    # merged features ready for ML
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

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate  # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt
# 1) (Optional) Fetch price data via CryptoCompare
python src/data_collection/cryptocompare_fetch.py --days 2000 --outfile data/raw/bitcoin_prices.csv
# 2) (Optional) Sample Reddit scrape (PRAW) – or place a prebuilt CSV in data/raw/
python src/data_collection/reddit_praw_scrape.py --sub CryptoCurrency --limit 1000 --outfile data/raw/reddit_comments.csv
# 3) Clean Reddit comments
python src/preprocessing/reddit_clean.py --in data/raw/reddit_comments.csv --out data/interim/reddit_clean.csv
# 4) Score sentiment (VADER + custom slang lexicon)
python src/nlp/sentiment_scoring.py --in data/interim/reddit_clean.csv --out data/interim/reddit_with_sentiment.csv
# 5) Aggregate to daily weighted sentiment
python src/features/aggregate_daily.py --in data/interim/reddit_with_sentiment.csv --out data/processed/daily_sentiment.csv
# 6) Merge with price data
python src/features/merge_sentiment_prices.py --sent data/processed/daily_sentiment.csv --price data/raw/bitcoin_prices.csv --out data/processed/merged_features.csv
# 7) Train GRU / LSTM
python src/models/train_gru.py --in data/processed/merged_features.csv --epochs 50
python src/models/train_lstm.py --in data/processed/merged_features.csv --epochs 50
```

## Notes
- **API keys:** `cryptocompare_fetch.py` reads `CRYPTOCOMPARE_API_KEY` from your environment if set (not required for basic endpoint).
- **PRAW:** For `reddit_praw_scrape.py`, set env vars: `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`, `REDDIT_USER_AGENT`.
- If you already have CSVs from Pushshift/Kaggle, skip steps 1–2 and start at step 3.
- Models output metrics (RMSE) and save plots under `data/processed/`.
