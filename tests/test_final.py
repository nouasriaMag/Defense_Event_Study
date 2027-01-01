import bisect

import numpy as np
import pandas as pd
import pytest

from contract_surprise import final
from contract_surprise.events import trading_days
from contract_surprise.study import GAP, random_days
from contract_surprise.surprise import HOLDOUT_START


@pytest.fixture(autouse=True)
def no_real_prices(monkeypatch):
    def refuse(*args, **kwargs):
        raise AssertionError("a test tried to read real prices")
    monkeypatch.setattr(final, "load_prices", refuse)


def test_without_the_flag_it_rehearses_and_saves_nothing(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(final, "RESULTS", tmp_path / "final.json")
    final.main([])
    assert "REHEARSAL" in capsys.readouterr().out and not list(tmp_path.iterdir())


def test_it_cannot_be_run_twice(monkeypatch, tmp_path):
    (tmp_path / "final.json").write_text("{}")
    monkeypatch.setattr(final, "RESULTS", tmp_path / "final.json")
    with pytest.raises(SystemExit, match="only one"):
        final.main([final.FLAG])


def test_unknown_arguments_do_not_open_the_holdout():
    with pytest.raises(SystemExit):
        final.main(["--open"])


def test_only_holdout_events_are_used_with_the_published_counts():
    table, answer, trades, dropped = final.evaluate(final.fake_prices(trading_days()), trading_days())
    main = table[(table.set == "main") & (table.benchmark == "ITA")]
    assert main.n.tolist() == [21, 21, 18] and list(answer.index) == ["before", "reaction", "after"]
    e = pd.read_csv("data/event_list.csv")
    assert 0 < trades.trades[0] <= (e.big & e.holdout).sum() and not dropped


@pytest.mark.parametrize("window", list(GAP))
def test_random_days_stay_in_the_holdout(window):
    calendar = trading_days()
    first = bisect.bisect_left(calendar, HOLDOUT_START)
    real = [first + 5, first + 100, first + 300]
    rows = random_days(np.random.default_rng(0), real, calendar, window, GAP[window], 2000, first)
    assert rows.min() >= first and rows.max() < len(calendar)
    assert all(sorted(calendar[d][:4] for d in r) == ["2025", "2025", "2026"] for r in rows)
