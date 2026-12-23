#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""KM M1 — matrix transpose."""
import numpy as np
A = np.array([[1., 2., 3.], [4., 5., 6.]])
AT = A.T
assert AT.shape == (3, 2)
assert AT[0, 1] == 4
assert np.allclose(AT.T, A)
print("A =", A.tolist())
print("A.T =", AT.tolist())
print("km_m1_transpose = PASS")
