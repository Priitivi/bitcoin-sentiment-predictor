import os, argparse, csv, time
from datetime import datetime
from pathlib import Path
import praw
from ..config import RAW

def init_reddit():
    return praw.Reddit(
        client_id=os.getenv("REDDIT_CLIENT_ID"),
        client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
        user_agent=os.getenv("REDDIT_USER_AGENT", "reddit-sentiment-scraper/0.1"),
    )

def scrape(sub: str, limit: int, outfile: Path):
    reddit = init_reddit()
    outfile.parent.mkdir(parents=True, exist_ok=True)
    with open(outfile, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["score","date","author","postLink","text"])
        for i, s in enumerate(reddit.subreddit(sub).new(limit=limit)):
            s.comments.replace_more(limit=0)
            for c in s.comments.list():
                score = getattr(c, "score", 0) or 0
                created = datetime.utcfromtimestamp(getattr(c, "created_utc", 0)).strftime("%d/%m/%Y %H:%M")
                author = str(getattr(c, "author", ""))
                link = f"https://www.reddit.com{s.permalink}"
                body = getattr(c, "body", "").replace("\n", " ").strip()
                w.writerow([score, created, author, link, body])
    print(f"Saved comments -> {outfile}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sub", default="CryptoCurrency")
    ap.add_argument("--limit", type=int, default=1000)
    ap.add_argument("--outfile", type=Path, default=RAW / "reddit_comments.csv")
    args = ap.parse_args()
    scrape(args.sub, args.limit, args.outfile)

if __name__ == "__main__":
    main()
