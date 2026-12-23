#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — Euclidean length and distance.

Hand check:
  u = [0.24, 0.70]
  ||u|| = sqrt(0.24^2 + 0.70^2) = sqrt(0.0576 + 0.49) = sqrt(0.5476) = 0.74
  v = [0.35, 0.90]
  ||u-v|| = sqrt((-0.11)^2 + (-0.20)^2) = sqrt(0.0121 + 0.04) = sqrt(0.0521) ≈ 0.228254...
"""

import math
import numpy as np

u = np.array([0.24, 0.70])
v = np.array([0.35, 0.90])
length_u = float(np.linalg.norm(u))
dist = float(np.linalg.norm(u - v))
print("length_u =", length_u)
print("distance =", dist)

if __name__ == "__main__":
    assert abs(length_u - 0.74) < 1e-12
    assert abs(dist - math.sqrt(0.0521)) < 1e-12
