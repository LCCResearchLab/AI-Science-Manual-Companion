#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §4.4
Corrections: C2-72
"""

import numpy as np

A = np.array([[1.0, 2.0], [3.0, 4.0]])
B = np.array([[0.0, 1.0], [1.0, 0.0]])
print("A =\n", A)
print("B =\n", B)

AB = A @ B
BA = B @ A
print("AB =\n", AB)
print("BA =\n", BA)
print("AB equals BA?", np.allclose(AB, BA))

x = np.array([0.6, 0.8])
print("A(Bx) equals (AB)x?", np.allclose(A @ (B @ x), AB @ x))

C = np.array([[1.0, 0.0, 2.0], [0.0, 1.0, 1.0]])
D = np.array([[1.0, 2.0], [0.0, 1.0], [1.0, 0.0]])
print("C shape", C.shape, "@ D shape", D.shape, "-> CD shape", (C @ D).shape)
print("CD =\n", C @ D)
print("DC shape =", (D @ C).shape)

# Hand targets
assert np.allclose(AB, [[2.0, 1.0], [4.0, 3.0]])
assert np.allclose(BA, [[3.0, 4.0], [1.0, 2.0]])
assert np.allclose(C @ D, [[3.0, 2.0], [1.0, 1.0]])
