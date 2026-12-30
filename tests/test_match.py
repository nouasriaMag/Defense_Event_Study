import pandas as pd
import pytest

from contract_surprise.match import load_mapping, lookup, normalize, one_row_per_company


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
    df = pd.DataFrame([{"company": "A | B", "own_values": "5 | 7", "value": ""}])
    assert one_row_per_company(df)[["company", "own_value"]].values.tolist() == [["A", "5"], ["B", "7"]]


def test_shipped_mapping_has_no_overlaps():
    m = load_mapping()
    for key, g in m.groupby("key"):
        for day in set(g.start) | set(g.end) | {"2014-07-01", "2026-12-23"}:
            if day:
                lookup(m, key, day)
