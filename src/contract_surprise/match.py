"""Attach tickers to awards using config/subsidiaries.csv. Exact names only, no guessing."""
import re

import pandas as pd

from .parse import number_type

END_WORDS = {"inc", "incorporated", "llc", "corp", "corporation", "co", "company", "lp", "llp", "ltd"}
# Names containing these words but missing from the mapping file are listed for review.
HINTS = re.compile(
    r"lockheed|sikorsky|raytheon|rtx|pratt|whitney|collins|goodrich|hamilton sund|united tech|"
    r"northrop|grumman|orbital|alliant tech|general dynamics|gulfstream|electric boat|bath iron|"
    r"nassco|csra|bluehalo|blue halo|huntington|ingalls|newport news ship|alion|kratos|"
    r"aerovironment|arcturus", re.I)


def normalize(name):
    """Lower case, no punctuation, no trailing Inc/Corp/etc."""
    name = name.lower().replace("-", " ").replace("&", " and ")
    words = re.sub(r"[^a-z0-9/ ]", "", name).split()
    if words and words[0] == "the":
        words = words[1:]
    while words and words[-1] in END_WORDS:
        words.pop()
    return " ".join(words)


def load_mapping(path="config/subsidiaries.csv"):
    m = pd.read_csv(path, dtype=str, keep_default_na=False)
    mapping = {}
    for row in m.to_dict("records"):
        mapping.setdefault(normalize(row["name"]), []).append(row)
    return mapping


def lookup(mapping, name, day):
    """Return the ticker owning this name on that date, or None. Dates are inclusive."""
    hits = [m for m in mapping.get(normalize(name), [])
            if (not m["start"] or m["start"] <= day) and (not m["end"] or day <= m["end"])]
    if len(hits) > 1:
        raise ValueError(f"{name} on {day} matches several mapping rows")
    return hits[0]["ticker"] if hits else None


def is_stale(periods, ticker, day):
    """True if a merger made the latest published revenue misleading. Dates are inclusive."""
    return bool(((periods.ticker == ticker) & (periods.start <= day) & (day <= periods.end)).any())


def one_row_per_company(awards):
    rows = []
    for a in awards.to_dict("records"):
        names, values = a["company"].split(" | "), str(a["own_values"]).split(" | ")
        numbers = a["contract_number"].split(" | ")
        if len(values) != len(names):
            values = [""] * len(names)
        if len(numbers) != len(names):
            numbers = numbers[:1] * len(names)
        for name, own, number in zip(names, values, numbers):
            rows.append({**a, "company": name, "own_value": own, "contract_number": number})
    return pd.DataFrame(rows)


def comparable(df):
    """Rows where the same contract number should appear once. Modifications and orders reuse the number of
    their contract, so they are left out unless the order has a number of its own."""
    is_true = {c: df[c].astype(str) == "True" for c in ("is_modification", "is_existing_contract", "is_notice")}
    own_number = ~is_true["is_existing_contract"] | (df.contract_number.map(number_type) == "F")
    return (df.contract_number != "") & ~is_true["is_modification"] & ~is_true["is_notice"] & own_number


def mark_repeats(df):
    """Only the first announcement of a contract counts. Needs the same company and contract number.

    is_repeat: announced earlier with the same amount.
    is_later: announced earlier, only with other amounts. Becomes an action under an existing contract."""
    amount = df.own_value.where(df.own_value != "", df.value).where(lambda v: v != "", df.ceiling_value)
    d = df.assign(amount=amount)[comparable(df) & (amount != "")]
    first = d.groupby(["ticker", "contract_number", "amount"]).date.transform("min")
    repeat = (d.date > first).reindex(df.index, fill_value=False)
    later = (d.date > d.groupby(["ticker", "contract_number"]).date.transform("min")).reindex(
        df.index, fill_value=False)
    existing = df.is_existing_contract.astype(str) == "True"
    later &= ~repeat & ~existing
    return df.assign(is_repeat=repeat, is_later=later, is_existing_contract=existing | later)


def main():
    awards = pd.read_csv("data/contracts.csv", dtype=str, keep_default_na=False)
    mapping = load_mapping()
    df = one_row_per_company(awards)
    df["ticker"] = [lookup(mapping, n, d) for n, d in zip(df.company, df.date)]
    periods = pd.read_csv("config/stale_revenue.csv", dtype=str)
    df["stale_revenue"] = [is_stale(periods, t, d) for t, d in zip(df.ticker, df.date)]
    known = mark_repeats(df[df.ticker.notna()])
    known[known.ticker != "NONE"].drop(columns="own_values").to_csv("data/matched.csv", index=False)

    lag = (pd.to_datetime(known.date) - pd.to_datetime(known.awarded_date.replace("", None))).dt.days
    odd = known[(lag < 0) | (lag > 120)]
    odd[["date", "awarded_date", "ticker", "article_id", "text"]].to_csv(
        "data/logs/awarded_date_odd.csv", index=False)

    rest = df[df.ticker.isna()].copy()
    rest["key"] = rest.company.map(normalize)
    names = rest.groupby("key").agg(example=("company", "first"), awards=("key", "size"),
                                    first=("date", "min"), last=("date", "max"))
    names["looks_related"] = [bool(HINTS.search(e)) for e in names.example]
    names.sort_values(["looks_related", "awards"], ascending=False).to_csv("data/unmatched_names.csv")
    print(f"{len(df)} company-award rows")
    print(known.ticker.value_counts().to_string())
    print(f"{known.stale_revenue.sum()} rows flagged stale_revenue (kept, not dropped)")
    print(f"{known.is_repeat.sum()} rows announce a contract again with the same amount")
    print(f"{known.is_later.sum()} rows announce a contract again with another amount")
    print(f"{len(names)} unmatched names, {names.looks_related.sum()} look related")


if __name__ == "__main__":
    main()
