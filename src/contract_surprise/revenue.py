"""Annual revenue from SEC filings, with the date each figure became public."""
import os
import time

import pandas as pd
import requests

CIK = {"LMT": 936468, "RTX": 101829, "NOC": 1133421, "GD": 40533,
       "HII": 1501585, "KTOS": 1069258, "AVAV": 1368622}
NAME = {"LMT": "LOCKHEED", "RTX": "RTX", "NOC": "NORTHROP", "GD": "GENERAL DYNAMICS",
        "HII": "HUNTINGTON", "KTOS": "KRATOS", "AVAV": "AEROVIRONMENT"}
TAGS = ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax",
        "RevenueFromContractWithCustomerIncludingAssessedTax", "SalesRevenueNet"]


def annual_revenue(facts):
    """Full-year revenue rows from 10-Ks: period end, first filing date, value."""
    rows = []
    for tag in TAGS:
        for f in facts["facts"]["us-gaap"].get(tag, {}).get("units", {}).get("USD", []):
            days = (pd.Timestamp(f["end"]) - pd.Timestamp(f["start"])).days
            if f["form"] == "10-K" and 350 <= days <= 380:
                rows.append({"period_end": f["end"], "filed": f["filed"],
                             "revenue": f["val"], "tag": tag, "accession": f["accn"]})
    df = pd.DataFrame(rows)
    # A filing can tag a small sub-item as revenue; the company total is the largest.
    df = df.sort_values("revenue").groupby(["period_end", "filed"], as_index=False).last()
    return df.sort_values(["period_end", "filed"]).drop_duplicates("period_end")


def known_revenue(table, day):
    """Latest annual revenue filed strictly before `day`, or None."""
    known = table[table.filed < day]
    return None if known.empty else known.sort_values("period_end").iloc[-1]


def main():
    contact = os.environ.get("SEC_CONTACT")
    if not contact:
        raise SystemExit("Set SEC_CONTACT='Your Name you@example.com' (the SEC requires it)")
    tables = []
    for ticker, cik in CIK.items():
        r = requests.get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json",
                         headers={"User-Agent": contact}, timeout=60)
        r.raise_for_status()
        facts = r.json()
        if NAME[ticker] not in facts["entityName"].upper():
            raise SystemExit(f"CIK for {ticker} returned {facts['entityName']}")
        tables.append(annual_revenue(facts).assign(ticker=ticker))
        time.sleep(1)
    out = pd.concat(tables)
    out.to_csv("data/revenue.csv", index=False)
    print(out.groupby("ticker").agg(years=("period_end", "size"), first=("filed", "min")))


if __name__ == "__main__":
    main()
