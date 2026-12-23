#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §4.2
Corrections: C2-56
"""

import numpy as np
w = np.array([0.5, -0.2])
b = 0.10
print("vary redness, normalized mass fixed at 0.6:")
for redness in [0.6, 0.8, 1.0]:
    z = float(np.dot(w, np.array([0.6, redness])) + b)
    print(f"  redness {redness:.1f} -> z = {z:.2f}")
print("vary normalized mass, redness fixed at 0.8:")
for mass in [0.5, 0.6, 0.7]:
    z = float(np.dot(w, np.array([mass, 0.8])) + b)
    print(f"  normalized mass {mass:.1f} -> z = {z:.2f}")
