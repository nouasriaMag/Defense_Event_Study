"""Write the Phase 3 inputs and Python answers for the C++ engine, to data/cpp_input/ (ignored by git).

Prices go through the loader, so no holdout date is ever written.
"""
from pathlib import Path

import numpy as np
import pandas as pd

from .events import WINDOWS, trading_days
from .study import GAP, LARGE, abnormal_returns, analyse, usable, window_sums
from .surprise import HOLDOUT_START

BENCHMARKS = ["ITA", "SPY"]


def tables(events, calendar, panels):
    """Daily abnormal returns, main-test events, window sums, and the averages and p-values to match."""
    daily = pd.DataFrame({f"{b}_{t}": panels[b][t] for b in panels for t in LARGE})
    daily.insert(0, "date", calendar)
    chosen, sums_rows, expected = [], [], []
    for w in WINDOWS:
        main = usable(events[events.big & (events.group == "large")], w)
        chosen.append(pd.DataFrame({"window": w, "ticker": main.ticker, "day0": main.day0}))
        for b in panels:
            sums = {t: window_sums(panels[b][t], w) for t in LARGE}
            sums_rows += [pd.DataFrame({"window": w, "benchmark": b, "ticker": t, "day0": np.arange(len(calendar)),
                                        "value": sums[t]}) for t in LARGE]
            result, random = analyse(main, sums, calendar, w, GAP[w], f"{w} main")
            expected.append({"window": w, "benchmark": b, "n": result["n"], "average": result["average"],
                             "random_centre": result["random_centre"], "random_sd": random.std(), "p": result["p"]})
    return {"daily": daily, "events": pd.concat(chosen), "window_sums": pd.concat(sums_rows),
            "expected": pd.DataFrame(expected)}


def main():
    calendar = [d for d in trading_days() if d < HOLDOUT_START]
    panels = {b: abnormal_returns(calendar, LARGE, b) for b in BENCHMARKS}
    out = Path("data/cpp_input")
    out.mkdir(parents=True, exist_ok=True)
    for name, table in tables(pd.read_csv("data/event_list.csv"), calendar, panels).items():
        table.to_csv(out / f"{name}.csv", index=False, na_rep="nan", float_format="%.17g")
        print(f"{name}.csv: {len(table)} rows")


if __name__ == "__main__":
    main()
