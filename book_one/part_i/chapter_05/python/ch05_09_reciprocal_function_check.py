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
# Section: Derivative of the reciprocal of a function
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_09_reciprocal_function_check.py

def f(x):
    return 1 / (1 + x**2)

x = 2.0
h = 0.000001
analytical = -2*x / (1 + x**2)**2
numerical = (f(x+h) - f(x-h)) / (2*h)
print(f"Analytical: {analytical:.8f}")
print(f"Numerical:  {numerical:.8f}")
