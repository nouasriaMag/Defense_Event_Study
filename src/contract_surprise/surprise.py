"""Surprise score = contract value / latest annual revenue published before the announcement.

Counts events only. This module never reads prices.
"""
import pandas as pd

from .revenue import known_revenue

THRESHOLDS = [0, 0.001, 0.0025, 0.005, 0.01, 0.02, 0.05]
HOLDOUT_START = "2024-12-31"  # proposed: the latest two years, to be fixed in METHODOLOGY.md
EXCLUDED = ["is_modification", "is_existing_contract", "is_ceiling", "is_shared", "is_notice",
            "is_repeat"]


def main_test(df):
    """New contracts won by one company, with a stated value above zero."""
    return df[~df[EXCLUDED].any(axis=1) & (df.value > 0)]


def add_surprise(df, revenue):
    tables = {t: g for t, g in revenue.groupby("ticker")}
    known = [known_revenue(tables[t], d) for t, d in zip(df.ticker, df.date)]
    return df.assign(revenue=[None if k is None else k.revenue for k in known],
                     revenue_filed=[None if k is None else k.filed for k in known],
                     surprise=[None if k is None else v / k.revenue for k, v in zip(known, df.value)])


def company_days(df):
    """One event per company and announcement date, adding up its contracts that day."""
    return df.groupby(["ticker", "date"], as_index=False).agg(
        value=("value", "sum"), surprise=("surprise", "sum"), contracts=("value", "size"),
        stale_revenue=("stale_revenue", "any"))


def counts(df):
    return pd.DataFrame({f">={t:.2%}": df[df.surprise >= t].groupby("ticker").size()
                         for t in THRESHOLDS}).fillna(0).astype(int)


def main():
    df = pd.read_csv("data/matched.csv")
    print("rows", len(df), "->", end=" ")
    for name in EXCLUDED:
        df = df[~df[name]]
        print(f"not {name}: {len(df)}", end=" -> ")
    df = main_test(df)
    print("with a value:", len(df))
    df = add_surprise(df, pd.read_csv("data/revenue.csv"))
    print("no published revenue:", df.surprise.isna().sum())
    df.to_csv("data/events.csv", index=False)
    before = df[df.date < HOLDOUT_START]
    for title, part in (("contracts", before), ("company-days", company_days(before))):
        table = counts(part)
        table.loc["ALL"] = table.sum()
        print(f"\n{title} before {HOLDOUT_START}\n{table.to_string()}")
    days = company_days(before)
    print("\nof which in merger periods:", {f">={t:.2%}": int((days.surprise[days.stale_revenue] >= t).sum())
                                         for t in THRESHOLDS})


if __name__ == "__main__":
    main()
