import argparse, re
import pandas as pd
from pathlib import Path
from ..config import INTERIM

REMOVED_RE = re.compile(r"\[removed\]|\[deleted\]", re.I)
URL_RE = re.compile(r"https?://\S+")
NON_ENG_RE = re.compile(r"[^\x00-\x7F]+")

def clean_row(txt: str) -> str:
    if not isinstance(txt, str):
        return ""
    t = URL_RE.sub("", txt)
    t = NON_ENG_RE.sub("", t)
    return t.strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True, help="input CSV with [score,date,author,postLink,text]")
    ap.add_argument("--out", dest="out", default=INTERIM / "reddit_clean.csv")
    ap.add_argument("--min_score", type=int, default=10, help="keep comments with >= score")
    ap.add_argument("--title_filter", default="bitcoin", help="optional keyword that must appear in postLink or text")
    args = ap.parse_args()

    df = pd.read_csv(args.inp)
    # filter by score
    df = df[df["score"].fillna(0) >= args.min_score]
    # remove removed/deleted
    df = df[~df["text"].fillna("").str.contains(REMOVED_RE)]
    # basic text clean
    df["text"] = df["text"].map(clean_row)
    # optional keyword filter (approximation of "Bitcoin in title")
    if args.title_filter:
        m = (df["text"].str.contains(args.title_filter, case=False, na=False)) | (df["postLink"].str.contains(args.title_filter, case=False, na=False))
        df = df[m]
    df.to_csv(args.out, index=False, encoding="utf-8")
    print(f"Cleaned -> {args.out} ({len(df)} rows)")

if __name__ == "__main__":
    main()
