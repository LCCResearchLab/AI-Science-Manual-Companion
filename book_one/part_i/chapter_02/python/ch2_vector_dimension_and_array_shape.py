#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §3.2
Corrections: C2-41
"""

import numpy as np

# Illustrative continuity features (not a new measured experiment)
weight_kg = 0.24    # mass in kilograms (everyday name "weight")
redness = 0.70
x = np.array([weight_kg, redness])
print("feature vector x =", x)
print("shape =", x.shape)
