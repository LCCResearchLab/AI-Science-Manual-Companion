#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Ch2 §6.1 distance vs cosine — NOT sealed
"""

import numpy as np

def cosine_similarity(u, v):
    nu = float(np.linalg.norm(u))
    nv = float(np.linalg.norm(v))
    if nu == 0.0 or nv == 0.0:
        return None
    return float(np.dot(u, v) / (nu * nv))

A = np.array([1.0, 1.0])
B = np.array([3.0, 3.0])
C = np.array([-1.0, 1.0])
for name, other in [("B", B), ("C", C)]:
    distance = float(np.linalg.norm(A - other))
    cosine = cosine_similarity(A, other)
    print(f"A vs {name}: distance = {distance:.4f}, cosine = {cosine:.4f}")
