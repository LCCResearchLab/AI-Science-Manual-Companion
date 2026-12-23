# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise 2.

Sealed experimental programs are not modified by this file.
"""
import numpy as np
s = np.array(5.0)
v = np.array([2.0, 4.0, 6.0])
M = np.ones((2, 3))
T = np.arange(18).reshape(3, 2, 3)
print("scalar shape:", s.shape)
print("vector shape:", v.shape)
print("matrix shape:", M.shape)
print("tensor shape:", T.shape)
print("tensor slice T[1] =")
print(T[1])
