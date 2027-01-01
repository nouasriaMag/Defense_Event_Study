from pathlib import Path

import pandas as pd
import pytest

from contract_surprise.loader import HoldoutLocked, load_prices


@pytest.fixture
def folder(tmp_path):
    days = ["2024-12-27", "2024-12-30", "2024-12-31", "2025-01-02"]
    pd.DataFrame({"date": days, "adjClose": [1.0, 2.0, 3.0, 4.0]}).to_csv(tmp_path / "LMT.csv", index=False)
    return tmp_path


def test_holdout_is_left_out_by_default(folder):
    assert load_prices("LMT", folder=folder).index.tolist() == ["2024-12-27", "2024-12-30"]


@pytest.mark.parametrize("end", ["2024-12-31", "2025-06-01", "12/31/2024", pd.Timestamp("2026-01-05")])
def test_asking_for_a_holdout_date_is_refused(folder, end):
    with pytest.raises(HoldoutLocked):
        load_prices("LMT", end=end, folder=folder)


def test_only_an_explicit_unlock_opens_it(folder):
    assert len(load_prices("LMT", unlock_holdout=True, folder=folder)) == 4
    assert len(load_prices("LMT", end="2024-12-31", unlock_holdout=True, folder=folder)) == 3


def test_opening_prices_are_locked_too(tmp_path):
    pd.DataFrame({"date": ["2024-12-30", "2024-12-31"], "adjOpen": [5.0, 6.0]}).to_csv(tmp_path / "GD.csv", index=False)
    assert load_prices("GD", folder=tmp_path, price="open").tolist() == [5.0]
    with pytest.raises(HoldoutLocked):
        load_prices("GD", end="2024-12-31", folder=tmp_path, price="open")


def test_no_other_module_reads_prices_or_unlocks():
    for path in Path("src/contract_surprise").glob("*.py"):
        text = path.read_text()
        if path.name not in ("loader.py", "prices.py"):  # prices.py downloads
            assert "adjClose" not in text and "adjOpen" not in text, path
            assert ("unlock_holdout" in text) == (path.name == "final.py"), path  # the single Phase 5 run
            assert text.count("data/prices") == (path.name == "events.py"), path  # dates only, tested there
