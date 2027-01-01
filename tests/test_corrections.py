"""Corrections of 2027-01-01: type D contracts, orders under them, repeats and cost-share."""
import pandas as pd
import pytest

from contract_surprise.events import new_d_contracts, with_later_announcements
from contract_surprise.match import mark_repeats
from contract_surprise.parse import contract_number, number_type, parse_award
from contract_surprise.surprise import main_test

ACTIVITY = " Army Contracting Command, Redstone Arsenal, Alabama, is the contracting activity "
EACH = " Work locations and funding will be determined with each order."


def award(rest, number=""):
    return parse_award("Acme Inc., Reston, Virginia, was awarded " + rest + (f"{ACTIVITY}({number})." if number else ""))


@pytest.mark.parametrize("ticker,date,value", [("AVAV", "2024-08-27", 990_000_000), ("GD", "2020-12-18", 4_620_000_000),
                                               ("RTX", "2017-10-04", 2_740_747_815)])
def test_named_ceilings_are_flagged_in_the_data(ticker, date, value):
    m = pd.read_csv("data/matched.csv")
    r = m[(m.ticker == ticker) & (m.date == date) & (m.value == value)]
    assert len(r) == 1 and r.is_ceiling.all() and number_type(r.contract_number.iloc[0]) == "D"


@pytest.mark.parametrize("number", ["W91CRB-24-D-0011", "W91CRB24D0011", "W91CRB\u201024\u2010D\u20100011", "W91CRB-24- D-0011"])
def test_type_d_is_a_ceiling_however_it_is_written(number):
    r = award("a $990,000,000 contract for missiles.", number)
    assert r["is_ceiling"] and not r["is_existing_contract"] and r["contract_number"] == "W91CRB-24-D-0011"


def test_type_c_is_not_a_ceiling():
    assert not award("a $990,000,000 contract for missiles.", "W91CRB-24-C-0011")["is_ceiling"]


def test_funding_set_with_each_order_is_a_ceiling_even_without_a_number():
    assert award("a $9,000,000 contract for parts." + EACH)["is_ceiling"]
    assert not award("a $9,000,000 contract. Work locations will be determined with each order.")["is_ceiling"]


@pytest.mark.parametrize("number", ["W31P4Q-24-D-0019; W31P4Q-26-F-0036", "HHM402-21-D-0016/0002"])
def test_order_under_a_d_contract_is_existing_not_a_ceiling(number):
    r = award("a $9,000,000 contract for launchers." + EACH, number)
    assert r["is_existing_contract"] and not r["is_ceiling"]


def test_new_d_contract_given_with_its_first_order_is_a_ceiling():
    r = award("a $92,000,000 indefinite-delivery/indefinite-quantity contract for fuzes.",
              "FA8213-23-D-0002 and FA8213-23-F-3800")
    assert r["is_ceiling"] and not r["is_existing_contract"] and r["contract_number"] == "FA8213-23-D-0002"


def test_modification_of_a_d_contract_is_not_turned_into_a_ceiling():
    r = award("a $9,000,000 modification to contract W91CRB-24-D-0011 for parts.")
    assert r["is_modification"] and not r["is_ceiling"] and r["contract_number"] == "W91CRB-24-D-0011"


def test_solicitation_number_is_not_the_contract_number():
    text = "Bids answered solicitation N00024-18-R-4400." + ACTIVITY
    assert contract_number(text + "(N00024-18-C-4400).") == "N00024-18-C-4400"
    assert contract_number(text) == ""


def test_cost_share_uses_only_the_government_share():
    r = award("a $40,848,839 cost-share contract for research. The Government share is $7,322,399 and the "
              "contractor share is $33,526,440.")
    assert r["value"] == 7_322_399
    assert award("a $40,848,839 cost-share contract for research.")["value"] == 40_848_839


def row(date, value="10", number="W1-C", **kw):
    return {"ticker": "GD", "date": date, "value": value, "own_value": "", "ceiling_value": "",
            "contract_number": number, "is_modification": "False", "is_existing_contract": "False",
            "is_notice": "False", **kw}


def test_only_the_first_announcement_of_a_contract_counts():
    rows = [row("2020-01-01"), row("2020-01-02"), row("2020-01-03", value="11"), row("2020-01-04", number="W2-C"),
            row("2020-01-05", number=""), row("2020-01-06", number=""), row("2020-01-07", is_modification="True"),
            row("2020-01-08", value="11"), row("2020-01-09", ticker="HII", value="12")]
    m = mark_repeats(pd.DataFrame(rows))
    assert m.index[m.is_repeat].tolist() == [1, 7]
    assert m.index[m.is_later].tolist() == [2]
    assert m.index[m.is_existing_contract].tolist() == [2]


def test_an_order_number_alone_is_an_existing_contract():
    assert award("a $9,000,000 contract for training.", "FA8621-20-F-6258")["is_existing_contract"]
    assert not award("a $9,000,000 contract for training.", "FA8621-20-C-6258")["is_existing_contract"]
    assert not award("a $9,000,000 contract for training.")["is_existing_contract"]


def test_later_increments_are_out_of_the_main_test_but_in_the_secondary_check():
    m = pd.read_csv("data/matched.csv")
    dates = lambda df: df[df.contract_number == "N00024-20-C-2437"].date.tolist()
    assert dates(main_test(m)) == ["2020-04-30"]
    assert dates(with_later_announcements(m)) == ["2020-04-30", "2020-05-15", "2020-06-17", "2021-02-26",
                                                  "2021-04-19", "2021-11-19", "2021-12-13"]


@pytest.mark.parametrize("ticker,first,second", [("GD", "2015-09-28", "2015-09-29"), ("AVAV", "2018-09-14", "2018-09-21"),
                                                 ("LMT", "2026-07-07", "2026-07-08")])
def test_named_repeats_keep_the_first(ticker, first, second):
    m = pd.read_csv("data/matched.csv")
    m = m[(m.ticker == ticker) & ~m.is_modification]
    repeated = m[(m.date == second) & m.is_repeat]
    assert len(repeated) == 1
    kept = m[(m.date == first) & (m.contract_number == repeated.contract_number.iloc[0])]
    assert len(kept) == 1 and not kept.is_repeat.any()


def test_secondary_check_adds_only_new_solo_d_contracts():
    flags = ["is_modification", "is_existing_contract", "is_shared", "is_notice", "is_repeat"]
    base = {"contract_number": "W91CRB-24-D-0011", "value": None, "ceiling_value": 5.0, **{f: False for f in flags}}
    rows = [base, {**base, "contract_number": "W91CRB-24-C-0011"}] + [{**base, f: True} for f in flags]
    d = new_d_contracts(pd.DataFrame(rows))
    assert d.index.tolist() == [0] and d.value.tolist() == [5.0]
