#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Three — e and signed exponents."""

import math

e = math.e
print("e ≈", e)
print("e^2 =", math.exp(2))
print("e^0 =", math.exp(0))
print("e^(-1) =", math.exp(-1))

if __name__ == "__main__":
    assert abs(math.exp(0) - 1.0) < 1e-12
    assert abs(math.exp(-1) - 1 / e) < 1e-12
