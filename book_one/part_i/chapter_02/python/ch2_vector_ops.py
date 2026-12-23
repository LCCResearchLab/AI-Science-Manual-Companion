#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — vector addition and scalar multiplication.

Hand check:
  a = [2, 0.5], b = [0.5, 2]
  a + b = [2.5, 2.5]
  3 * a = [6, 1.5]
"""

import numpy as np

a = np.array([2.0, 0.5])
b = np.array([0.5, 2.0])
print("a + b =", a + b)
print("3 * a =", 3 * a)

if __name__ == "__main__":
    assert np.allclose(a + b, [2.5, 2.5])
    assert np.allclose(3 * a, [6.0, 1.5])
