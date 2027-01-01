// Usage: study <data/cpp_input>. Runs the three windows and prints them beside the Python results.
#include <chrono>
#include <cstdio>
#include <exception>

#include "support.hpp"

int main(int argc, char** argv) try {
    using namespace engine;
    const Input input = read_input(argc > 1 ? argv[1] : "data/cpp_input");
    std::printf("%-9s %-4s %6s %9s %9s %8s %8s %9s\n", "window", "vs", "events", "average", "python", "p", "python",
                "time");
    for (const Setup& setup : SETUPS) {
        for (const std::string& benchmark : BENCHMARKS) {
            const auto start = std::chrono::steady_clock::now();
            const auto stocks = make_stocks(input, setup, benchmark);
            const double real = real_average(stocks);
            const double p = p_value(real, random_averages(stocks, setup.gap, REPETITIONS, SEED));
            const std::chrono::duration<double, std::milli> took = std::chrono::steady_clock::now() - start;
            const Expected& python = input.expected.at({setup.name, benchmark});
            std::printf("%-9s %-4s %6d %+8.3f%% %+8.3f%% %8.4f %8.4f %6.1f ms\n", setup.name.c_str(),
                        benchmark.c_str(), python.n, 100 * real, 100 * python.average, p, python.p, took.count());
        }
    }
} catch (const std::exception& e) {
    std::fprintf(stderr, "%s\n", e.what());
    return 1;
}
