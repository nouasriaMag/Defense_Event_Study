#include <limits>
#include "engine.hpp"

#include "support.hpp"

namespace engine {

std::vector<double> window_sums(std::span<const double> daily, Window window) {
    const int n = static_cast<int>(daily.size());


    std::vector<double> out(daily.size(), std::numeric_limits<double>::quiet_NaN());

    
    for (int d = 0; d < n; ++d) {

        if (d + window.low < 0 || d + window.high > n - 1) continue;

        
        double sum = 0;
        for (int k = window.low; k <= window.high; ++k) {
            sum += daily[d + k];
        }
        out[d] = sum;
    }
    return out;
}

void random_days([[maybe_unused]] std::mt19937_64& rng, [[maybe_unused]] std::span<const YearRange> years,
                 [[maybe_unused]] int gap, [[maybe_unused]] std::span<int> out) {
    throw NotWritten("random_days");
}

double real_average(std::span<const Stock> stocks) {
    double total = 0;
    int count = 0;

    for (const Stock& stock : stocks) {

        for (int day : stock.days) {
            total += stock.sums[day];
            count += 1;
        }
    }
    return total / count;
}

std::vector<double> random_averages([[maybe_unused]] std::span<const Stock> stocks, [[maybe_unused]] int gap,
                                    [[maybe_unused]] int repetitions, [[maybe_unused]] std::uint64_t seed) {
    throw NotWritten("random_averages");
}

}  