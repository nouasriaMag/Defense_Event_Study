// Everything around the core: reading the exported files, year ranges, p-value.
#pragma once

#include <map>
#include <span>
#include <stdexcept>
#include <string>
#include <tuple>
#include <utility>
#include <vector>

#include "engine.hpp"

namespace engine {

struct NotWritten : std::logic_error {
    explicit NotWritten(const std::string& name) : std::logic_error(name + " is not written yet") {}
};

struct Setup {
    std::string name;
    Window window;
    int gap;  // smallest distance between two events of a company
};
inline const std::vector<Setup> SETUPS{{"before", {-5, -1}, 6}, {"reaction", {0, 0}, 1}, {"after", {1, 20}, 21}};
inline const std::vector<std::string> BENCHMARKS{"ITA", "SPY"};
inline constexpr int REPETITIONS = 10'000;
inline constexpr std::uint64_t SEED = 20261231;

struct Expected {
    int n;
    double average, random_centre, random_sd, p;
};

using Key = std::pair<std::string, std::string>;  // window and benchmark, or window and ticker

struct Input {
    std::vector<int> years;                                 // calendar year of each session
    std::map<std::string, std::vector<double>> daily;       // "ITA_LMT" -> daily abnormal returns
    std::map<Key, std::vector<int>> events;                 // window, ticker -> day 0s
    std::map<Key, Expected> expected;                       // window, benchmark -> Python results
    std::map<std::tuple<std::string, std::string, std::string>, std::vector<double>> sums;  // window, benchmark, ticker
};

// Throws std::runtime_error if the files are missing.
Input read_input(const std::string& folder);

// Where random days may fall: same years as the real ones, and the window must fit.
// Session 0 has no return, so it may not be used.
std::vector<YearRange> year_ranges(std::span<const int> session_years, std::span<const int> days, Window window);

// Stocks of one test, with their window sums. Calls window_sums().
std::vector<Stock> make_stocks(const Input& input, const Setup& setup, const std::string& benchmark);

// Two-sided, around the centre of the random averages: (count + 1) / (repetitions + 1). Throws on NaN.
double p_value(double real, std::span<const double> random);

double mean(std::span<const double> values);

}  // namespace engine
