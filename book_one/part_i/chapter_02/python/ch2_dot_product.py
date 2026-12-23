#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — dot product as a neuron weighted sum (illustrative).

Hand check (Chapter Zero continuity numbers):
  w = [0.5, -0.2], x = [0.6, 0.8]
  w·x = 0.5*0.6 + (-0.2)*0.8 = 0.30 - 0.16 = 0.14
  z = w·x + b with b = 0.10 → 0.24
"""

import numpy as np

w = np.array([0.5, -0.2])
x = np.array([0.6, 0.8])
b = 0.10
weighted_sum = float(np.dot(w, x))
z = weighted_sum + b
# Display rounded for teaching; asserts check full float agreement with 0.14 / 0.24.
print("weighted_sum =", round(weighted_sum, 12))
print("z = weighted_sum + bias =", round(z, 12))

if __name__ == "__main__":
    assert abs(weighted_sum - 0.14) < 1e-12
    assert abs(z - 0.24) < 1e-12
