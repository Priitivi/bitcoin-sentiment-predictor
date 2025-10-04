import argparse, pandas as pd

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sent", required=True, help="daily sentiment CSV with 'Day' and [compound,neg,neu,pos]")
    ap.add_argument("--price", required=True, help="price CSV with 'date' and 'price' (plus optional columns)")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    s = pd.read_csv(args.sent)
    p = pd.read_csv(args.price)

    s["Day"] = pd.to_datetime(s["Day"]).dt.date
    p["date"] = pd.to_datetime(p["date"]).dt.date

    merged = pd.merge(p, s, left_on="date", right_on="Day", how="inner").drop(columns=["Day"])
    merged.to_csv(args.out, index=False, encoding="utf-8")
    print(f"Merged features -> {args.out} ({len(merged)} rows)")

if __name__ == "__main__":
    main()
