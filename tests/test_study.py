from itertools import combinations

import numpy as np
import pandas as pd
import pytest

from contract_surprise import study
from contract_surprise.study import (GAP, holm, p_value, random_days, spaced_sets, verdicts, window_sums)

DAYS = [str(d.date()) for d in pd.bdate_range("2021-01-01", "2023-12-29")]


def test_window_sums_by_hand():
    x = np.arange(40.0)
    assert window_sums(x, "before")[10] == 5 + 6 + 7 + 8 + 9
    assert window_sums(x, "reaction")[10] == 10
    assert window_sums(x, "after")[10] == sum(range(11, 31))
    assert np.isnan(window_sums(x, "before")[4]) and np.isnan(window_sums(x, "after")[20])
    assert not np.isnan(window_sums(x, "after")[19])


def test_spaced_sets_are_all_equally_likely():
    rows = spaced_sets(np.random.default_rng(0), 60_000, 9, 3, 3)
    valid = [c for c in combinations(range(9), 3) if c[1] - c[0] >= 3 and c[2] - c[1] >= 3]
    seen = pd.Series(list(map(tuple, rows))).value_counts()
    assert set(seen.index) == set(valid)
    assert (abs(seen / 60_000 - 1 / len(valid)) < 0.01).all()


@pytest.mark.parametrize("window", ["before", "reaction", "after"])
def test_random_days_keep_year_spacing_and_stay_inside(window):
    real = [30, 80, 250, 290, 600, 700]
    rows = random_days(np.random.default_rng(1), real, DAYS, window, GAP[window], 500)
    year = lambda d: sorted(DAYS[i][:4] for i in d)
    assert rows.shape == (500, 6) and all(year(r) == year(real) for r in rows)
    assert (np.diff(rows, axis=1) >= GAP[window]).all()
    low, high = study.WINDOWS[window]
    assert rows.min() + low >= 1 and rows.max() + high < len(DAYS)


def test_p_value_is_two_sided_around_the_centre():
    random = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
    assert p_value(5, random) == p_value(1, random) == 3 / 6
    assert p_value(3, random) == 1 and p_value(9, random) == 1 / 6


def test_missing_prices_stop_the_test_instead_of_looking_significant():
    with pytest.raises(ValueError):
        p_value(1.0, np.array([1.0, np.nan]))


def test_holm():
    assert holm([0.01, 0.04, 0.03]).round(4).tolist() == [0.03, 0.06, 0.06]


def test_verdict_needs_both_conditions():
    def table(p, spy):
        return pd.DataFrame([{"set": "main", "benchmark": b, "window": w, "p": p, "average": a, "random_centre": 0.0}
                             for b, a in (("ITA", 1.0), ("SPY", spy)) for w in study.WINDOWS])
    assert set(verdicts(table(0.001, 1.0)).verdict) == {"yes"}
    assert set(verdicts(table(0.001, -1.0)).verdict) == {"no"}
    assert set(verdicts(table(0.04, 1.0)).verdict) == {"no"}
