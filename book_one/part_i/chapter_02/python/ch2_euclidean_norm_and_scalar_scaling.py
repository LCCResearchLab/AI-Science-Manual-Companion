#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §5.1
Corrections: C2-85
"""

import math
import numpy as np
print("Pythagoras: sqrt(3**2 + 4**2) =", math.sqrt(3 ** 2 + 4 ** 2))
print("norm of [3, 4] =", float(np.linalg.norm(np.array([3.0, 4.0]))))
u = np.array([0.24, 0.70])
print("length_u =", float(np.linalg.norm(u)))
print("by the formula =", math.sqrt(0.24 ** 2 + 0.70 ** 2))
a = np.array([2.0, 0.5])
for c in [3, -3, 0]:
    print(f"length of {c:+d} * a = {float(np.linalg.norm(c * a)):.4f}")
