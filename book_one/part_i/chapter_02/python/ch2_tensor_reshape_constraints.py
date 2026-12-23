#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Ch2 §3.4 reshape — NOT sealed
"""

import numpy as np
s = np.array(7.0)
v = np.array([1.0, 2.0, 3.0])
M = np.arange(6).reshape(2, 3)
T = np.arange(18).reshape(3, 2, 3)
for name, arr in [("scalar", s), ("vector", v), ("matrix", M), ("3-axis tensor", T)]:
    print(f"{name:14s} shape={arr.shape} size={arr.size}")
print("3 x 2 x 3 =", 3 * 2 * 3)
print("first matrix slice T[0] =\n", T[0])
