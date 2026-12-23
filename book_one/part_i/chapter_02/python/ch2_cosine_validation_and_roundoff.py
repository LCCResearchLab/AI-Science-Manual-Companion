#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §6.5
Corrections: C2-123
"""

import math
import numpy as np

def cosine_similarity(u, v):
    """Cosine similarity of two finite real 1-D arrays of equal length.

    Returns None when either vector has length zero. Teaching function:
    matrices, batches and nan/infinite entries are not handled.
    """
    if u.ndim != 1 or v.ndim != 1:
        raise ValueError("inputs must be 1-D vectors (one axis each)")
    if u.shape != v.shape:
        raise ValueError("vectors must have the same number of components")
    nu = float(np.linalg.norm(u))
    nv = float(np.linalg.norm(v))
    if nu == 0.0 or nv == 0.0:
        return None
    return float(np.dot(u, v) / (nu * nv))

def angle_degrees(cos_value, tolerance=1e-9):
    """Angle from a cosine; repairs only tiny roundoff outside [-1, 1]."""
    if cos_value > 1.0 + tolerance or cos_value < -1.0 - tolerance:
        raise ValueError("cosine far outside [-1, 1]: a real error, not roundoff")
    clipped = float(np.clip(cos_value, -1.0, 1.0))
    return math.degrees(math.acos(clipped))

A = np.array([1.0, 0.0])
B = np.array([1.0, 1.0])
perpendicular = np.array([0.0, 1.0])
zero = np.array([0.0, 0.0])
print("cosine_similarity(A, B) =", cosine_similarity(A, B))
print("cosine_similarity(A, zero) =", cosine_similarity(A, zero))

for name, other in [("B", B), ("perpendicular", perpendicular), ("A itself", A), ("zero", zero)]:
    value = cosine_similarity(A, other)
    if value is None:
        print(f"A vs {name}: undefined (None)")
    else:
        print(f"A vs {name}: cosine = {value:.4f}, angle = {angle_degrees(value):.2f} degrees")

print("tiny roundoff 1.0000000000000002 ->", angle_degrees(1.0000000000000002), "degrees")
try:
    angle_degrees(1.5)
except ValueError as exc:
    print("cosine 1.5 rejected:", exc)
