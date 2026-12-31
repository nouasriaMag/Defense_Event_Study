import inspect

import pandas as pd

from contract_surprise import events
from contract_surprise.events import CUTOFF, build_events, day0_index, mark

DAYS = [str(d.date()) for d in pd.bdate_range("2024-09-02", "2025-03-31")]


def frame(rows):
    return pd.DataFrame([{"ticker": t, "date": d, "value": 1.0, "surprise": s, "stale_revenue": False}
                         for t, d, s in rows])


def marked(rows, excluded=None):
    return mark(build_events(frame(rows), DAYS), excluded or {}, DAYS)


def test_day0_is_the_next_session_even_over_a_weekend():
    assert DAYS[day0_index(DAYS, "2024-09-05")] == "2024-09-06"
    assert DAYS[day0_index(DAYS, "2024-09-06")] == "2024-09-09"


def test_same_day_contracts_add_up_to_one_event():
    e = marked([("LMT", "2024-10-01", 0.003), ("LMT", "2024-10-01", 0.003)])
    assert len(e) == 1 and e.big[0]


def test_overlap_rule():
    e = marked([("LMT", DAYS[20], 0.01), ("LMT", DAYS[23], 0.01), ("GD", DAYS[22], 0.01)])
    first, second = e[e.ticker == "LMT"].to_dict("records")
    assert not first["after_clean"] and first["before_clean"]
    assert second["after_clean"] and not second["before_clean"]
    assert first["reaction_clean"] and second["reaction_clean"]
    assert e[e.ticker == "GD"][["before_clean", "after_clean"]].all(axis=None)


def test_window_edges():
    for gap, clean in ((20, False), (21, True)):
        assert marked([("LMT", DAYS[10], 0.01), ("LMT", DAYS[10 + gap], 0.01)]).after_clean[0] == clean
    for gap, clean in ((5, False), (6, True)):
        assert marked([("LMT", DAYS[10], 0.01), ("LMT", DAYS[10 + gap], 0.01)]).before_clean[1] == clean


def test_small_events_do_not_block_big_ones():
    assert marked([("LMT", DAYS[20], 0.01), ("LMT", DAYS[23], CUTOFF / 2)]).after_clean[0]


def test_development_windows_never_touch_the_holdout():
    e = marked([("LMT", "2024-12-10", 0.01), ("GD", "2024-12-30", 0.01)])
    lmt, gd = e[e.ticker == "LMT"].iloc[0], e[e.ticker == "GD"].iloc[0]
    assert not lmt.holdout and lmt.reaction_complete and not lmt.after_complete
    assert gd.holdout


def test_large_excluded_award_is_marked_in_its_window_only():
    e = marked([("LMT", DAYS[20], 0.01)], {"LMT": {24}})
    assert e.after_mixed[0] and not e.before_mixed[0] and not e.reaction_mixed[0]


def test_no_prices_are_read():
    assert 'usecols=["date"]' in inspect.getsource(events.trading_days)
    assert "adjClose" not in inspect.getsource(events)
