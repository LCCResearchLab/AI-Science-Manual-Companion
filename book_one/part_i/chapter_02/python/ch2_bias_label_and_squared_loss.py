#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §4.2
Corrections: C2-60
"""

import numpy as np
w = np.array([0.5, -0.2])
b = 0.10
for point in [[0.6, 0.8], [0.1, 0.9], [0.2, 1.0]]:
    z = float(np.dot(w, np.array(point)) + b)
    if abs(z) < 1e-12:
        side = "on the boundary (z = 0)"
    elif z > 0:
        side = "apple side (z > 0)"
    else:
        side = "not-apple side (z < 0)"
    print(f"point {point}: z = {z:+.2f} -> {side}")
