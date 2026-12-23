#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Ch2 §4.5 elementwise vs matmul — NOT sealed
"""

import numpy as np
A = np.array([[1.0, 2.0], [3.0, 4.0]])
B = np.array([[0.0, 1.0], [1.0, 0.0]])
print("element-wise A * B =\n", A * B)
print("matrix product A @ B =\n", A @ B)

a = np.array([0.24, 0.70])
s = np.array([3.0, 1.0])
print("element_wise a * s =", a * s)
W = np.array([[0.5, -0.2], [0.1, 0.3]])
x = np.array([0.6, 0.8])
print("matrix_product W @ x =", W @ x)
