#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""KM M6 — tensor orders; compatible and incompatible broadcasting."""
import numpy as np
# orders
scalar = np.array(3.)            # order 0
vector = np.array([1., 2.])      # order 1
matrix = np.array([[1., 2.], [3., 4.]])  # order 2
tensor3 = np.zeros((2, 3, 4))    # order 3
assert scalar.ndim == 0 and vector.ndim == 1 and matrix.ndim == 2 and tensor3.ndim == 3
out = matrix + vector  # (2,2)+(2,) ok
assert out.tolist() == [[2., 4.], [4., 6.]]
# incompatible trailing axes
try:
    _ = np.ones((2, 3)) + np.ones((2,))
    raise SystemExit("expected broadcast error")
except ValueError:
    print("incompatible (2,3)+(2,) raised ValueError as expected")
print("orders ndim =", scalar.ndim, vector.ndim, matrix.ndim, tensor3.ndim)
print("compatible (2,2)+(2,) =", out.tolist())
print("km_m6_broadcasting_tensors = PASS")
