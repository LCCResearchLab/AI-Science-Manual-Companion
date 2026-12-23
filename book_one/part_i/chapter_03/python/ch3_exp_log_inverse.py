#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Three — mul vs power vs log; fractional exponents; ln undoes exp."""

import math

print("2*3 =", 2 * 3)
print("2**3 =", 2 ** 3)
print("log2(8) =", math.log(8, 2))
print("4**(1/2) =", 4 ** (1 / 2))
print("2**(-1) =", 2 ** (-1))
print("math.exp(0.24) =", math.exp(0.24))
print("e**2 =", math.exp(2))
print("ln(e**2) =", math.log(math.exp(2)))

for x in [-1.0, 0.0, 0.24, 1.0, 2.0]:
    assert abs(math.log(math.exp(x)) - x) < 1e-12

p = 0.534942945
print("ln(p) for p in (0,1) =", math.log(p))
assert math.log(p) < 0
assert abs(4 ** (1 / 2) - 2.0) < 1e-12
assert abs(2 ** (-1) - 0.5) < 1e-12
