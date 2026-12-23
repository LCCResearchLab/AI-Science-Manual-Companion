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
# Section: Combining the mathematical instruments before deriving sigmoid
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_11_exponential_slope_and_predicted_change.py

import math

def r(z):
    return math.exp(-z)

z = 0.24
h = 0.000001
delta_z = 0.001

analytical = -math.exp(-z)
numerical = (r(z+h) - r(z-h)) / (2*h)
predicted_change = analytical * delta_z
actual_change = r(z+delta_z) - r(z)

print(f"Function value:   {r(z):.9f}")
print(f"Analytical slope: {analytical:.9f}")
print(f"Numerical slope:  {numerical:.9f}")
print(f"Predicted change: {predicted_change:.9f}")
print(f"Actual change:    {actual_change:.9f}")
