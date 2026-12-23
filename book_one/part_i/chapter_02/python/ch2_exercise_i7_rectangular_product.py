# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise I7 — a rectangular product.

Sealed experimental programs are not modified by this file.
"""
import numpy as np
M = np.array([[1.0, 0.0, 2.0], [-1.0, 3.0, 1.0]])
v = np.array([2.0, 1.0, 0.0])
print("M shape", M.shape, " v shape", v.shape)
print("M @ v =", M @ v)
try:
    M @ M
except ValueError:
    print("M @ M is undefined: inner sizes 3 and 2 differ")
