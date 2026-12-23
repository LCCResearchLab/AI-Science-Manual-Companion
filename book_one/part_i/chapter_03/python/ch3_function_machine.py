#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Three — function experiment: f(x)=2x+1 at x=0.24."""

def f(x: float) -> float:
    """Affine teaching example used throughout Section 1."""
    return 2.0 * x + 1.0

x = 0.24
y = f(x)
print("Input x =", x)
print("Function: 2x + 1")
print("Output f(x) =", y)
print("Hand check: 2*0.24 + 1 =", 2 * 0.24 + 1)

if __name__ == "__main__":
    assert abs(y - 1.48) < 1e-12
