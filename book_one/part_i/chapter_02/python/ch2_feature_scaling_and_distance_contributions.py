#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §5.3
Corrections: C2-96
"""

import numpy as np

def normalize_mass(m_kg, m_min=0.10, m_max=0.60):
    return (m_kg - m_min) / (m_max - m_min)

representations = [
    ("kilograms",       np.array([0.24, 0.70]),  np.array([0.35, 0.90])),
    ("grams",           np.array([240.0, 0.70]), np.array([350.0, 0.90])),
    ("normalized mass", np.array([normalize_mass(0.24), 0.70]),
                        np.array([normalize_mass(0.35), 0.90])),
]
for name, p, q in representations:
    squared = (p - q) ** 2
    distance = float(np.sqrt(np.sum(squared)))
    mass_share = float(squared[0] / np.sum(squared))
    print(f"{name:16s} distance = {distance:.6f}   mass share = {100 * mass_share:.4f}%")
