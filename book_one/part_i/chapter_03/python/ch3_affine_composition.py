#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Three — two affine maps compose into one affine map."""

def first(x: float) -> float:
    return 2.0 * x + 1.0

def second(u: float) -> float:
    return 3.0 * u - 0.5

def composed(x: float) -> float:
    return second(first(x))

def one_affine(x: float) -> float:
    # Expand: 3*(2x+1)-0.5 = 6x + 2.5
    return 6.0 * x + 2.5

x = 0.24
y_steps = composed(x)
y_one = one_affine(x)
print("x =", x)
print("two steps =", y_steps)
print("one affine 6x+2.5 =", y_one)

if __name__ == "__main__":
    assert abs(y_steps - y_one) < 1e-12
    assert abs(y_one - (6 * 0.24 + 2.5)) < 1e-12
