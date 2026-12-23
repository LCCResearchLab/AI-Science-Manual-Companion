#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — dimension mismatch demonstration (verified educational; NOT sealed).

Manual: Section 4.6
"""

import numpy as np
W = np.array([[0.5, -0.2], [0.1, 0.3]])
bad = np.array([0.6, 0.8, 0.1])
print("W shape:", W.shape, " bad shape:", bad.shape)
try:
    W @ bad
    print("no error (unexpected)")
except ValueError as exc:
    print("error type:", type(exc).__name__)
good = np.array([0.6, 0.8])
print("corrected W @ x =", W @ good)
