# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise I6 — vector operations.

Sealed experimental programs are not modified by this file.
"""
import numpy as np
p = np.array([1.0, 2.0])
q = np.array([3.0, -1.0])
print("p + q =", p + q)
print("p - q =", p - q)
print("-2p   =", -2 * p)
print("0p    =", 0 * p)
print("p * q =", p * q)
print("p . q =", float(np.dot(p, q)))
