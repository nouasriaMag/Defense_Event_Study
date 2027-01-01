"""Phase 5: buy after each big surprise and sell 20 sessions later, with costs. Rules in METHODOLOGY.md."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

from .events import trading_days
from .loader import load_prices
from .study import LARGE, SMALL, bootstrap, interval
from .surprise import HOLDOUT_START

HOLD = 20  # sold at the close of day +20
COST = {**{t: 0.001 for t in LARGE}, **{t: 0.003 for t in SMALL}}  # each way
BENCHMARK = "ITA"


def choose_trades(events, sessions):
    """Events that are traded: the stock is not already held, and the sale fits in the period."""
    chosen = []
    for _, group in events.sort_values("day0").groupby("ticker"):
        free_from = 0  # first session when the stock is no longer held
        for i, day0 in zip(group.index, group.day0):
            if day0 >= free_from and day0 + HOLD < sessions:
                chosen.append(i)
                free_from = day0 + HOLD + 1
    return events.loc[sorted(chosen)]


def trade_returns(trades, opens, closes):
    """Gross and net return of each trade, and the ITA return over the same days."""
    def held(ticker, day0):
        return closes[ticker][day0 + HOLD] / opens[ticker][day0]
    gross = np.array([held(t, d) for t, d in zip(trades.ticker, trades.day0)])
    ita = np.array([held(BENCHMARK, d) for d in trades.day0])
    cost = trades.ticker.map(COST).to_numpy()
    out = trades[["ticker", "group", "day0", "day0_date", "surprise"]].assign(
        gross=gross - 1, net=gross * (1 - cost) / (1 + cost) - 1, ita=ita - 1)
    return out.assign(excess=out.net - out.ita, excess_gross=out.gross - out.ita)


def summary(trades):
    """One row for all trades, each group and each company."""
    sets = [("all", trades), ("large companies", trades[trades.group == "large"]),
            ("KTOS and AVAV", trades[trades.group == "small"])]
    sets += [(t, trades[trades.ticker == t]) for t in LARGE + SMALL]
    rows = []
    for name, x in sets:
        if len(x) < 2:
            rows.append({"set": name, "trades": len(x)})
            continue
        rows.append({"set": name, "trades": len(x), "gross": x.gross.mean(), "net": x.net.mean(), "ita": x.ita.mean(),
                     "excess": x.excess.mean(), "interval": interval(bootstrap(x.excess, f"backtest {name}")),
                     "excess_before_costs": x.excess_gross.mean(), "median_excess": x.excess.median(),
                     "beat_ita": float((x.excess > 0).mean())})
    return pd.DataFrame(rows)


def main():
    calendar = [d for d in trading_days() if d < HOLDOUT_START]
    tickers = LARGE + SMALL + [BENCHMARK]
    opens, closes = ({t: load_prices(t, price=p).reindex(calendar).to_numpy() for t in tickers}
                     for p in ("open", "close"))
    events = pd.read_csv("data/event_list.csv")
    events = events[events.big & ~events.holdout]
    trades = trade_returns(choose_trades(events, len(calendar)), opens, closes)
    missing = trades[trades.excess.isna()]
    trades = trades.drop(missing.index)
    table = summary(trades)
    out = Path("data/results")
    table.to_json(out / "phase5_backtest.json", orient="records", indent=1)
    trades.to_csv(out / "phase5_trades.csv", index=False, float_format="%.6f")
    print(f"{len(events)} big events, {len(trades)} traded, {len(missing)} dropped for missing prices "
          f"{json.dumps(missing.day0_date.tolist())}")
    print(table.to_string(float_format=lambda x: f"{x:.4f}"))
    main_interval = table.interval[0]
    print("edge:", "yes" if main_interval[0] > 0 else "no")


if __name__ == "__main__":
    main()
