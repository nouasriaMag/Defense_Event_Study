from contract_surprise.parse import parse_award, parse_page, split_name


def test_simple_award():
    r = parse_award("The Boeing Corp., St. Louis, Missouri, has been awarded a not-to-exceed "
                    "$64,391,684 cost-plus-incentive-fee contract for research. Fiscal 2014 funds "
                    "in the amount of $1,000,000 are being obligated.")
    assert (r["company"], r["place"]) == ("The Boeing Corp.", "St. Louis, Missouri")
    assert r["value"] == 64391684
    assert not (r["is_modification"] or r["is_shared"] or r["is_notice"])


def test_modification():
    r = parse_award("Raytheon Co., Tucson, Arizona, is awarded an $8,370,720 cost-plus-fixed-fee "
                    "modification to previously awarded contract N0002418C5407 to exercise options.")
    assert r["is_modification"] and r["value"] == 8370720


def test_shared_award_and_comma_in_name():
    r = parse_award("Alpha-Omega Change Engineering, Hampton, Virginia (FA4600-15-D-9000); and "
                    "Client/Server Software Solutions, Inc., Bellevue, Nebraska (FA4600-15-D-9001), "
                    "have been awarded a $90 million contract for services.")
    assert r["company"] == "Alpha-Omega Change Engineering | Client/Server Software Solutions, Inc."
    assert r["is_shared"] and r["n_companies"] == 2 and r["value"] == 90_000_000


def test_running_total_is_not_used_as_value():
    r = parse_award("Acme Inc., Reston, Virginia, was awarded a modification to a contract, "
                    "bringing the total cumulative value to $900,000,000.")
    assert r["value"] is None


def test_notice_flag():
    assert parse_award("CORRECTION: The Sept. 19, 2022, announcement of a contract award to PKL "
                       "Services Inc. was awarded in error.")["is_notice"]


def test_page_keeps_rejected_paragraphs():
    page = ("<div class='body'><p>NAVY</p><p>Acme LLC,* Reston, Virginia, is awarded a $9,000,000 "
            "contract.</p><p>*Small business</p></div>")
    rows, rejected = parse_page(page)
    assert rows[0]["agency"] == "NAVY" and rows[0]["company"] == "Acme LLC"
    assert rejected == [(2, "*Small business")]


def test_split_name():
    assert split_name(" and Acme, Inc.,* Reston, Virginia (A1)") == ("Acme, Inc.", "Reston, Virginia")


def test_each_awardee_has_its_own_value():
    r = parse_award("WGL Energy Services Inc., Vienna, Virginia (SPE604-23-D-7500, $81,846,848); and "
                    "Enspire Energy LLC, Chesapeake, Virginia (SPE604-23-D-7501, $32,760,506), have "
                    "each been awarded a fixed-price contract.")
    assert r["own_values"] == "81846848 | 32760506" and r["value"] is None


def test_will_share():
    r = parse_award("A JV,* Marion, Illinois (W1); B Firm P.A.,* Greenwood, Mississippi (W2), will "
                    "share in a $49,000,000 contract.")
    assert r["company"] == "A JV | B Firm P.A." and r["value"] == 49_000_000
