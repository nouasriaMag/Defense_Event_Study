<img width="2420" height="1275" alt="defense-logos-ring" src="https://github.com/user-attachments/assets/cae1c2f5-1991-4551-93ba-55c78cf8036a" />


<img width="3200" height="840" alt="results-banner" src="https://github.com/user-attachments/assets/9622a436-9fe4-4829-a1b7-f6099ba72cdd" />


# contract-surprise

Do US defense contract announcements move defense stocks? And if so, do prices move
before the announcement, right after it, or slowly over the following days?

**Status:** finished. No effect was detected before, on or after the announcements, and buying after them shows no
edge over ITA. The final run on two years of untouched data, made once, says the same, but with only 21 large-company
events it could only have seen a large effect. See [RESULTS.md](RESULTS.md).

## Data

| What | Source |
|---|---|
| Contract announcements, July 2014 to December 2026 | Pentagon daily contract pages, from copies saved by the Wayback Machine |
| Daily adjusted prices | Tiingo (not included here; you need your own free key) |
| Annual revenue | SEC 10-K filings, with the date each figure was published |

Stocks: LMT, RTX, NOC, GD, HII, KTOS, AVAV. Benchmarks: ITA and SPY.

## Method

- **Surprise score:** contract value divided by the latest annual revenue already published.
- **Abnormal return:** stock return minus ITA return, repeated with SPY.
- **Day 0:** announcements come out around 5 p.m. ET, after the close, so day 0 is the next
  trading day.
- **Windows:** before [-5,-1], reaction [0], after [+1,+20].
- **Holdout:** the latest 2 years stay untouched until the final phase.

The full rules are in [METHODOLOGY.md](METHODOLOGY.md), written before any returns were computed.

## Setup

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/). Create a `.env` file (ignored by git):

```
TIINGO_API_KEY=your-key
SEC_CONTACT=Your Name your@email
```

Then run:

```
uv sync
uv run python -m contract_surprise.index     # list the archived pages
uv run python -m contract_surprise.fetch     # download them (about 4 hours, can be resumed)
uv run python -m contract_surprise.parse     # pages -> data/contracts.csv
uv run python -m contract_surprise.match     # companies -> tickers, data/matched.csv
uv run python -m contract_surprise.revenue
uv run python -m contract_surprise.surprise   # surprise scores and event counts, no prices
uv run python -m contract_surprise.prices
uv run python -m contract_surprise.events     # event list and overlap counts, no prices
uv run python -m contract_surprise.validate   # test the method on fake prices
uv run python -m contract_surprise.study      # the event study, before the holdout only
uv run python -m contract_surprise.backtest   # the backtest, before the holdout only
uv run python -m contract_surprise.final      # rehearsal of the final run on fake prices; the real one is done
uv run pytest
```

## C++ engine (Phase 4)

Runs the main test again in C++20, to check the Python results. The core is in `cpp/src/engine.cpp`, described
in `cpp/include/engine.hpp`. Needs CMake 3.20+ and a C++20 compiler.

```
uv run python -m contract_surprise.export    # inputs and Python answers, needs the prices
cmake -S cpp -B cpp/build
cmake --build cpp/build
ctest --test-dir cpp/build --output-on-failure
cpp/build/study data/cpp_input               # C++ beside Python, with timings
```

Add `-DSANITIZE=ON` to the first `cmake` command to catch memory errors while developing.

Large companies, big surprises, 10,000 random repetitions:

| Window | Benchmark | Average, C++ | Average, Python | p, C++ | p, Python |
|---|---|---|---|---|---|
| Before | ITA | +0.321% | +0.321% | 0.136 | 0.130 |
| Before | SPY | +0.447% | +0.447% | 0.066 | 0.058 |
| Reaction | ITA | +0.034% | +0.034% | 0.736 | 0.708 |
| Reaction | SPY | +0.039% | +0.039% | 0.739 | 0.715 |
| After | ITA | +0.076% | +0.076% | 0.958 | 0.945 |
| After | SPY | -0.259% | -0.259% | 0.582 | 0.577 |

The averages are the same. The p-values differ slightly because the two programs draw different random dates.
The published results are the Python ones. Each row takes about 20 ms on one core of the author's computer.

## Files you can edit

- `config/subsidiaries.csv`: which company names belong to which ticker, and from what date.
- `config/stale_revenue.csv`: periods after big mergers when published revenue is out of date.

Unmatched company names are listed in `data/unmatched_names.csv`, never guessed.
Pages and paragraphs that could not be used are logged in `data/logs/parse_dropped.csv`.

## Plan

1. Collect the data (Python)
2. Write the rules before seeing any results
3. Baseline event study and permutation test (Python)
4. Same analysis in a fast C++20 engine, checked against Python
5. Backtest with trading costs, then one run on the holdout

## Important :

This is a research project, not investment advice.
