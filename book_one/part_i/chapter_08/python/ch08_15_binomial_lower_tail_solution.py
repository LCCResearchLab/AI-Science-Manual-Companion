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
# Complete Python program: Binomial lower-tail probability for the recorded success count
# Requirements: standard library only.
# Run: python ch08_15_binomial_lower_tail_solution.py

from math import comb


def binom_cdf_le(k, n, p):
    return sum(
        comb(n, i) * p**i * (1 - p) ** (n - i)
        for i in range(k + 1)
    )


print(f"{binom_cdf_le(60, 100, 0.85):.6e}")
