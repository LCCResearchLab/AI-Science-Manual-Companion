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
# Section: Mathematical proof of the general chain rule
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_07_chain_rule_exp_of_square_check.py

import math

def f(x):
    return math.exp(x**2)

def derivative(x):
    return math.exp(x**2) * 2*x

h = 0.000001
for x in [-1.0, 0.0, 1.0]:
    analytical = derivative(x)
    numerical = (f(x+h) - f(x-h)) / (2*h)
    print(f"x={x:4.1f}")
    print(f"Analytical: {analytical:.8f}")
    print(f"Numerical:  {numerical:.8f}")
