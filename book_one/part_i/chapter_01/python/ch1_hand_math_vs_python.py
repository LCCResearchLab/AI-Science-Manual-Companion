#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter One — hand calculation reproduced in Python.

Hand calculation (apple-like score example):
  weight_kg = 0.24
  redness = 0.70
  feature_x = weight_kg * 3.0 = 0.72
  weighted_sum = (0.72 * 0.5) + (0.70 * 0.8) + (-0.20) = 0.36 + 0.56 - 0.20 = 0.72

Verified Python result: 0.72
"""

weight_kg = 0.24
redness = 0.70
feature_x = weight_kg * 3.0
weighted_sum = (feature_x * 0.5) + (redness * 0.8) + (-0.20)

print("feature_x =", feature_x)
print("weighted_sum =", weighted_sum)

if __name__ == "__main__":
    assert abs(feature_x - 0.72) < 1e-12
    assert abs(weighted_sum - 0.72) < 1e-12
