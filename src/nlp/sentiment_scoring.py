import argparse, pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from .newWords import new_words

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", dest="out", required=True)
    args = ap.parse_args()

    df = pd.read_csv(args.inp)
    vader = SentimentIntensityAnalyzer()
    vader.lexicon.update(new_words)

    scores = df["text"].astype(str).apply(vader.polarity_scores).apply(pd.Series)
    out = pd.concat([df.reset_index(drop=True), scores.reset_index(drop=True)], axis=1)
    out.to_csv(args.out, index=False, encoding="utf-8")
    print(f"Scored sentiment -> {args.out} ({len(out)} rows)")

if __name__ == "__main__":
    main()
