#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — scalars and fruit feature vectors (illustrative continuity numbers).

Expected stdout (exact):
scalar redness = 0.7
feature vector x = [0.24, 0.7]
"""

import numpy as np

redness = 0.70  # illustrative float; Python prints 0.7
x = np.array([0.24, 0.70])

print("scalar redness =", redness)
print("feature vector x =", x)

if __name__ == "__main__":
    assert abs(redness - 0.7) < 1e-12
    assert x.shape == (2,)
    assert abs(float(x[0]) - 0.24) < 1e-12
