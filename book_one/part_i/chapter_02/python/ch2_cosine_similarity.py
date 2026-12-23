#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — cosine similarity, including zero-vector limitation.

Hand check:
  A = [1, 0], B = [1, 1]  (45° between them after geometry)
  cos = (A·B) / (||A|| ||B||) = 1 / (1 * sqrt(2)) ≈ 0.7071067811865475

Zero vector: cosine undefined — we detect and report.
"""

from __future__ import annotations

import math
from typing import Optional

import numpy as np


def cosine_similarity(u: np.ndarray, v: np.ndarray) -> Optional[float]:
    nu = float(np.linalg.norm(u))
    nv = float(np.linalg.norm(v))
    if nu == 0.0 or nv == 0.0:
        return None
    return float(np.dot(u, v) / (nu * nv))


A = np.array([1.0, 0.0])
B = np.array([1.0, 1.0])
cos_ab = cosine_similarity(A, B)
print("cosine_similarity(A, B) =", cos_ab)

zero = np.array([0.0, 0.0])
cos_zero = cosine_similarity(A, zero)
print("cosine_similarity(A, zero) =", cos_zero)

if __name__ == "__main__":
    assert cos_ab is not None and abs(cos_ab - (1 / math.sqrt(2))) < 1e-12
    assert cos_zero is None
