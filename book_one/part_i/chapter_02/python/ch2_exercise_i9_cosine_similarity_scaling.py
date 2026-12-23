# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise I9 — cosine under scaling.

Sealed experimental programs are not modified by this file.
"""
import numpy as np

def cosine_similarity(u, v):
    nu = float(np.linalg.norm(u))
    nv = float(np.linalg.norm(v))
    if nu == 0.0 or nv == 0.0:
        return None
    return float(np.dot(u, v) / (nu * nv))

u = np.array([2.0, 1.0])
v = np.array([1.0, 3.0])
print("cos(u, v)  =", round(cosine_similarity(u, v), 4))
print("cos(u, 3v) =", round(cosine_similarity(u, 3 * v), 4))
print("cos(u, -v) =", round(cosine_similarity(u, -1 * v), 4))
print("cos(u, 0v) =", cosine_similarity(u, 0 * v))
