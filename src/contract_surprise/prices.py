"""Download daily prices, raw and adjusted, from Tiingo. Prints dates and counts only."""
import time
from pathlib import Path

import pandas as pd
import requests

from .settings import setting

TICKERS = ["LMT", "RTX", "NOC", "GD", "HII", "KTOS", "AVAV", "ITA", "SPY"]
START = "2013-01-01"
COLUMNS = ["date", "open", "high", "low", "close", "volume",
           "adjOpen", "adjHigh", "adjLow", "adjClose", "adjVolume", "divCash", "splitFactor"]


def problems(df, calendar):
    """Structural checks only: duplicates, blanks, non-positive prices, missing sessions."""
    prices = df[["open", "close", "adjOpen", "adjClose"]]
    return {"duplicates": int(df.date.duplicated().sum()), "blanks": int(df.isna().sum().sum()),
            "not_positive": int((prices <= 0).sum().sum()),
            "missing_sessions": len(set(calendar) - set(df.date)),
            "extra_sessions": len(set(df.date) - set(calendar))}


def main():
    headers = {"Authorization": f"Token {setting('TIINGO_API_KEY')}"}
    out = Path("data/prices")
    out.mkdir(parents=True, exist_ok=True)
    tables = {}
    for ticker in TICKERS:
        r = requests.get(f"https://api.tiingo.com/tiingo/daily/{ticker}/prices",
                         headers=headers, params={"startDate": START}, timeout=60)
        r.raise_for_status()
        df = pd.DataFrame(r.json())[COLUMNS]
        df["date"] = df.date.str[:10]
        df.to_csv(out / f"{ticker}.csv", index=False)
        tables[ticker] = df
        time.sleep(1)
    calendar = tables["SPY"].date
    for ticker, df in tables.items():
        print(ticker, df.date.min(), df.date.max(), len(df), problems(df, calendar))


if __name__ == "__main__":
    main()
