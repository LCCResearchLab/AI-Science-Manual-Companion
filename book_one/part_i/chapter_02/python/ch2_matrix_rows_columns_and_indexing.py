#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two verified educational laboratory program — NOT sealed.

Manual correspondence: AI Science Manual Chapter Two
Filename: ch2_matrix_rows_columns_and_indexing.py
"""


import numpy as np
W = np.array([
    [1.0, -0.5],
    [0.2,  0.8],
    [0.0,  1.0],
])
print(W)
print("shape =", W.shape)
print("W[0, 1] =", W[0, 1], "(maths: row 1, column 2)")
print("row W[0] =", W[0], "(weights of neuron 1)")
print("column W[:, 1] =", W[:, 1], "(weights attached to redness)")
print("number of weights =", W.size)
