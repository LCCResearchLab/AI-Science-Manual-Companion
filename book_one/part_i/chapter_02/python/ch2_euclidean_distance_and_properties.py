#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §5.2
Corrections: C2-91
"""

import numpy as np
u = np.array([0.24, 0.70])
v = np.array([0.35, 0.90])
d_uv = float(np.linalg.norm(u - v))
d_vu = float(np.linalg.norm(v - u))
print("u - v =", np.round(u - v, 2))
print("distance u to v =", d_uv)
print("distance v to u =", d_vu)
print("symmetric?", abs(d_uv - d_vu) < 1e-12)
print("never negative?", d_uv >= 0)

apple_2f = np.array([0.24, 0.70])    # red apple: mass_kg, redness
tomato_2f = np.array([0.24, 0.70])   # tomato: same two numbers
print("distance apple to tomato =", float(np.linalg.norm(apple_2f - tomato_2f)))
