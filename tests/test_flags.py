"""Cases from the second hand-check (rows 4, 6, 15, 20, 22, 24 and 30)."""
from contract_surprise.parse import parse_award


def test_row_20_action_under_earlier_contract():
    r = parse_award("General Dynamics Electric Boat Corp., Groton, Connecticut, is awarded a $9,590,245 "
                    "undefinitized contract action under previously awarded contract N00024-19-C-2125.")
    assert r["is_existing_contract"] and not r["is_modification"]


def test_row_22_order_under_agreement():
    r = parse_award("Raytheon Co., McKinney, Texas, is awarded $13,041,693 for a firm-fixed price delivery order "
                    "N00383-24-F-PF01 under previously awarded basic ordering agreement (N00383-19-G-PF01).")
    assert r["is_existing_contract"] and r["value"] == 13041693


def test_new_contracts_are_not_existing():
    for rest in ("an $8,000,000 undefinitized contract action for long lead parts.",
                 "a $9,000,000 contract in order to support the fleet.",
                 "a $90,000,000 multiple award task order contract. Funding is set with each order."):
        assert not parse_award("Acme LLC, Reston, Virginia, is awarded " + rest)["is_existing_contract"]


def test_modification_is_flagged_once():
    r = parse_award("Acme LLC, Reston, Virginia, is awarded an $8,000,000 modification to a previously "
                    "awarded contract.")
    assert r["is_modification"] and not r["is_existing_contract"]


def test_row_4_ceiling_in_later_sentence():
    r = parse_award("General Dynamic Electric Boat (GDEB), Groton, Connecticut, is being awarded an "
                    "indefinite-delivery/indefinite-quantity contract to perform repairs. The contract contains "
                    "a five-year ordering period with a cumulative ceiling value of $400,000,000.")
    assert r["value"] is None and r["ceiling_value"] == 400_000_000


def test_row_6_maximum_not_minimum():
    r = parse_award("Raytheon Co., Woburn, Massachusetts (A1); and Lockheed Martin Corp., Moorestown, New Jersey "
                    "(A2), are each being awarded a multiple award indefinite-delivery/indefinite-quantity contract "
                    "with a minimum amount of $10,000 and a maximum amount of $4,100,000,000.")
    assert r["value"] is None and r["ceiling_value"] == 4_100_000_000


def test_rows_15_and_24_not_to_exceed_is_a_real_award():
    r = parse_award("Lockheed Martin Corp., Fort Worth, Texas, is awarded a not-to-exceed $30,833,156 "
                    "cost-plus-fixed-fee, undefinitized contract to provide engineering.")
    assert r["not_to_exceed"] and not r["is_ceiling"] and r["ceiling_value"] is None
    assert r["value"] == 30833156


def test_row_30_awarded_date():
    text = ("Raytheon, Tucson, Arizona, was awarded a $57,837,147 contract. Naval Sea Systems Command is the "
            "contracting activity (N00024-26-C-5400). ")
    assert parse_award(text + "(Awarded Sept. 25, 2026)")["awarded_date"] == "2026-09-25"
    assert parse_award(text)["awarded_date"] == ""


def test_date_of_an_earlier_contract_is_not_the_awarded_date():
    r = parse_award("Acme LLC, Reston, Virginia, is awarded an $8,000,000 order under a contract previously "
                    "awarded on May 1, 2019, for parts.")
    assert r["awarded_date"] == ""


def test_order_dependent_is_a_pricing_type_not_an_order():
    assert not parse_award("Acme LLC, Reston, Virginia, was awarded a $415,000,000 order dependent contract for "
                           "support.")["is_existing_contract"]


def test_modification_named_only_in_a_later_sentence():
    r = parse_award("Lockheed Martin Corp., Grand Prairie, Texas, was awarded a cost-plus-fixed-fee contract to "
                    "support Phase 3. This modification exercises option 0005.")
    assert r["is_modification"] and not r["is_existing_contract"]
