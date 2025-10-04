import argparse, pandas as pd
from dateutil import parser as dateparser

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True, help="CSV containing at least [score,date,compound,neg,neu,pos]")
    ap.add_argument("--out", dest="out", required=True)
    ap.add_argument("--date_fmt", default="%d/%m/%Y %H:%M", help="format of 'date' column if not ISO")
    args = ap.parse_args()

    df = pd.read_csv(args.inp)
    # Parse date; try provided fmt then fallback
    try:
        df["date"] = pd.to_datetime(df["date"], format=args.date_fmt)
    except Exception:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])

    # Weighted daily averages using 'score' as weights
    def wavg(g, col):
        w = g["score"].clip(lower=1)  # avoid /0; treat missing/0 as 1
        return (g[col] * w).sum() / w.sum()

    grouped = (df
        .groupby(pd.Grouper(key="date", freq="D"))
        .apply(lambda g: pd.Series({
            "compound": wavg(g, "compound"),
            "neg": wavg(g, "neg"),
            "neu": wavg(g, "neu"),
            "pos": wavg(g, "pos"),
            "count": len(g)
        }))
        .reset_index()
    )
    grouped.rename(columns={"date": "Day"}, inplace=True)
    grouped.to_csv(args.out, index=False, encoding="utf-8")
    print(f"Daily sentiment -> {args.out} ({len(grouped)} days)")

if __name__ == "__main__":
    main()
