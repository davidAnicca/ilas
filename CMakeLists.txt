cmake_minimum_required(VERSION 3.10.0)
project(debug_example VERSION 0.1.0 LANGUAGES C)

add_link_options(-static -static-libgcc)

add_executable(debug_example main.c)

