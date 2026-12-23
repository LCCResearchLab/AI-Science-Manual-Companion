# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Nine — Information, Entropy and Probability Distributions
# Complete Python program: Binary entropy across five probability values
# Requirements: standard library only.
# Run: python ch09_05_binary_entropy_maximum.py

import math


def h2(p):
    terms = [p, 1 - p]
    return -sum(q * math.log2(q) for q in terms if q > 0)


for p in [0.1, 0.3, 0.5, 0.7, 0.9]:
    print(p, round(h2(p), 6))
