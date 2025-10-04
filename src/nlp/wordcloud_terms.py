import argparse
import pandas as pd
from collections import Counter
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import nltk
from nltk.corpus import stopwords

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True, help="CSV with a 'text' column")
    ap.add_argument("--top", type=int, default=400)
    ap.add_argument("--slice_start", type=int, default=300, help="start index into most_common list for variety")
    args = ap.parse_args()

    nltk.download("stopwords", quiet=True)
    df = pd.read_csv(args.inp)
    text_col = df["text"].astype(str).tolist()
    all_text = " ".join(text_col)
    words = [w.strip('.,!?()[]{}"\' ) for w in all_text.split()]
    sw = set(stopwords.words("english"))
    words = [w for w in words if w.lower() not in sw and w]
    cnt = Counter(words)
    most = cnt.most_common(args.top)[args.slice_start:]
    wc = WordCloud(width=800, height=400, background_color="white").generate_from_frequencies(dict(most))
    plt.figure(figsize=(10,5))
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.show()

if __name__ == "__main__":
    main()
