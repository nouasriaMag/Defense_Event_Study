from datetime import date

from contract_surprise.index import earliest_captures

U = "https://www.war.gov/News/Contracts/Contract/Article/7/contracts-for-nov-9-2016/"


def test_keeps_earliest_capture_and_reports_skipped():
    rows, skipped = earliest_captures([f"20250101000000 {U}", f"20170101000000 {U}",
                                       "20170101000000 https://www.war.gov/News/"])
    assert rows == [(7, date(2016, 11, 9), "20170101000000", U)]
    assert len(skipped) == 1
