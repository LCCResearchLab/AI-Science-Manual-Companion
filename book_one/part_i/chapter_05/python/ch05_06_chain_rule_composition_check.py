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
# Run: python ch05_06_chain_rule_composition_check.py

def expand_square(x):
    return (2.0*x + 1.0)**2

def by_chain(x):
    inner = 2.0*x + 1.0
    d_inner = 2.0
    d_outer = 2.0*inner
    return d_outer * d_inner

x = 0.24
hand = 8.0*x + 4.0
h = 1e-5
numeric = (expand_square(x+h) - expand_square(x-h)) / (2.0*h)
print(f"x={x}")
print(f"expansion_derivative={hand:.10f}")
print(f"chain_rule_derivative={by_chain(x):.10f}")
print(f"central_difference={numeric:.10f}")
