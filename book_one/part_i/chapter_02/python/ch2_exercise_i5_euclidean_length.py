# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise I5 — same length, different direction.

Sealed experimental programs are not modified by this file.
"""
import numpy as np
u = np.array([3.0, 4.0])
v = np.array([4.0, -3.0])
print("length u =", float(np.linalg.norm(u)))
print("length v =", float(np.linalg.norm(v)))
print("dot u.v =", float(np.dot(u, v)))
print("cosine =", float(np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v))))
print("u - v =", u - v)
print("distance =", round(float(np.linalg.norm(u - v)), 4))
