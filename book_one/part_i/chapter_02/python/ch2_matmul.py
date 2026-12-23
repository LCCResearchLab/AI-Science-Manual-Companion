#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — matrix–vector and matrix–matrix multiplication.

Hand check Wx with
  W = [[0.5, -0.2], [0.1, 0.3]], x = [0.6, 0.8]
  Wx = [0.14, 0.30]

Hand check AB with
  A = [[1, 2], [3, 4]], B = [[0, 1], [1, 0]]
  AB = [[2, 1], [4, 3]]
"""

import numpy as np

W = np.array([[0.5, -0.2], [0.1, 0.3]])
x = np.array([0.6, 0.8])
Wx = W @ x
print("Wx =", Wx)

A = np.array([[1.0, 2.0], [3.0, 4.0]])
B = np.array([[0.0, 1.0], [1.0, 0.0]])
AB = A @ B
print("AB =", AB)

if __name__ == "__main__":
    assert np.allclose(Wx, [0.14, 0.30])
    assert np.allclose(AB, [[2.0, 1.0], [4.0, 3.0]])
