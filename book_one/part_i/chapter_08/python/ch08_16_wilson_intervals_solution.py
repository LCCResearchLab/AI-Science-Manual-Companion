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
# Complete Python program: Wilson intervals for the recorded and teaching counts
# Requirements: standard library only.
# Run: python ch08_16_wilson_intervals_solution.py

import math


def wilson(k, n, z=1.959963984540054):
    p = k / n
    den = 1 + z*z/n
    center = (p + z*z/(2*n)) / den
    half = z/den * math.sqrt(p*(1-p)/n + z*z/(4*n*n))
    return center - half, center + half


for k, n in [(60,100), (62,100), (64,70), (3,5), (12,20), (600,1000)]:
    lo, hi = wilson(k, n)
    print(k, n, f"{lo:.6f}", f"{hi:.6f}")
