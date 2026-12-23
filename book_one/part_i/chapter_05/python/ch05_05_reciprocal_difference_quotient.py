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
# Section: Derivative of \(1/x\) from the difference quotient
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_05_reciprocal_difference_quotient.py

x = 2.0
print("h quotient")
for h in [0.1, 0.01, 0.001]:
    q = (1.0/(x+h) - 1.0/x) / h
    print(f"{h:g} {q:.10f}")
print(f"analytical={-1.0/(x*x):.10f}")
