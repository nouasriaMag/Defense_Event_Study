"""Phase 3: event study and permutation test, exactly as written in METHODOLOGY.md."""
import json
import zlib
from pathlib import Path

import numpy as np
import pandas as pd

from .events import WINDOWS, day0_index, trading_days
from .loader import load_prices
from .surprise import HOLDOUT_START

SEED, REPETITIONS = 20261231, 10_000
LARGE, SMALL = ["LMT", "RTX", "NOC", "GD", "HII"], ["KTOS", "AVAV"]
GAP = {"before": 6, "reaction": 1, "after": 21}  # smallest distance between two events kept in a window


def rng_for(name):
    """The same name always gives the same random numbers, whatever else is run."""
    return np.random.default_rng([SEED, zlib.crc32(name.encode())])


def abnormal_returns(calendar, tickers, benchmark, load=load_prices):
    """Daily stock return minus benchmark return, by position in the calendar. `load` decides what may be read."""
    def daily(ticker):
        return load(ticker).reindex(calendar).pct_change(fill_method=None).to_numpy()
    base = daily(benchmark)
    return {t: daily(t) - base for t in tickers}


def window_sums(daily, window):
    """Sum of daily values over the window around every possible day 0. NaN where it does not fit."""
    low, high = WINDOWS[window]
    out = np.full(len(daily), np.nan)
    first, last = max(0, -low), len(daily) - max(high, 0)
    parts = [daily[first + k:last + k] for k in range(low, high + 1)]
    out[first:last] = np.sum(parts, axis=0)
    return out


def spaced_sets(rng, size, positions, k, gap):
    """`size` random sets of k positions out of range(positions), at least `gap` apart, all equally likely."""
    free = positions - (k - 1) * (gap - 1)
    if free < k:
        raise ValueError(f"{k} events {gap} apart do not fit in {positions} sessions")
    if k <= 8:
        rows = np.empty((0, k), int)
        while len(rows) < size:
            draw = np.sort(rng.integers(0, free, (size, k)), axis=1)
            rows = np.vstack([rows, draw[(np.diff(draw, axis=1) > 0).all(axis=1)]])
        rows = rows[:size]
    else:
        rows = np.sort(np.argpartition(rng.random((size, free)), k - 1, axis=1)[:, :k], axis=1)
    return rows + np.arange(k) * (gap - 1)


def random_days(rng, days, calendar, window, gap, size, first=0):
    """Random day 0s for one stock: as many per calendar year as the real ones, same spacing, none before `first`."""
    low, high = WINDOWS[window]
    years = np.array([int(d[:4]) for d in calendar])
    usable = np.arange(len(calendar))[max(first, 1 - min(low, 0)):len(calendar) - max(high, 0)]
    wanted = pd.Series(years[list(days)]).value_counts().sort_index()
    ranges = [(usable[years[usable] == y], k) for y, k in wanted.items()]
    kept, n = [], 0
    for _ in range(5000):
        draw = [r[0] + spaced_sets(rng, size, len(r), k, gap) for r, k in ranges]
        rows = np.hstack(draw)
        rows = rows[(np.diff(rows, axis=1) >= gap).all(axis=1)]  # also across new year
        kept.append(rows)
        n += len(rows)
        if n >= size:
            return np.vstack(kept)[:size]
    raise RuntimeError("could not place the random dates")


def placements(events, calendar, window, gap, name, size=REPETITIONS, first=0):
    rng = rng_for(name)
    return {t: random_days(rng, g.day0.to_numpy(), calendar, window, gap, size, first)
            for t, g in events.groupby("ticker")}


def random_averages(sums, placed):
    total = sum(sums[t][days].sum(axis=1) for t, days in placed.items())
    return total / sum(days.shape[1] for days in placed.values())


def p_value(real, random):
    if np.isnan(real) or np.isnan(random).any():
        raise ValueError("missing prices reached the test")
    centre = random.mean()
    return float(((np.abs(random - centre) >= abs(real - centre)).sum() + 1) / (len(random) + 1))


def holm(p):
    """Holm-corrected p-values, in the order given."""
    p, out, highest = np.asarray(p, float), np.empty(len(p)), 0.0
    for rank, i in enumerate(np.argsort(p)):
        highest = max(highest, min(1.0, (len(p) - rank) * p[i]))
        out[i] = highest
    return out


def bootstrap(values, name, size=REPETITIONS):
    values = np.asarray(values)
    picks = rng_for("bootstrap " + name).integers(0, len(values), (size, len(values)))
    return values[picks].mean(axis=1)


def interval(averages):
    return [float(x) for x in np.percentile(averages, [2.5, 97.5])]


def values_of(events, sums):
    return np.array([sums[t][d] for t, d in zip(events.ticker, events.day0)])


def analyse(events, sums, calendar, window, gap, name, first=0):
    """Average, interval and permutation p-value. `sums` holds window sums for one benchmark."""
    values = values_of(events, sums)
    if len(values) < 2:
        return {"n": len(values)}, None
    random = random_averages(sums, placements(events, calendar, window, gap, name, first=first))
    return {"n": len(values), "average": float(values.mean()), "median": float(np.median(values)),
            "interval": interval(bootstrap(values, name)), "random_centre": float(random.mean()),
            "p": p_value(values.mean(), random)}, random


def usable(events, window, overlapping=False, holdout=False):
    e = events[(events.holdout == holdout) & events[f"{window}_complete"]]
    return e if overlapping else e[e[f"{window}_clean"]]


def drop_missing(events, sums_by_benchmark, label, log):
    """An event with a missing price in the window is dropped and logged."""
    ok = np.ones(len(events), bool)
    for sums in sums_by_benchmark.values():
        ok &= ~np.isnan(values_of(events, sums)) if len(events) else True
    log += [f"{label}: {t} {d}" for t, d in zip(events.ticker[~ok], events.day0_date[~ok])]
    return events[ok]


def stated_earlier_award(contracts, calendar):
    """(ticker, day 0) of events where a contract's text gives an award date before the announcement."""
    c = contracts[contracts.awarded_date.notna() & (contracts.awarded_date < contracts.date)]
    return {(t, day0_index(calendar, d)) for t, d in zip(c.ticker, c.date)}


def run(event_list, with_d, with_later, contracts, calendar, panels, first=0):
    """Every test in METHODOLOGY.md. `panels`: benchmark -> ticker -> daily abnormal returns.

    With `first`, the first holdout session, it uses the holdout events and random days from there on."""
    def usable_in(events, window, overlapping=False):
        return usable(events, window, overlapping, holdout=first > 0)
    early = stated_earlier_award(contracts, trading_days())
    rows, log = [], []
    for w in WINDOWS:
        sums = {b: {t: window_sums(x, w) for t, x in p.items()} for b, p in panels.items()}
        big = event_list[event_list.big]
        large, small = big[big.group == "large"], big[big.group == "small"]
        main = usable_in(large, w)
        sets = [("main", main, GAP[w]),
                ("all big events, overlapping too", usable_in(large, w, True), 1),
                ("without large excluded awards", main[~main[f"{w}_mixed"]], GAP[w]),
                ("without merger periods", main[~main.stale_revenue], GAP[w]),
                ("with D contracts", usable_in(with_d[with_d.big & (with_d.group == "large")], w), GAP[w]),
                ("with later announcements", usable_in(with_later[with_later.big & (with_later.group == "large")], w),
                 GAP[w]),
                ("KTOS and AVAV", usable_in(small, w), GAP[w])]
        if w == "before":
            told = np.array([(t, d) in early for t, d in zip(main.ticker, main.day0)])
            sets.append(("no earlier award date in the text", main[~told], GAP[w]))
        sets += [(t, usable_in(big[big.ticker == t], w), GAP[w]) for t in LARGE + SMALL]
        less = event_list[~event_list.big & (event_list.group == "large")]
        sets.append(("small surprises", usable_in(less, w), 1))
        random, chosen = {}, {}
        for label, events, gap in sets:
            events = chosen[label] = drop_missing(events, sums, f"{w}, {label}", log)
            for b in sums:
                result, random[label, b] = analyse(events, sums[b], calendar, w, gap, f"{w} {label}", first)
                rows.append({"window": w, "set": label, "benchmark": b, **result})
        for b in sums:
            if random["main", b] is None or random["small surprises", b] is None:
                continue
            one, two = (values_of(chosen[x], sums[b]) for x in ("main", "small surprises"))
            gaps = random["main", b] - random["small surprises", b]
            boot = bootstrap(one, f"{w} gap 1") - bootstrap(two, f"{w} gap 2")
            real = one.mean() - two.mean()
            rows.append({"window": w, "set": "big minus small", "benchmark": b, "n": len(one) + len(two),
                         "average": float(real), "median": float(np.median(one) - np.median(two)),
                         "interval": interval(boot), "random_centre": float(gaps.mean()), "p": p_value(real, gaps)})
    return pd.DataFrame(rows), log


def verdicts(table):
    """Yes only if Holm-corrected p with ITA < 0.05 and SPY points the same way."""
    m = table[table.set == "main"].set_index(["benchmark", "window"])
    ita, spy = m.loc["ITA"], m.loc["SPY"]
    out = pd.DataFrame({"p": ita.p, "p_holm": holm(ita.p)}, index=ita.index)
    up, up_spy = ita.average - ita.random_centre, spy.average - spy.random_centre
    out["direction"] = np.where(up > 0, "up", "down")
    out["spy_same_sign"] = np.sign(up) == np.sign(up_spy)
    out["verdict"] = np.where((out.p_holm < 0.05) & out.spy_same_sign, "yes", "no")
    return out


def main():
    calendar = [d for d in trading_days() if d < HOLDOUT_START]
    panels = {b: abnormal_returns(calendar, LARGE + SMALL, b) for b in ("ITA", "SPY")}
    lists = [pd.read_csv(f"data/{f}.csv") for f in ("event_list", "event_list_with_d", "event_list_with_later")]
    table, log = run(*lists, pd.read_csv("data/events.csv"), calendar, panels)
    answer = verdicts(table)
    out = Path("data/results")
    out.mkdir(exist_ok=True)
    table.to_json(out / "phase3.json", orient="records", indent=1)
    answer.to_csv(out / "phase3_verdicts.csv")
    (out / "phase3_dropped.json").write_text(json.dumps(log, indent=1))
    print(answer.to_string(), "\n")
    print(table.to_string(float_format=lambda x: f"{x:.4f}"))
    print("dropped for missing prices:", len(log))


if __name__ == "__main__":
    main()
