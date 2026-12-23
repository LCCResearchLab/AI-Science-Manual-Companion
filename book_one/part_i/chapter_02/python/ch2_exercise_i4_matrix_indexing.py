# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise I4 — indexing a weight matrix.

Sealed experimental programs are not modified by this file.
"""
import numpy as np
W = np.array([[1.0, -0.5], [0.2, 0.8], [0.0, 1.0]])
print("W[2, 0] =", W[2, 0])
print("W[1] =", W[1])
print("W[:, 0] =", W[:, 0])
neurons = 4
inputs = 3
print("parameters for 4 neurons x 3 inputs =", neurons * inputs + neurons)
