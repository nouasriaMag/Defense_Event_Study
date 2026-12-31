from contract_surprise.parse import paragraphs, parse_award, parse_page, split_name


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


A = "Acme LLC, Reston, Virginia, is awarded a $9,000,000 contract. Work ends in 2020."
B = "Bolt Inc., Dallas, Texas, was awarded an $8,000,000 contract. Work ends in 2021."


def test_awards_merged_in_one_paragraph_are_split():
    page = f"<div class='body'><p>{A}<br/>Navy is the contracting activity.<br/><br/>{B}</p></div>"
    assert paragraphs(page) == [A + " Navy is the contracting activity.", B]


def test_line_break_inside_one_award_does_not_split_it():
    page = "<div class='body'><p>Acme LLC, Reston,<br/>Virginia, is awarded a $9,000,000 contract.</p></div>"
    assert paragraphs(page) == ["Acme LLC, Reston, Virginia, is awarded a $9,000,000 contract."]


def test_pages_without_p_tags():
    for page in (f"<div class='body'>NAVY<br/><br/>{A}<br/><br/>ARMY<br/>{B}</div>",
                 f"<div class='body'><div>NAVY</div><div>{A}</div><div>ARMY</div><div>{B}</div></div>"):
        rows, rejected = parse_page(page)
        assert [(r["agency"], r["company"]) for r in rows] == [("NAVY", "Acme LLC"), ("ARMY", "Bolt Inc.")]
        assert not rejected


def test_value_stated_in_next_sentence():
    r = parse_award("Raytheon Co., Woburn, Massachusetts, is being awarded a modification to contract "
                    "HQ0147. The value of this contract modification is $500,615,405, which increases "
                    "the total ceiling value from $461,492,695 to $962,108,100.")
    assert r["value"] == 500615405 and r["is_modification"]


def test_total_including_options_stays_blank():
    r = parse_award("Raytheon Co., Tewksbury, Massachusetts, is awarded a contract for radar. The total "
                    "cumulative value of this contract, including options, is $42,998,434.")
    assert r["value"] is None


def test_typos_in_amounts():
    def value(amount):
        return parse_award(f"Acme LLC, Reston, Virginia, is awarded a {amount} contract.")["value"]
    assert value("$7, 099,974") == 7099974
    assert value("$15 ,651,710") == 15651710
    assert value("$4.3 billion") == 4_300_000_000
    assert value("$12,523,37") is None
    assert value("$15,510.980") is None
    assert value("$0") == 0


def test_ceiling_flag():
    assert parse_award("Acme LLC, Reston, Virginia, has been awarded a $62,000,000,000 ten-year, "
                       "indefinite-delivery/indefinite-quantity contract.")["is_ceiling"]


def test_modification_flag_from_hand_check():
    order = parse_award("Northrop Grumman Corp., Melbourne, Florida, is being awarded $8,891,877 for delivery "
                        "order 0047 to develop mounting hardware and modify software for the aircraft.")
    increase = parse_award("Raytheon Missiles & Defense, Tucson, Arizona, has been awarded a $75,000,000 "
                           "ceiling increase to previously awarded contract FA8672-19-D-0001.")
    assert not order["is_modification"] and increase["is_modification"]


def test_real_awards_are_not_called_ceilings():
    start = "Acme LLC, Reston, Virginia, is awarded a "
    for rest in ("$15,166,056 modification to a previously awarded indefinite-delivery/indefinite-quantity contract.",
                 "not-to-exceed $30,833,156 undefinitized contract for engineering."):
        assert not parse_award(start + rest)["is_ceiling"]
    for rest in ("$75,000,000 ceiling increase to a previously awarded contract.",
                 "$12,805,321 not to exceed, indefinite-delivery/indefinite-quantity contract."):
        assert parse_award(start + rest)["is_ceiling"]
