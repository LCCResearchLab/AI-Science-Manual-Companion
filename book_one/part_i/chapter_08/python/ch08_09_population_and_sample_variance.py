# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Eight — Probability and Statistics
# Complete Python program: Calculating population and sample variance
# Requirements: standard library only.
# Run: python ch08_09_population_and_sample_variance.py

import math
import statistics

xs = [1, 2, 3, 4, 5]
mean = sum(xs) / len(xs)
pop_var = sum((x - mean) ** 2 for x in xs) / len(xs)
sample_var = sum((x - mean) ** 2 for x in xs) / (len(xs) - 1)

print("mean =", mean)
print("population variance =", pop_var)
print("sample variance =", sample_var)
print("population SD =", math.sqrt(pop_var))
print("sample SD =", math.sqrt(sample_var))
print("statistics.pvariance =", statistics.pvariance(xs))
print("statistics.variance =", statistics.variance(xs))
