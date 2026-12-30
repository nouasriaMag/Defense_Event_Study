import pandas as pd

from contract_surprise.prices import problems


def test_problems_are_reported_not_hidden():
    df = pd.DataFrame({"date": ["2020-01-02", "2020-01-02"], "open": [1, 0], "close": [1, None],
                       "adjOpen": [1, 1], "adjClose": [1, 1]})
    assert problems(df, ["2020-01-02", "2020-01-03"]) == {
        "duplicates": 1, "blanks": 1, "not_positive": 1, "missing_sessions": 1, "extra_sessions": 0}
