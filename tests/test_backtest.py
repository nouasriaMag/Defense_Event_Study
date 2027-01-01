import numpy as np
import pandas as pd
import pytest

from contract_surprise.backtest import COST, HOLD, choose_trades, summary, trade_returns
from contract_surprise.events import trading_days
from contract_surprise.study import LARGE, SMALL
from contract_surprise.surprise import HOLDOUT_START


def events(rows):
    return pd.DataFrame([{"ticker": t, "day0": d, "day0_date": str(d), "surprise": 0.01,
                          "group": "small" if t in SMALL else "large"} for t, d in rows])


def test_a_stock_already_held_is_not_bought_again():
    e = events([("LMT", 10), ("LMT", 30), ("LMT", 31), ("GD", 15), ("LMT", 51), ("LMT", 52)])
    assert choose_trades(e, 200)[["ticker", "day0"]].values.tolist() == [["LMT", 10], ["LMT", 31], ["GD", 15], ["LMT", 52]]


def test_order_of_the_list_does_not_matter():
    assert choose_trades(events([("LMT", 30), ("LMT", 10)]), 200).day0.tolist() == [10]


def test_a_trade_must_end_before_the_period_does():
    assert choose_trades(events([("LMT", 79), ("GD", 80)]), 100).day0.tolist() == [79]


def test_returns_by_hand_from_open_to_close_with_costs():
    opens = {t: np.full(40, 100.0) for t in ("LMT", "KTOS", "ITA")}
    closes = {t: np.full(40, 1.0) for t in opens}  # wrong day would give a huge loss
    closes["LMT"][5 + HOLD], closes["KTOS"][5 + HOLD], closes["ITA"][5 + HOLD] = 110, 110, 104
    lmt, ktos = trade_returns(events([("LMT", 5), ("KTOS", 5)]), opens, closes).to_dict("records")
    assert lmt["gross"] == pytest.approx(0.10) and lmt["ita"] == pytest.approx(0.04)
    assert lmt["net"] == pytest.approx(110 * 0.999 / (100 * 1.001) - 1)
    assert ktos["net"] == pytest.approx(110 * 0.997 / (100 * 1.003) - 1)
    assert lmt["excess"] == pytest.approx(lmt["net"] - 0.04)


def test_costs_match_the_methodology():
    assert {COST[t] for t in LARGE} == {0.001} and {COST[t] for t in SMALL} == {0.003}


def fake(rng, sessions, edge_days=None):
    """Random prices. With edge_days, each of those (ticker, day 0) gains 5% while held."""
    opens, closes = {}, {}
    for t in LARGE + SMALL + ["ITA"]:
        step = rng.normal(0, 0.012, sessions)
        for name, d in edge_days or []:
            if name == t:
                step[d + 1:d + HOLD + 1] += 0.05 / HOLD
        closes[t] = 100 * np.exp(np.cumsum(step))
        opens[t] = np.r_[100, closes[t][:-1]]
    return opens, closes


def test_on_fake_prices_it_finds_a_planted_edge_and_only_costs_without_one():
    sessions = len([d for d in trading_days() if d < HOLDOUT_START])
    e = pd.read_csv("data/event_list.csv")
    trades = choose_trades(e[e.big & ~e.holdout], sessions)
    rng = np.random.default_rng(0)
    planted = summary(trade_returns(trades, *fake(rng, sessions, list(zip(trades.ticker, trades.day0))))).iloc[0]
    assert planted.interval[0] > 0
    averages, edges = [], 0
    for _ in range(200):
        t = trade_returns(trades, *fake(rng, sessions))
        averages.append(t.excess.mean())
        edges += t.excess.mean() - 1.96 * t.excess.std() / len(t) ** 0.5 > 0
    assert np.mean(averages) == pytest.approx(-2 * trades.ticker.map(COST).mean(), abs=0.002)
    assert edges / 200 < 0.05
