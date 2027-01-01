#include "support.hpp"

#include <algorithm>
#include <cmath>
#include <fstream>
#include <numeric>
#include <sstream>

namespace engine {
namespace {

using Row = std::vector<std::string>;

// First row is the header. The exported files have no quotes.
std::vector<Row> read_csv(const std::string& path) {
    std::ifstream file(path);
    if (!file) throw std::runtime_error("cannot read " + path + ": run contract_surprise.export first");
    std::vector<Row> rows;
    for (std::string line, cell; std::getline(file, line);) {
        Row row;
        for (std::istringstream cells(line); std::getline(cells, cell, ',');) row.push_back(cell);
        if (!rows.empty() && row.size() != rows[0].size()) throw std::runtime_error("bad row in " + path);
        rows.push_back(row);
    }
    if (rows.size() < 2) throw std::runtime_error(path + " is empty");
    return rows;
}

}  // namespace

Input read_input(const std::string& folder) {
    Input in;
    const auto daily = read_csv(folder + "/daily.csv");
    for (std::size_t i = 1; i < daily.size(); ++i) {
        in.years.push_back(std::stoi(daily[i][0].substr(0, 4)));
        for (std::size_t c = 1; c < daily[i].size(); ++c) in.daily[daily[0][c]].push_back(std::stod(daily[i][c]));
    }
    const auto events = read_csv(folder + "/events.csv");
    for (std::size_t i = 1; i < events.size(); ++i)
        in.events[{events[i][0], events[i][1]}].push_back(std::stoi(events[i][2]));
    const auto expected = read_csv(folder + "/expected.csv");
    for (std::size_t i = 1; i < expected.size(); ++i) {
        const Row& r = expected[i];
        in.expected[{r[0], r[1]}] = {std::stoi(r[2]), std::stod(r[3]), std::stod(r[4]), std::stod(r[5]),
                                     std::stod(r[6])};
    }
    const auto sums = read_csv(folder + "/window_sums.csv");
    for (std::size_t i = 1; i < sums.size(); ++i)
        in.sums[{sums[i][0], sums[i][1], sums[i][2]}].push_back(std::stod(sums[i][4]));
    return in;
}

std::vector<YearRange> year_ranges(std::span<const int> session_years, std::span<const int> days, Window window) {
    const int first = 1 - std::min(window.low, 0);
    const int last = static_cast<int>(session_years.size()) - std::max(window.high, 0);  // one past the end
    std::map<int, int> wanted;
    for (int d : days) ++wanted[session_years[static_cast<std::size_t>(d)]];
    std::vector<YearRange> out;
    for (const auto& [year, events] : wanted) {
        const auto [a, b] = std::equal_range(session_years.begin(), session_years.end(), year);
        const int from = std::max(first, static_cast<int>(a - session_years.begin()));
        const int to = std::min(last, static_cast<int>(b - session_years.begin()));
        out.push_back({from, to - from, events});
    }
    return out;
}

std::vector<Stock> make_stocks(const Input& input, const Setup& setup, const std::string& benchmark) {
    std::vector<Stock> stocks;
    for (const auto& [key, days] : input.events) {
        if (key.first != setup.name) continue;
        stocks.push_back({key.second, window_sums(input.daily.at(benchmark + "_" + key.second), setup.window), days,
                          year_ranges(input.years, days, setup.window)});
    }
    return stocks;
}

double mean(std::span<const double> values) {
    return std::accumulate(values.begin(), values.end(), 0.0) / static_cast<double>(values.size());
}

double p_value(double real, std::span<const double> random) {
    const double centre = mean(random);
    if (random.empty() || std::isnan(real) || std::isnan(centre))
        throw std::runtime_error("missing prices reached the test");
    const auto count = std::count_if(random.begin(), random.end(), [&](double r) {
        return std::abs(r - centre) >= std::abs(real - centre);
    });
    return static_cast<double>(count + 1) / static_cast<double>(random.size() + 1);
}

}  // namespace engine
