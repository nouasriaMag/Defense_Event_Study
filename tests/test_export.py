import json

import numpy as np
import pandas as pd

from contract_surprise.events import trading_days
from contract_surprise.export import BENCHMARKS, tables
from contract_surprise.study import LARGE
from contract_surprise.surprise import HOLDOUT_START


def test_export_matches_phase_3_events_and_never_reaches_the_holdout():
    calendar = [d for d in trading_days() if d < HOLDOUT_START]
    rng = np.random.default_rng(0)
    panels = {b: {t: rng.normal(0, 0.01, len(calendar)) for t in LARGE} for b in BENCHMARKS}  # fake returns
    out = tables(pd.read_csv("data/event_list.csv"), calendar, panels)
    assert out["daily"].date.max() < HOLDOUT_START and out["events"].day0.max() < len(calendar)
    published = {(r["window"], r["benchmark"]): r["n"] for r in json.load(open("data/results/phase3.json"))
                 if r["set"] == "main"}
    assert {(r.window, r.benchmark): r.n for r in out["expected"].itertuples()} == published
