import inspect

import pandas as pd

from contract_surprise import surprise
from contract_surprise.surprise import EXCLUDED, add_surprise, company_days, main_test


def row(**kw):
    return {"ticker": "LMT", "date": "2020-02-10", "value": 10.0, "stale_revenue": False,
            **{e: False for e in EXCLUDED}, **kw}


REVENUE = pd.DataFrame({"ticker": ["LMT", "LMT"], "period_end": ["2018-12-31", "2019-12-31"],
                        "filed": ["2019-02-10", "2020-02-10"], "revenue": [100, 200]})


def test_main_test_keeps_only_new_solo_contracts():
    rows = [row()] + [row(**{e: True}) for e in EXCLUDED] + [row(value=None), row(value=0.0)]
    assert len(main_test(pd.DataFrame(rows))) == 1


def test_surprise_uses_only_revenue_filed_before_the_announcement():
    df = add_surprise(pd.DataFrame([row(), row(date="2020-02-11")]), REVENUE)
    assert df.surprise.tolist() == [0.1, 0.05]
    assert (df.revenue_filed < df.date).all()


def test_same_day_contracts_become_one_event():
    df = add_surprise(pd.DataFrame([row(), row(value=30.0)]), REVENUE)
    days = company_days(df)
    assert len(days) == 1 and days.surprise[0] == 0.4 and days.contracts[0] == 2


def test_module_never_reads_prices():
    assert "data/prices" not in inspect.getsource(surprise)
