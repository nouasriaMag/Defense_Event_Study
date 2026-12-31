import pandas as pd
import pytest

from contract_surprise.match import is_stale, load_mapping, lookup, normalize, one_row_per_company


@pytest.fixture
def mapping(tmp_path):
    p = tmp_path / "m.csv"
    p.write_text("name,ticker,start,end,note\n"
                 "Sikorsky Aircraft Corp.,RTX,,2015-11-05,\n"
                 "Sikorsky Aircraft Corp.,LMT,2015-11-06,,\n")
    return load_mapping(p)


def test_normalize():
    assert normalize("Lockheed Martin Corp.") == normalize("Lockheed-Martin Corporation")


def test_owner_depends_on_date(mapping):
    assert lookup(mapping, "Sikorsky Aircraft Co.", "2015-11-05") == "RTX"
    assert lookup(mapping, "Sikorsky Aircraft Co.", "2015-11-06") == "LMT"


def test_similar_name_is_not_guessed(mapping):
    assert lookup(mapping, "Sikorsky Support Services", "2020-01-01") is None


def test_explode_keeps_own_values():
    df = pd.DataFrame([{"company": "A | B", "contract_number": "N1 | N2", "own_values": "5 | 7", "value": ""}])
    assert one_row_per_company(df)[["company", "own_value"]].values.tolist() == [["A", "5"], ["B", "7"]]


def test_shipped_mapping_has_no_overlaps():
    m = load_mapping()
    for key, rows in m.items():
        for day in {r["start"] for r in rows} | {r["end"] for r in rows} | {"2014-07-01", "2026-12-23"}:
            if day:
                lookup(m, key, day)


def test_stale_period_ends_when_new_revenue_becomes_usable():
    periods = pd.read_csv("config/stale_revenue.csv", dtype=str)
    revenue = pd.read_csv("data/revenue.csv", dtype=str)
    for p in periods.itertuples():
        filed = revenue[(revenue.ticker == p.ticker) & (revenue.filed > p.start)].filed
        later = sorted(filed)
        assert p.end in later
        assert is_stale(periods, p.ticker, p.start) and is_stale(periods, p.ticker, p.end)
        day_after = str((pd.Timestamp(p.end) + pd.Timedelta(days=1)).date())
        assert not is_stale(periods, p.ticker, day_after)
    assert not is_stale(periods, "LMT", "2020-06-01")


def test_every_purchase_date_has_a_source():
    m = pd.read_csv("config/subsidiaries.csv", dtype=str, keep_default_na=False)
    assert (m[(m.start != "") & (m.ticker != "NONE")].source.str.startswith("https://")).all()
