"""End-to-end script with sensible defaults (expects CSVs present)."""
import subprocess, sys, os
from pathlib import Path

def run(cmd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)

def main():
    root = Path(__file__).resolve().parent
    raw = root/"data"/"raw"; interim = root/"data"/"interim"; processed = root/"data"/"processed"
    raw.mkdir(parents=True, exist_ok=True); interim.mkdir(parents=True, exist_ok=True); processed.mkdir(parents=True, exist_ok=True)

    prices = raw/"bitcoin_prices.csv"
    comments = raw/"reddit_comments.csv"

    if not prices.exists():
        run([sys.executable, "src/data_collection/cryptocompare_fetch.py", "--days", "2000", "--outfile", str(prices)])
    if not comments.exists():
        print("NOTE: reddit_comments.csv missing; either run reddit_praw_scrape.py or place a CSV in data/raw/")
        # You can exit here if mandatory
        # sys.exit(1)

    # Clean -> Sentiment -> Aggregate -> Merge
    clean = interim/"reddit_clean.csv"
    run([sys.executable, "src/preprocessing/reddit_clean.py", "--in", str(comments), "--out", str(clean)])
    with_sent = interim/"reddit_with_sentiment.csv"
    run([sys.executable, "src/nlp/sentiment_scoring.py", "--in", str(clean), "--out", str(with_sent)])
    daily = processed/"daily_sentiment.csv"
    run([sys.executable, "src/features/aggregate_daily.py", "--in", str(with_sent), "--out", str(daily)])
    merged = processed/"merged_features.csv"
    run([sys.executable, "src/features/merge_sentiment_prices.py", "--sent", str(daily), "--price", str(prices), "--out", str(merged)])
    # Train models
    run([sys.executable, "src/models/train_gru.py", "--in", str(merged), "--epochs", "50"])
    run([sys.executable, "src/models/train_lstm.py", "--in", str(merged), "--epochs", "50"])

if __name__ == "__main__":
    main()
