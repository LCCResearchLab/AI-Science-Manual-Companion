#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — NumPy * (element-wise) versus @ (matrix product).

Hand check:
  a = [0.24, 0.70], s = [3.0, 1.0]
  a * s = [0.72, 0.70]   # Chapter One continuity
  W @ x as in ch2_matmul → [0.14, 0.30]
"""

import numpy as np

a = np.array([0.24, 0.70])
s = np.array([3.0, 1.0])
print("element_wise a * s =", a * s)

W = np.array([[0.5, -0.2], [0.1, 0.3]])
x = np.array([0.6, 0.8])
print("matrix_product W @ x =", W @ x)

if __name__ == "__main__":
    assert np.allclose(a * s, [0.72, 0.70])
    assert np.allclose(W @ x, [0.14, 0.30])
