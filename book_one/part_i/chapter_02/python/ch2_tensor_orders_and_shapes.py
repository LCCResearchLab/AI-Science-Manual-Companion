#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational lab — NOT sealed.
"""

import numpy as np
s = np.array(5.0)
v = np.array([0.6, 0.8])
row = np.array([[0.6, 0.8]])
col = np.array([[0.6], [0.8]])
print("scalar shape:", s.shape, " axes:", s.ndim)
print("vector shape:", v.shape, " axes:", v.ndim)
print("row shape:", row.shape, " axes:", row.ndim)
print("column shape:", col.shape, " axes:", col.ndim)
print("column array =")
print(col)
