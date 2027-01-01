"""The only way for analysis code to read prices. Refuses holdout dates unless explicitly unlocked."""
import pandas as pd

from .surprise import HOLDOUT_START


class HoldoutLocked(Exception):
    pass


COLUMNS = {"close": "adjClose", "open": "adjOpen"}


def load_prices(ticker, end=None, unlock_holdout=False, folder="data/prices", price="close"):
    """Adjusted closes (or opens) by date, up to and including `end`. By default, stops before the holdout.

    Asking for a holdout date raises HoldoutLocked. Unlocking is for the single Phase 5 run."""
    if end is not None:
        end = pd.Timestamp(end).strftime("%Y-%m-%d")
        if end >= HOLDOUT_START and not unlock_holdout:
            raise HoldoutLocked(f"{end} is in the holdout, which starts on {HOLDOUT_START}")
    df = pd.read_csv(f"{folder}/{ticker}.csv", usecols=["date", COLUMNS[price]])
    if end is not None:
        df = df[df.date <= end]
    elif not unlock_holdout:
        df = df[df.date < HOLDOUT_START]
    return df.set_index("date")[COLUMNS[price]]
