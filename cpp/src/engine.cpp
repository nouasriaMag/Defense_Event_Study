#include <algorithm>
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

void random_days(std::mt19937_64& rng, std::span<const YearRange> years, int gap, std::span<int> out) {
    bool ok;
    do {
        ok = true;
        std::size_t at = 0; 

        for (const YearRange& year : years) {

            const int free = year.sessions - (year.events - 1) * (gap - 1);
            std::uniform_int_distribution<int> pick(0, free - 1);

            std::span<int> part = out.subspan(at, static_cast<std::size_t>(year.events));

            do {
                for (int& day : part) day = pick(rng);
                std::sort(part.begin(), part.end());
            } while (std::adjacent_find(part.begin(), part.end()) != part.end());

            for (int i = 0; i < year.events; ++i) {
                part[i] += year.first + i * (gap - 1);
            }

            if (at > 0 && part[0] - out[at - 1] < gap) ok = false;

            at += part.size();
        }
    } while (!ok);
}

std::vector<double> random_averages(std::span<const Stock> stocks, int gap, int repetitions, std::uint64_t seed) {
    std::mt19937_64 rng(seed);
    std::vector<double> out;    
    std::vector<int> days;      
    for (int r = 0; r < repetitions; ++r) {
        double total = 0;
        int count = 0;

        for (const Stock& stock : stocks) {
           
            days.resize(stock.days.size());
            random_days(rng, stock.years, gap, days);

            for (int day : days) {
                total += stock.sums[day];
                count += 1;
            }
        }
        out.push_back(total / count);
    }
    return out;
}

std::vector<double> random_averages([[maybe_unused]] std::span<const Stock> stocks, [[maybe_unused]] int gap,
                                    [[maybe_unused]] int repetitions, [[maybe_unused]] std::uint64_t seed) {
    throw NotWritten("random_averages");
}

}  