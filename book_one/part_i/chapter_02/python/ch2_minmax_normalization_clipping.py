#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — min-max normalization with clipping (verified educational).

Manual correspondence: AI Science Manual Chapter Two, Section 1.3
Correction IDs: C2-16, C2-17, C2-19
Class: verified educational demonstration — NOT sealed.
Do not overwrite sealed ch2_feature_scaling.py.
"""

import numpy as np

m_min = 0.10
m_max = 0.60
for m in [0.05, 0.08, 0.24, 0.40, 0.65, 0.75]:
    raw = (m - m_min) / (m_max - m_min)
    clipped = float(np.clip(raw, 0.0, 1.0))
    print(f"mass {m:.2f} kg -> raw {raw:+.2f} -> clipped {clipped:.2f}")
