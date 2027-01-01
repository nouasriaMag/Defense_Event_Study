"""Test the method on fake prices, with the real event dates. Reads no prices.

No effect: it should say yes about 5% of the time per window, before correction. Planted effect: it should find it.
"""
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from .events import WINDOWS, trading_days
from .study import GAP, LARGE, p_value, placements, random_averages, usable, values_of, window_sums
from .surprise import HOLDOUT_START

RUNS = 2000
PLANTED = {"before": 0.02, "reaction": 0.01, "after": 0.04}  # total over the window


def fake_panel(rng, sessions, shared=0.0):
    """Fat-tailed daily abnormal returns whose volatility drifts. `shared`: correlation between stocks."""
    def noise():
        level = np.zeros(sessions)
        shocks = rng.normal(0, 0.1, sessions)
        for i in range(1, sessions):
            level[i] = 0.97 * level[i - 1] + shocks[i]
        return rng.standard_t(4, sessions) / np.sqrt(2) * np.exp(level)
    common = noise()
    return {t: 0.011 * (np.sqrt(shared) * common + np.sqrt(1 - shared) * noise()) for t in LARGE}


def prepare():
    calendar = [d for d in trading_days() if d < HOLDOUT_START]
    e = pd.read_csv("data/event_list.csv")
    e = e[e.big & (e.group == "large")]
    chosen = {w: usable(e, w) for w in WINDOWS}
    return len(calendar), chosen, {w: placements(chosen[w], calendar, w, GAP[w], f"fake {w}") for w in WINDOWS}


def start(*args):
    global SETUP
    SETUP = args


def one_run(job):
    """p-value and direction per window for one fake history."""
    seed, shared, planted = job
    sessions, chosen, placed = SETUP
    panel = fake_panel(np.random.default_rng([777, seed]), sessions, shared)
    if planted:
        low, high = WINDOWS[planted]
        for t, d in zip(chosen[planted].ticker, chosen[planted].day0):
            panel[t][d + low:d + high + 1] += PLANTED[planted] / (high - low + 1)
    out = {}
    for w in WINDOWS:
        sums = {t: window_sums(x, w) for t, x in panel.items()}
        real, random = values_of(chosen[w], sums).mean(), random_averages(sums, placed[w])
        out[w] = (p_value(real, random), real > random.mean())
    return out


def main():
    cases = [("no effect", 0.0, None, RUNS), ("no effect, stocks correlated 0.3", 0.3, None, RUNS)]
    cases += [(f"planted +{PLANTED[w]:.0%} in {w}", 0.0, w, 300) for w in WINDOWS]
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) // 2), initializer=start, initargs=prepare()) as pool:
        for title, shared, planted, runs in cases:
            jobs = [(i, shared, planted) for i in range(runs)]
            results = list(pool.map(one_run, jobs, chunksize=20))
            share = {w: np.mean([r[w][0] < 0.05 for r in results]) for w in WINDOWS}
            line = ", ".join(f"{w} {s:.1%}" for w, s in share.items())
            if planted:
                found = np.mean([r[planted][0] < 0.05 and r[planted][1] for r in results])
                line += f" | found with the right sign {found:.1%}"
            print(f"{title} ({runs} runs): {line}", flush=True)


if __name__ == "__main__":
    main()
