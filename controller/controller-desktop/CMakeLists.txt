cmake_minimum_required(VERSION 3.10)
project(controller-desktop CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_executable(controller-desktop main.cpp)
target_link_libraries(controller-desktop PRIVATE bluetooth)
