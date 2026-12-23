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
# Complete Python program: Calculating a conditional probability on a fair die
# Requirements: standard library only.
# Run: python ch08_03_conditional_probability.py

omega = [1, 2, 3, 4, 5, 6]
given_even = [x for x in omega if x % 2 == 0]
six_and_even = [x for x in given_even if x == 6]

print("possible after 'even' =", given_even)
print("P(six | even) =", len(six_and_even) / len(given_even))
