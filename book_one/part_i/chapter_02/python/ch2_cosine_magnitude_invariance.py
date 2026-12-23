#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — cosine ignores magnitude after normalization.

Hand check:
  u=[1,1], v=[10,10]
  both normalize to [1/sqrt(2), 1/sqrt(2)]
  cos(u,v)=1
"""

import math
import numpy as np


def cosine_similarity(u, v):
    nu = float(np.linalg.norm(u))
    nv = float(np.linalg.norm(v))
    if nu == 0.0 or nv == 0.0:
        return None
    return float(np.dot(u, v) / (nu * nv))


u = np.array([1.0, 1.0])
v = np.array([10.0, 10.0])
cos_uv = cosine_similarity(u, v)
print("cosine([1,1], [10,10]) =", 1.0 if cos_uv is not None and abs(cos_uv - 1.0) < 1e-12 else cos_uv)
print("unit_u =", u / np.linalg.norm(u))
print("unit_v =", v / np.linalg.norm(v))

if __name__ == "__main__":
    assert cos_uv is not None and abs(cos_uv - 1.0) < 1e-12
    assert np.allclose(u / np.linalg.norm(u), v / np.linalg.norm(v))
