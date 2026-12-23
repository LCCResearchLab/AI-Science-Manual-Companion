#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Ch2 §6.2 unit vector — NOT sealed
"""

import numpy as np

def cosine_similarity(u, v):
    nu = float(np.linalg.norm(u))
    nv = float(np.linalg.norm(v))
    if nu == 0.0 or nv == 0.0:
        return None
    return float(np.dot(u, v) / (nu * nv))

u = np.array([1.0, 1.0])
v = np.array([10.0, 10.0])
unit_u = u / np.linalg.norm(u)
print("cosine([1,1], [10,10]) =", round(cosine_similarity(u, v), 12))
print("unit_u =", unit_u)
print("unit_v =", v / np.linalg.norm(v))
print("length of unit_u =", round(float(np.linalg.norm(unit_u)), 12))

A = np.array([1.0, 0.0])
B = np.array([1.0, 1.0])
for c in [1.0, 10.0, -2.0, 0.0]:
    result = cosine_similarity(A, c * B)
    if result is None:
        print(f"A vs {c:+.1f} * B: cosine undefined (None)")
    else:
        print(f"A vs {c:+.1f} * B: cosine = {result:+.4f}")
print("cosine([1,1], -10 * [1,1]) =", round(cosine_similarity(u, -10.0 * u), 12))
