"""Build the event list and apply the overlap rules of METHODOLOGY.md. Reads no prices.

Only the trading dates are read from the price files.
"""
import bisect

import pandas as pd

from .surprise import HOLDOUT_START, add_surprise, main_test

CUTOFF = 0.005  # fixed on 2026-12-31, before any returns were computed
WINDOWS = {"before": (-5, -1), "reaction": (0, 0), "after": (1, 20)}
SMALL = ["KTOS", "AVAV"]
EXCLUDED_AWARDS = ["is_modification", "is_existing_contract", "is_ceiling", "is_shared"]


def trading_days():
    return pd.read_csv("data/prices/SPY.csv", usecols=["date"]).date.tolist()


def day0_index(calendar, announced):
    """Position of the first session after an announcement made at about 5 p.m. ET."""
    return bisect.bisect_right(calendar, announced)


def build_events(contracts, calendar):
    """One event per company and day 0, adding up its new contracts."""
    df = contracts.assign(day0=[day0_index(calendar, d) for d in contracts.date])
    return df.groupby(["ticker", "day0"], as_index=False).agg(
        announced=("date", "max"), value=("value", "sum"), surprise=("surprise", "sum"),
        contracts=("value", "size"), stale_revenue=("stale_revenue", "any"))


def large_excluded(matched, revenue, calendar):
    """Day 0 of every award left out of the main test that is itself at least CUTOFF of revenue."""
    df = matched[matched[EXCLUDED_AWARDS].any(axis=1) & ~matched.is_notice].copy()
    df["value"] = df.own_value.fillna(df.value).fillna(df.ceiling_value)
    df = add_surprise(df[df.value > 0], revenue)
    df = df[df.surprise >= CUTOFF]
    return {t: {day0_index(calendar, d) for d in g.date} for t, g in df.groupby("ticker")}


def hit(days, day0, window):
    """True if any of `days` other than day0 itself (unless the window is day 0) is in the window."""
    low, high = WINDOWS[window]
    return any(day0 + k in days for k in range(low, high + 1))


def mark(events, excluded, calendar):
    """Add, for each window: complete, clean (no other big event), mixed (large excluded award)."""
    big = {t: set(g.day0) for t, g in events[events.surprise >= CUTOFF].groupby("ticker")}
    end = bisect.bisect_left(calendar, HOLDOUT_START)  # first holdout session
    out = events.copy()
    out["big"] = out.surprise >= CUTOFF
    out["group"] = ["small" if t in SMALL else "large" for t in out.ticker]
    out["holdout"] = out.day0 >= end
    for w, (low, high) in WINDOWS.items():
        limit = [len(calendar) if h else end for h in out.holdout]
        out[f"{w}_complete"] = [d + low >= 1 and d + high < n for d, n in zip(out.day0, limit)]
        out[f"{w}_clean"] = [w == "reaction" or not hit(big.get(t, set()), d, w)
                             for t, d in zip(out.ticker, out.day0)]
        out[f"{w}_mixed"] = [hit(excluded.get(t, set()), d, w) for t, d in zip(out.ticker, out.day0)]
    out["day0_date"] = [calendar[d] if d < len(calendar) else "" for d in out.day0]
    return out


def survivors(events):
    """How many big events before the holdout are usable in each window."""
    e = events[events.big & ~events.holdout]
    rows = {}
    for name, g in [("ALL", e), *e.groupby("group"), *e.groupby("ticker")]:
        rows[name] = {"events": len(g)}
        for w in WINDOWS:
            ok = g[g[f"{w}_complete"] & g[f"{w}_clean"]]
            rows[name][w] = len(ok)
            rows[name][f"{w}, no excluded award"] = int((~ok[f"{w}_mixed"]).sum())
    return pd.DataFrame(rows).T


def main():
    matched, revenue = pd.read_csv("data/matched.csv"), pd.read_csv("data/revenue.csv")
    calendar = trading_days()
    contracts = add_surprise(main_test(matched), revenue)
    events = mark(build_events(contracts, calendar), large_excluded(matched, revenue, calendar), calendar)
    events.to_csv("data/event_list.csv", index=False)
    print(f"cutoff {CUTOFF:.1%}, events before {HOLDOUT_START}: "
          f"{(~events.holdout).sum()}, big: {(events.big & ~events.holdout).sum()}")
    print(survivors(events).to_string())
    big = events[events.big & ~events.holdout]
    print("cut off by the holdout:", {w: int((~big[f"{w}_complete"]).sum()) for w in WINDOWS})
    print("big events with stale revenue:", int(big.stale_revenue.sum()))


if __name__ == "__main__":
    main()
