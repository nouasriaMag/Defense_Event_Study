// The core of the event study. The rules are in METHODOLOGY.md; study.py is the Python version.
#pragma once

#include <cstdint>
#include <random>
#include <span>
#include <string>
#include <vector>

namespace engine {

// Sessions around day 0, both ends included: {-5, -1}, {0, 0} or {1, 20}.
struct Window {
    int low;
    int high;
};

// The sessions of one calendar year where a random day 0 may fall: first, first + 1, ..., first + sessions - 1.
// `events` is how many real events the stock had that year, so how many random ones to place.
struct YearRange {
    int first;
    int sessions;
    int events;
};

// One stock in one test.
struct Stock {
    std::string ticker;
    std::vector<double> sums;      // window_sums() of its daily abnormal returns
    std::vector<int> days;         // day 0 of its real events
    std::vector<YearRange> years;  // in order, only years with events
};

// ---- To write, in src/engine.cpp ----

// out[d] = daily[d + low] + ... + daily[d + high], for every possible day 0 d.
// NaN where the window does not fit inside `daily`. Same length as `daily`.
// A NaN inside a window gives NaN for that window only, so beware of running totals: daily[0] is always NaN.
std::vector<double> window_sums(std::span<const double> daily, Window window);

// Draw one random set of day 0s for a stock, in increasing order, into `out`
// (its size is the sum of `events` over `years`).
//  - each year gets exactly its number of events, inside its range
//  - any two days are at least `gap` apart, including across new year
//  - every set that respects this is equally likely
// Hint: k days at least `gap` apart in n sessions match k different days in n - (k - 1) * (gap - 1) sessions.
// If two years end up too close, draw all the years again, not just one of them.
void random_days(std::mt19937_64& rng, std::span<const YearRange> years, int gap, std::span<int> out);

// Average of sums[day] over all real events of all stocks. Each event counts equally, not each stock.
double real_average(std::span<const Stock> stocks);

// The same average for random days, `repetitions` times. This is the hot loop.
// The same seed must always give the same result, even if you use several threads.
std::vector<double> random_averages(std::span<const Stock> stocks, int gap, int repetitions, std::uint64_t seed);

}  // namespace engine
