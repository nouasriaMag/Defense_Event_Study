// The four functions to write. What each must do is described in include/engine.hpp.
// Until a function is written, its tests are reported as skipped.
#include "engine.hpp"

#include "support.hpp"

namespace engine {

std::vector<double> window_sums([[maybe_unused]] std::span<const double> daily, [[maybe_unused]] Window window) {
    throw NotWritten("window_sums");
}

void random_days([[maybe_unused]] std::mt19937_64& rng, [[maybe_unused]] std::span<const YearRange> years,
                 [[maybe_unused]] int gap, [[maybe_unused]] std::span<int> out) {
    throw NotWritten("random_days");
}

double real_average([[maybe_unused]] std::span<const Stock> stocks) {
    throw NotWritten("real_average");
}

std::vector<double> random_averages([[maybe_unused]] std::span<const Stock> stocks, [[maybe_unused]] int gap,
                                    [[maybe_unused]] int repetitions, [[maybe_unused]] std::uint64_t seed) {
    throw NotWritten("random_averages");
}

}  // namespace engine
