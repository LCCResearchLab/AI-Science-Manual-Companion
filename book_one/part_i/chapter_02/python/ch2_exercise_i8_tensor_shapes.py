# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise I8 — tensor shapes.

Sealed experimental programs are not modified by this file.
"""
import numpy as np
T = np.arange(24).reshape(4, 3, 2)
print("size =", T.size)
print("T[0] shape =", T[0].shape)
print("reshape (6, 4):", T.reshape(6, 4).shape)
try:
    T.reshape(5, 5)
except ValueError as exc:
    print("reshape (5, 5) fails with", type(exc).__name__)
