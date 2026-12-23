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
# Section: Generalizing the power rule to negative integers
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_08_negative_power_rule_check.py

x = 2.0
h = 0.000001
n = 3
analytical = -n * x**(-n-1)
numerical = ((x+h)**(-n) - (x-h)**(-n)) / (2*h)
print(f"n={n}, x={x}")
print(f"Analytical: {analytical:.8f}")
print(f"Numerical:  {numerical:.8f}")
