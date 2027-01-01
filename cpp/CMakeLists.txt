cmake_minimum_required(VERSION 3.20)
project(contract_surprise_engine CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
if(NOT CMAKE_BUILD_TYPE)
  set(CMAKE_BUILD_TYPE Release)
endif()
option(SANITIZE "Stop on memory errors and undefined behaviour (slower)" OFF)

# No -ffast-math: it would break the NaN checks.
add_compile_options(-Wall -Wextra -Wpedantic -Wconversion -Wshadow)
if(SANITIZE)
  add_compile_options(-fsanitize=address,undefined -fno-sanitize-recover=all)
  add_link_options(-fsanitize=address,undefined)
endif()

find_package(Threads REQUIRED)
set(INPUT_DIR "${CMAKE_SOURCE_DIR}/../data/cpp_input" CACHE PATH "Folder written by contract_surprise.export")

add_library(engine src/engine.cpp src/support.cpp)
target_include_directories(engine PUBLIC include)
target_link_libraries(engine PUBLIC Threads::Threads)

add_executable(study src/main.cpp)
target_link_libraries(study PRIVATE engine)

enable_testing()
add_executable(engine_tests tests/engine_tests.cpp)
target_link_libraries(engine_tests PRIVATE engine)
foreach(name window_sums_by_hand window_sums_edges p_value year_ranges
             random_days_rules random_days_equally_likely random_days_across_new_year
             real_average random_averages_weights random_averages_seed
             python_window_sums python_averages python_p_values)
  add_test(NAME ${name} COMMAND engine_tests ${name} ${INPUT_DIR})
  set_tests_properties(${name} PROPERTIES SKIP_RETURN_CODE 77 TIMEOUT 120)
endforeach()
