from contract_surprise.revenue import annual_revenue, known_revenue


def fact(start, end, filed, val, form="10-K"):
    return {"start": start, "end": end, "filed": filed, "val": val, "form": form, "accn": "x"}


FACTS = {"facts": {"us-gaap": {"Revenues": {"units": {"USD": [
    fact("2018-01-01", "2018-12-31", "2019-02-10", 100),
    fact("2019-01-01", "2019-12-31", "2020-02-10", 200),
    fact("2018-01-01", "2018-12-31", "2020-02-10", 999),
    fact("2019-10-01", "2019-12-31", "2020-02-10", 50),
]}}}}}


def test_no_future_revenue():
    t = annual_revenue(FACTS)
    assert known_revenue(t, "2019-02-10") is None
    assert known_revenue(t, "2020-02-10").revenue == 100
    assert known_revenue(t, "2020-02-11").revenue == 200


def test_first_published_figure_wins_over_later_restatement():
    t = annual_revenue(FACTS)
    assert t[t.period_end == "2018-12-31"].revenue.tolist() == [100]
