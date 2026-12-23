#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §4.3
Corrections: C2-67, C2-68
"""

import numpy as np
W = np.array([[0.5, -0.2], [0.1, 0.3]])
x = np.array([0.6, 0.8])
print("Wx =", W @ x)
print("row-by-row dot products:", round(float(np.dot(W[0], x)), 12), round(float(np.dot(W[1], x)), 12))

b_layer = np.array([0.10, -0.05])   # continuity bias, then a teaching bias
z = W @ x + b_layer
print("z = Wx + b =", np.round(z, 12))

W3 = np.array([[1.0, -0.5], [0.2, 0.8], [0.0, 1.0]])
out = W3 @ x
print("W3 @ x =", np.round(out, 12), " shape", out.shape)
