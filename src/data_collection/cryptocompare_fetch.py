import os, argparse, csv, time, requests
from datetime import datetime, timedelta
from pathlib import Path
from ..config import RAW

BASE = "https://min-api.cryptocompare.com/data/v2/histoday"

def fetch_prices(days: int = 2000, fsym: str = "BTC", tsym: str = "USD", api_key: str | None = None):
    params = {"fsym": fsym, "tsym": tsym, "limit": days}
    headers = {}
    if api_key:
        headers["authorization"] = f"Apikey {api_key}"
    r = requests.get(BASE, params=params, headers=headers, timeout=30)
    r.raise_for_status()
    j = r.json()
    if j.get("Response") != "Success":
        raise RuntimeError(f"API error: {j}")
    rows = []
    for d in j["Data"]["Data"]:
        ts = datetime.utcfromtimestamp(d["time"]).date().isoformat()
        rows.append({
            "date": ts,
            "price": d.get("close"),
            "open": d.get("open"),
            "high": d.get("high"),
            "low": d.get("low"),
            "total_volume": d.get("volumeto"),
            "market_cap": d.get("conversionType", "unknown")  # placeholder (API historic cap not always present)
        })
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=2000)
    ap.add_argument("--outfile", type=Path, default=RAW / "bitcoin_prices.csv")
    ap.add_argument("--fsym", default="BTC")
    ap.add_argument("--tsym", default="USD")
    args = ap.parse_args()

    api_key = os.getenv("CRYPTOCOMPARE_API_KEY")
    rows = fetch_prices(days=args.days, fsym=args.fsym, tsym=args.tsym, api_key=api_key)

    args.outfile.parent.mkdir(parents=True, exist_ok=True)
    with open(args.outfile, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["date","price","open","high","low","total_volume","market_cap"])
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows)} rows -> {args.outfile}")

if __name__ == "__main__":
    main()
