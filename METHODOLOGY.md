# Methodology

Written on 2026-12-31, before any return was computed. Later changes are listed at the bottom
with a date and a reason. "No effect" is a valid result.

## Question

When the Pentagon announces a large new contract, does the winner's stock move before the
announcement, on the first trading session after it, or over the following month?

## Events

- **Main test:** new contracts won by one company, with a stated value above zero. Left out:
  modifications, orders and actions under an existing contract, ceilings, shared awards, correction
  notices, repeats, and awards with no clear value. Not-to-exceed awards are kept.
- **Ceilings** include every new contract whose own number has type D (such as W91CRB-24-D-0011) and every
  award whose funding is "determined with each order". An award whose own number has type F is
  an order, so it counts as an action under an existing contract, even if the parent contract is not named.
- **Repeats:** only the first announcement of a company's contract number counts. A later one with the same
  amount is a repeat. A later one with another amount is an action under an existing contract.
- **Cost-share awards** count only the government's share, when the text states it.
- **Surprise score:** contract value / latest annual revenue filed with the SEC *before* the
  announcement date. The first published figure is used, never a later restatement.
- **Day 0:** the first trading session after the announcement date, because announcements come out
  at about 5 p.m. ET, after the close.
- **One event per company and day 0.** Contracts sharing a day 0 are added together.
- **Big surprise:** score of at least **0.5%**. Fixed. It does not move, even if counts change.
- **Small surprise:** any lower score. Used only for comparison.

The event date is always the announcement date, never the award date.

## Abnormal return

- Daily abnormal return = stock return minus ITA return, from adjusted closing prices.
- An event's result for a window is the sum of its daily abnormal returns.
- Everything is repeated with SPY. ITA holds some of these stocks, so it hides part of any effect.

| Window | Sessions | What it looks for |
|---|---|---|
| Before | -5 to -1 | movement before publication |
| Reaction | 0 | the immediate response |
| After | +1 to +20 | slow drift |

An event with a missing price in a window is dropped from that window and logged.

## Overlapping events

- **Reaction:** all big events are used.
- **Before and after, main result:** only events with no other big event for the same company
  inside that window. For the after window, this also means that no two events kept for a company
  have overlapping windows.
- **Secondary check:** all big events, overlapping or not.

## Large excluded awards

An event is marked in a window if the same company has an excluded award (modification, order under
an existing contract, ceiling or shared award) of at least 0.5% of revenue with its day 0 in that
window. For a shared award with no split given, the full amount is used, which overstates it.
Results are shown with and without marked events. The main result keeps them.

## Company groups

- **Large companies: LMT, RTX, NOC, GD, HII.** The yes/no verdicts use this group.
- **KTOS and AVAV** are reported separately, as exploratory. They are small and volatile, almost any
  contract is a big surprise for them, and they would dominate a pooled average.

## Events available (before the holdout)

| Group | Big events | Before | Reaction | After |
|---|---|---|---|---|
| Large companies, main result | 173 | 150 | 173 | 111 |
| ... without large excluded awards | | 105 | 151 | 27 |
| KTOS and AVAV | 32 | 30 | 32 | 29 |
| ... without large excluded awards | | 29 | 32 | 19 |
| Secondary check with D contracts: large companies | 310 | 260 | 310 | 167 |
| Secondary check with D contracts: KTOS and AVAV | 49 | 47 | 49 | 43 |
| Secondary check with later announcements: large companies | 181 | 156 | 181 | 114 |
| Secondary check with later announcements: KTOS and AVAV | 32 | 30 | 32 | 29 |

Two big events lose their after window because it would run into the holdout.

## Test

- **Statistic:** the average abnormal return across events, each counted equally.
- **Permutation test:** each event gets a random day 0 for the same stock in the same calendar year.
  Random dates follow the same spacing rule as the real events and never touch the holdout.
  10,000 repetitions, seed 20261231.
- **p-value:** two-sided. It is the share of random averages at least as far from the centre of the
  random distribution as the real average, computed as (count + 1) / (repetitions + 1).
- **Three windows:** the three main p-values (large companies, big surprises, ITA) are corrected
  together with the Holm method.
- **Uncertainty:** each average comes with a 95% bootstrap interval that resamples events.

## What counts as yes and no

A window is **yes** only if both are true:

1. its Holm-corrected p-value with ITA is below 0.05;
2. the average with SPY, minus the centre of its own random distribution, has the same sign.

Anything else is **no**. The direction (up or down) is always reported.

| Window | Yes means | No means |
|---|---|---|
| Before | prices moved unusually before publication; if upward, consistent with a leak **or** with news that was already public | no unusual movement detected |
| Reaction | prices moved unusually on day 0 | no immediate response detected |
| After | prices kept drifting unusually | no slow drift detected |

"No" means not detected, not proven absent. The 95% interval shows how large an effect could still
be hidden.

## Secondary checks

None of these can change a verdict, and all are reported whatever they show:

- all events, including overlapping ones
- without events marked for a large excluded award
- with new type D contracts won by one company added, at their stated ceiling (`event_list_with_d.csv`)
- with later announcements of the same contract kept when the amount differs (`event_list_with_later.csv`)
- without events in the merger periods (`stale_revenue`)
- SPY instead of ITA
- KTOS and AVAV on their own
- small surprises, and big minus small
- medians, and results for each company
- before window: only events whose text gives no award date before the announcement

## Holdout

- It starts on **2024-12-31** and covers every event whose day 0 is on or after that date.
- Nobody looks at holdout returns until Phase 5. Then it is run once and reported whatever it shows.
- From Phase 3, the code that reads prices must refuse holdout dates unless explicitly unlocked, with
  a test for it.
- Event counts and contract texts from the period were seen while checking the data. Returns were not.

## Backtest (Phase 5)

- Buy at the day 0 open after each big surprise, sell at the close of day +20.
- Costs per trade, each way: 0.10% for large companies, 0.30% for KTOS and AVAV.
- A new event for a stock already held does not add to the position.
- Compared with buying ITA for the same days.

### Details fixed before the backtest

Fixed on 2027-01-01, before any backtest result, but after the Phase 3 results were known.

- Every big surprise counts, for all seven companies. Results are shown together, for each group and for each
  company.
- Prices are adjusted for splits and dividends, at the open and at the close.
- A stock is held from the day 0 open to the day +20 close. An event with its day 0 in that time is skipped.
- A trade that would end in the holdout is left out.
- Net return = close x (1 - cost) / (open x (1 + cost)) - 1. Each trade uses the same amount of money, and
  nothing is reinvested.
- ITA is bought at the same open and sold at the same close, without costs. This is the harder comparison.
- The main number is the average net return minus the ITA return, over all trades, with a 95% bootstrap
  interval that resamples trades (10,000 times, seed 20261231). There is an edge only if the whole interval
  is above zero.
- This cannot change the Phase 3 verdicts.

### Details fixed before the final run on the holdout

Fixed on 2027-01-01, after the results before the holdout, but before any holdout return was read.

- The event study and the backtest are run on the holdout events only, with the same code and rules. The
  verdicts for the holdout stand on their own. They do not replace or change the Phase 3 verdicts.
- Random dates stay in the holdout, in the same calendar year as the real events. A before window may use the
  last sessions before the holdout.
- The backtest starts with no stock held.
- Usable events of the large companies: 21 before, 21 reaction, 18 after. KTOS has one big event and AVAV none,
  so they get no test of their own.
- With so few events, only a large effect can be detected. A "no" will say little.
- The program refuses to run again once its results are saved.

## Limitations

- **Award dates before the announcement.** 500 of our 8,239 rows state an award date,
  typically 3 days earlier. Companies may also publish their own news
  first. Early movement does not show who knew what.
- **Stale revenue.** After a merger, the last published revenue can be wrong for months. RTX
  (2020-04-03 to 2021-02-08) and AVAV (2025-05-01 to 2026-06-29) are flagged. Smaller purchases
  (Sikorsky, Rockwell Collins, Orbital ATK, CSRA, Alion) are not.
- **Cost-share without a split.** Two LMT awards (2016-09-19 and 2019-04-29) are described as cost-share
  but do not state the government's part, so their full amount is used.
- **Typos.** The announcements contain errors in amounts and dates. Unreadable amounts are left blank.
  Eight impossible or doubtful award dates are logged and never used as event dates.
- **Parsing.** Flags come from wording rules. Two hand-checks of 30 rows found errors, which were
  fixed, but some surely remain.
- **Few clean events.** Only 27 large-company after windows have no large excluded award, and 4 of
  them are LMT. That check can only detect a large effect.
- **Surprise is a proxy.** A large contract may be fully expected. The score measures size, not news.
- **Busy dates.** Announcements bunch up at the end of September, when several companies have events
  together. The random dates match the year, not the month.
- **Chosen companies.** The seven tickers were picked knowing they still exist today.
- **Publication time.** Based on the stated 5 p.m. schedule and on 159 pages archived the same day,
  none before 5 p.m. ET. Individual pages could have come out late.

## Details fixed before the Phase 3 run

The rules above leave these points open. They were fixed on 2027-01-01, before any event returns.

- Returns are simple daily returns (not logarithms) of adjusted closes.
- Spacing of random dates for a stock: at least 6 sessions apart for the before window and 21 for the after
  window, as for the real events kept. Different days only for the reaction window, and for the checks that
  allow overlap or use small surprises. All valid sets of dates are equally likely.
- ITA and SPY use the same random dates.
- Intervals are the 2.5% and 97.5% percentiles of 10,000 bootstrap averages.
- Small surprises are those of the large companies with no big event of the same company in the window.
- p-values of secondary checks are not corrected for the number of checks.
- Test on fake prices with the real event dates, 2,000 runs: with no effect, p was below 0.05 in 5.0% (before),
  5.8% (reaction) and 5.5% (after) of runs. With shocks shared between stocks: 5.1%, 5.9%, 5.9%. Planted
  effects of 2%, 1% and 4% were found in all 300 runs each. An effect planted in one window also raised
  "yes" in the other windows to between 9% and 18%, because events of a company sit close together.

## Changes

All made before any returns were computed. The 0.5% cutoff did not change. Counts are big events before the
holdout, large companies / KTOS and AVAV, after each step.

| Date | Change | Reason | Big events |
|---|---|---|---|
| 2026-12-31 | First version | | 233 / 41 |
| 2027-01-01 | Type D contracts and awards funded "with each order" are ceilings; orders under a D contract are existing-contract actions. Made before any returns. | The amount is a limit on future orders, not money awarded. Example: AVAV 2024-08-27, $990 million. | 183 / 33 |
| 2027-01-01 | Added `contract_number`. The same contract announced again with the same amount counts once, at the first date. Made before any returns. | The second announcement is not new. Example: GD 2015-09-28 and 29. | 182 / 32 |
| 2027-01-01 | Cost-share awards use the government's share. Changes KTOS 2016-07-08 ($40.8 to $7.3 million) and LMT 2016-12-23 ($35.7 to $21.3 million). Made before any returns. | The rest is the company's own money. | 182 / 32 |
| 2027-01-01 | Added a secondary check that includes D contracts. Made before any returns. | Shows whether leaving them out matters. It cannot change a verdict. | 321 / 49 in that check |
| 2027-01-01 | Checked RTX adjusted prices around 2020-04-03, no change needed. Only 2020-03-31 to 2020-04-08 was read. Made before any event returns. | The $40.58 adjustment equals half an Otis share ($47.32) plus one Carrier share ($16.92) at that day's close. | no change |
| 2027-01-01 | A later announcement of the same contract number with another amount is an action under an existing contract. Made before any returns. | Only the first announcement opens the contract. Example: HII N00024-20-C-2437, whose later texts say "fourth increment" and so on. | 174 / 32 |
| 2027-01-01 | Awards whose own number has type F are actions under an existing contract, even if the parent is not named. Made before any returns. | Type F means an order. One big event leaves: HII 2020-04-24. | 173 / 32 |
| 2027-01-01 | Added a secondary check that keeps later announcements when the amount differs. Made before any returns. | Shows whether leaving them out matters. It cannot change a verdict. | 181 / 32 in that check |
| 2027-01-01 | The two rules above also apply to the secondary check with D contracts. Made before any returns. | Same rules everywhere. | 310 / 49 in that check |
| 2027-01-01 | Wrote down the details the rules left open, and the test on fake prices. Made before any returns. | So they could not be chosen after seeing results. | no change |
| 2027-01-01 | Wrote down the backtest details the rules left open. Made before any backtest result, after Phase 3. | So they could not be chosen after seeing results. | no change |
| 2027-01-01 | Wrote down the details of the final run. Made before any holdout return was read, after the earlier results. | So they could not be chosen after seeing the holdout. | no change |
| 2027-01-01 | The final run on the holdout was made, once. | As planned. Any change after this line was made knowing all results. | no change |
