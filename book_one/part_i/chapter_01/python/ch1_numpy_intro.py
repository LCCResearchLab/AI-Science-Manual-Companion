#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter One — complete beginner NumPy example.

Line-by-line intent:
  import numpy as np  -> load the NumPy library under the short name np
  np.array([...])     -> create a numeric array
  a * b               -> multiply corresponding elements
  np.sum(...)         -> add all elements

Hand calculation:
  [0.24, 0.70] * [3.0, 1.0] = [0.72, 0.70]
  sum = 1.42

Install note (educational):
  python3 -m venv .venv
  source .venv/bin/activate   # Windows: .venv\\Scripts\\activate
  python -m pip install numpy
"""

from __future__ import annotations

import numpy as np

a = np.array([0.24, 0.70])
b = np.array([3.0, 1.0])
result = a * b
total = float(np.sum(result))

print(result)
print(total)

if __name__ == "__main__":
    assert abs(float(result[0]) - 0.72) < 1e-12
    assert abs(float(result[1]) - 0.70) < 1e-12
    assert abs(total - 1.42) < 1e-12
