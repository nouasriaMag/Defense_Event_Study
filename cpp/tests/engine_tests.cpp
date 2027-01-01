// Usage: engine_tests <test name> <data/cpp_input>. Exit code 77 = skipped (function not written, or no export).
#include <cmath>
#include <cstdio>
#include <functional>
#include <limits>
#include <map>
#include <numbers>
#include <string>

#include "support.hpp"

using namespace engine;

namespace {

int failures = 0;
std::string folder;

void check(bool ok, const std::string& what) {
    if (!ok && ++failures <= 10) std::printf("FAILED: %s\n", what.c_str());
}

void close(double got, double want, double tolerance, const std::string& what) {
    check(std::abs(got - want) <= tolerance,
          what + ": got " + std::to_string(got) + ", want " + std::to_string(want));
}

struct NoInput : std::runtime_error {
    using std::runtime_error::runtime_error;
};

Input input() {
    try {
        return read_input(folder);
    } catch (const std::runtime_error& e) {
        throw NoInput(e.what());
    }
}

std::vector<double> counting(int n) {
    std::vector<double> x;
    for (int i = 0; i < n; ++i) x.push_back(i);
    return x;
}

void window_sums_by_hand() {
    const auto x = counting(40);
    const auto before = window_sums(x, {-5, -1}), reaction = window_sums(x, {0, 0}), after = window_sums(x, {1, 20});
    check(before.size() == 40 && reaction.size() == 40 && after.size() == 40, "same length as the input");
    if (failures) return;
    close(before[10], 5 + 6 + 7 + 8 + 9, 1e-12, "before");
    close(reaction[10], 10, 1e-12, "reaction");
    close(after[10], 410, 1e-12, "after");
}

void window_sums_edges() {
    auto x = counting(40);
    auto before = window_sums(x, {-5, -1}), after = window_sums(x, {1, 20});
    check(before.size() == 40 && after.size() == 40, "same length as the input");
    if (failures) return;
    check(std::isnan(before[4]) && !std::isnan(before[5]), "before starts at day 5");
    check(std::isnan(after[20]) && !std::isnan(after[19]), "after ends 20 sessions before the end");
    x[0] = std::numeric_limits<double>::quiet_NaN();
    before = window_sums(x, {-5, -1});
    check(std::isnan(before[5]), "a NaN inside the window gives NaN");
    close(before[6], 1 + 2 + 3 + 4 + 5, 1e-12, "a NaN does not spread to later windows");
    check(window_sums(counting(3), {1, 20}).size() == 3, "input shorter than the window");
}

void p_value_test() {
    const std::vector<double> random{1, 2, 3, 4, 5};
    close(p_value(5, random), 0.5, 1e-12, "upper");
    close(p_value(1, random), 0.5, 1e-12, "lower");
    close(p_value(9, random), 1.0 / 6, 1e-12, "far away");
}

void year_ranges_test() {
    const std::vector<int> years{2020, 2020, 2020, 2020, 2021, 2021, 2021, 2021}, days{2, 5, 6};
    const auto r = year_ranges(years, days, {1, 2});
    check(r.size() == 2, "two years");
    check(r[0].first == 1 && r[0].sessions == 3 && r[0].events == 1, "session 0 left out");
    check(r[1].first == 4 && r[1].sessions == 2 && r[1].events == 2, "window fits before the end");
}

void random_days_rules() {
    const std::vector<YearRange> years{{6, 240, 7}, {246, 252, 1}, {750, 200, 5}};
    std::mt19937_64 rng(1);
    std::vector<int> days(13);
    for (int i = 0; i < 2000; ++i) {
        random_days(rng, years, 21, days);
        std::size_t at = 0;
        for (const auto& y : years)
            for (int k = 0; k < y.events; ++k, ++at)
                check(days[at] >= y.first && days[at] < y.first + y.sessions, "day outside its year");
        for (std::size_t k = 1; k < days.size(); ++k) check(days[k] - days[k - 1] >= 21, "days too close");
    }
}

// Draws many sets and compares how often each valid one appears.
void equally_likely(const std::vector<YearRange>& years, int gap, const std::vector<std::vector<int>>& valid) {
    constexpr int draws = 200'000;
    std::map<std::vector<int>, int> seen;
    for (const auto& v : valid) seen[v] = 0;
    std::mt19937_64 rng(2);
    std::vector<int> days(valid[0].size());
    for (int i = 0; i < draws; ++i) {
        random_days(rng, years, gap, days);
        const auto it = seen.find(days);
        check(it != seen.end(), "a set that breaks the rules");
        if (it == seen.end()) return;
        ++it->second;
    }
    const double share = 1.0 / static_cast<double>(valid.size());
    const double noise = std::sqrt(share * (1 - share) / draws);
    for (const auto& [set, count] : seen) close(static_cast<double>(count) / draws, share, 5 * noise, "share of a set");
}

void random_days_equally_likely() {
    std::vector<std::vector<int>> valid;
    for (int a = 0; a < 9; ++a)
        for (int b = a + 3; b < 9; ++b)
            for (int c = b + 3; c < 9; ++c) valid.push_back({a, b, c});
    equally_likely({{0, 9, 3}}, 3, valid);
}

void random_days_across_new_year() {
    std::vector<std::vector<int>> valid;
    for (int a = 0; a < 6; ++a)
        for (int b = a + 3; b < 6; ++b)
            for (int c = std::max(6, b + 3); c < 10; ++c) valid.push_back({a, b, c});
    equally_likely({{0, 6, 2}, {6, 4, 1}}, 3, valid);
}

std::vector<Stock> two_stocks() {
    return {{"A", std::vector<double>(100, 1.0), {10, 40, 70}, {{0, 100, 3}}},
            {"B", std::vector<double>(100, 5.0), {50}, {{0, 100, 1}}}};
}

void real_average_test() {
    close(real_average(two_stocks()), 2.0, 1e-12, "each event counts equally");
    const std::vector<Stock> one{{"A", counting(100), {10, 40, 70}, {{0, 100, 3}}}};
    close(real_average(one), 40.0, 1e-12, "uses the real days");
}

void random_averages_weights() {
    const auto r = random_averages(two_stocks(), 6, 500, 3);
    check(r.size() == 500, "one average per repetition");
    for (double x : r) close(x, 2.0, 1e-12, "each event counts equally");
}

void random_averages_seed() {
    const std::vector<Stock> one{{"A", counting(100), {10, 40, 70}, {{0, 100, 3}}}};
    const auto a = random_averages(one, 6, 5000, 3);
    check(a == random_averages(one, 6, 5000, 3), "same seed, same result");
    check(a != random_averages(one, 6, 5000, 4), "another seed, another result");
    close(mean(a), 49.5, 1.5, "random days are centred");
}

void python_window_sums() {
    const Input in = input();
    for (const Setup& s : SETUPS) {
        for (const auto& [name, daily] : in.daily) {
            const auto got = window_sums(daily, s.window);
            const auto& want = in.sums.at({s.name, name.substr(0, 3), name.substr(4)});
            check(got.size() == want.size(), "length");
            if (got.size() != want.size()) return;
            for (std::size_t i = 0; i < got.size(); ++i) {
                check(std::isnan(got[i]) == std::isnan(want[i]), s.name + " " + name + ": NaN in the same places");
                if (!std::isnan(want[i])) close(got[i], want[i], 1e-12, s.name + " " + name);
            }
        }
    }
}

void python_averages() {
    const Input in = input();
    for (const Setup& s : SETUPS)
        for (const auto& b : BENCHMARKS)
            close(real_average(make_stocks(in, s, b)), in.expected.at({s.name, b}).average, 1e-12, s.name + " " + b);
}

// The random numbers differ from Python's, so these agree only up to sampling noise (5 standard errors).
void python_p_values() {
    const Input in = input();
    for (const Setup& s : SETUPS) {
        for (const auto& b : BENCHMARKS) {
            const Expected& e = in.expected.at({s.name, b});
            const auto stocks = make_stocks(in, s, b);
            const auto random = random_averages(stocks, s.gap, REPETITIONS, SEED);
            const double noise = std::sqrt(2.0 / REPETITIONS);
            close(mean(random), e.random_centre, 5 * noise * e.random_sd, s.name + " " + b + " centre");
            // A p-value is noisy for two reasons: the count itself, and the centre it is measured from.
            const double z = (e.average - e.random_centre) / e.random_sd;
            const double density = 2 * std::exp(-z * z / 2) / std::sqrt(2 * std::numbers::pi);
            close(p_value(real_average(stocks), random), e.p,
                  5 * noise * std::sqrt(e.p * (1 - e.p) + density * density), s.name + " " + b + " p");
        }
    }
}

const std::map<std::string, std::function<void()>> TESTS{
    {"window_sums_by_hand", window_sums_by_hand},
    {"window_sums_edges", window_sums_edges},
    {"p_value", p_value_test},
    {"year_ranges", year_ranges_test},
    {"random_days_rules", random_days_rules},
    {"random_days_equally_likely", random_days_equally_likely},
    {"random_days_across_new_year", random_days_across_new_year},
    {"real_average", real_average_test},
    {"random_averages_weights", random_averages_weights},
    {"random_averages_seed", random_averages_seed},
    {"python_window_sums", python_window_sums},
    {"python_averages", python_averages},
    {"python_p_values", python_p_values},
};

}  // namespace

int main(int argc, char** argv) {
    if (argc != 3 || !TESTS.contains(argv[1])) {
        std::printf("usage: engine_tests <test name> <input folder>\n");
        return 2;
    }
    folder = argv[2];
    try {
        TESTS.at(argv[1])();
    } catch (const NotWritten& e) {
        std::printf("skipped: %s\n", e.what());
        return 77;
    } catch (const NoInput& e) {
        std::printf("skipped: %s\n", e.what());
        return 77;
    } catch (const std::exception& e) {
        std::printf("FAILED: %s\n", e.what());
        return 1;
    }
    return failures ? 1 : 0;
}
