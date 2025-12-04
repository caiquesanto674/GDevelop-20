cmake_minimum_required(VERSION 3.5)

project(MemoryBehavior)
gd_add_extension_includes()

# Defines
#
gd_add_extension_definitions(MemoryBehavior)

# The targets
#
include_directories(.)
file(
	GLOB
	source_files
	*.cpp
	*.h)
gd_add_clang_utils(MemoryBehavior "${source_files}")
gd_add_extension_target(MemoryBehavior "${source_files}")

# Linker files for the IDE extension
#
gd_extension_link_libraries(MemoryBehavior)
