#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — how scale/units change Euclidean distance (illustrative).

Same two points in 'raw' vs 'scaled' coordinates:
  p = [0.24 kg, 0.70 redness], q = [0.35 kg, 0.90 redness]
  raw distance ≈ 0.228
  If we multiply weight by 1000 (grams): p'=[240, 0.70], q'=[350, 0.90]
  distance jumps — units dominate. Scaling features matters.
"""

import numpy as np

p = np.array([0.24, 0.70])
q = np.array([0.35, 0.90])
raw = float(np.linalg.norm(p - q))

p_g = np.array([240.0, 0.70])  # weight in grams (illustrative rescaling)
q_g = np.array([350.0, 0.90])
scaled = float(np.linalg.norm(p_g - q_g))

print("distance_raw_units =", raw)
print("distance_weight_in_grams =", scaled)

if __name__ == "__main__":
    assert scaled > raw * 100  # dramatic change from unit choice
