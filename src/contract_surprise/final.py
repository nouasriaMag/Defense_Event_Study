"""The single run on the holdout (Phase 5). Without the flag, it only rehearses on fake prices.

Usage: python -m contract_surprise.final [--open-the-holdout]
"""
import bisect
import sys
from functools import partial
from pathlib import Path

import numpy as np
import pandas as pd

from .backtest import BENCHMARK, choose_trades, summary, trade_returns
from .events import trading_days
from .loader import load_prices
from .study import LARGE, SMALL, abnormal_returns, run, verdicts
from .surprise import HOLDOUT_START

FLAG = "--open-the-holdout"
RESULTS = Path("data/results/final.json")


def fake_prices(calendar, seed=0):
    """A stand-in for load_prices with random prices."""
    def load(ticker, price="close"):
        rng = np.random.default_rng([seed, *ticker.encode()])
        close = 100 * np.exp(np.cumsum(rng.normal(0, 0.015, len(calendar))))
        return pd.Series(close if price == "close" else np.r_[100, close[:-1]], index=calendar)
    return load


def evaluate(load, calendar):
    """Event study, verdicts and backtest on the holdout events."""
    first = bisect.bisect_left(calendar, HOLDOUT_START)
    lists = [pd.read_csv(f"data/{f}.csv") for f in ("event_list", "event_list_with_d", "event_list_with_later")]
    panels = {b: abnormal_returns(calendar, LARGE + SMALL, b, load) for b in ("ITA", "SPY")}
    table, dropped = run(*lists, pd.read_csv("data/events.csv"), calendar, panels, first)
    opens, closes = ({t: load(t, price=p).reindex(calendar).to_numpy() for t in LARGE + SMALL + [BENCHMARK]}
                     for p in ("open", "close"))
    events = lists[0]
    trades = trade_returns(choose_trades(events[events.big & events.holdout], len(calendar)), opens, closes)
    kept = trades[trades.excess.notna()]
    dropped += [f"backtest: {t} {d}" for t, d in trades[trades.excess.isna()][["ticker", "day0_date"]].values]
    return table, verdicts(table), summary(kept), dropped


def main(arguments):
    calendar = trading_days()
    real = arguments == [FLAG]
    if arguments and not real:
        raise SystemExit(__doc__)
    if real and RESULTS.exists():
        raise SystemExit(f"{RESULTS} exists: the final run was already made, and there is only one.")
    load = partial(load_prices, unlock_holdout=True) if real else fake_prices(calendar)
    table, answer, trades, dropped = evaluate(load, calendar)
    if real:
        table.to_json(RESULTS, orient="records", indent=1)
        answer.to_csv(RESULTS.with_name("final_verdicts.csv"))
        trades.to_json(RESULTS.with_name("final_backtest.json"), orient="records", indent=1)
    print("FINAL RUN ON THE HOLDOUT" if real else "REHEARSAL ON FAKE PRICES, these numbers mean nothing")
    for part in (answer, table, trades):
        print("\n" + part.to_string(float_format=lambda x: f"{x:.4f}"))
    print("\ndropped for missing prices:", dropped)


if __name__ == "__main__":
    main(sys.argv[1:])
