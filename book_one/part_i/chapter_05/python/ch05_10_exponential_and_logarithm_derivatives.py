# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Five — Loss Functions and the Chain Rule
# Section: Mathematical foundations of exponential and logarithmic derivatives
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_10_exponential_and_logarithm_derivatives.py

import math

x = 2.0
h = 0.000001
functions = [
    ("Exponential", math.exp, math.exp(x)),
    ("Base 2", lambda t: 2**t, 2**x * math.log(2)),
    ("Logarithm", math.log, 1/x),
]
for name, f, analytical in functions:
    numerical = (f(x+h) - f(x-h)) / (2*h)
    print(name)
    print(f"  Analytical: {analytical:.8f}")
    print(f"  Numerical:  {numerical:.8f}")
