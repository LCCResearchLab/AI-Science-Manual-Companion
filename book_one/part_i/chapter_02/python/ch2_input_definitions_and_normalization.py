#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — input definitions and mass normalization (verified educational).

Manual correspondence: AI Science Manual Chapter Two, Section 1.3
Correction ID: C2-20
Class: verified educational demonstration — NOT sealed.
Related sealed cite for z: ch2_dot_product.py (unchanged).
"""

import numpy as np

def normalize_mass(m_kg, m_min=0.10, m_max=0.60):
    """Min-max mass normalization onto [0, 1]. Illustrative teaching range."""
    if m_max <= m_min:
        raise ValueError("m_max must be greater than m_min")
    score = (m_kg - m_min) / (m_max - m_min)
    return float(np.clip(score, 0.0, 1.0))

# Display vector: physical units for humans to read (illustrative).
weight_kg = 0.24
redness_display = 0.70
x_display = np.array([weight_kg, redness_display])

# Same formula on the display mass does NOT produce the continuity input 0.6:
print("normalize_mass(0.24) =", round(normalize_mass(0.24), 12), " (not 0.6)")
print("normalize_mass(0.40) =", round(normalize_mass(0.40), 12), " (example that equals 0.6)")

# Continuity neuron inputs: separately preserved teaching values with those names.
normalized_mass = 0.6   # educational name; NOT normalize_mass(0.24)
redness = 0.8           # already on [0, 1]
x_neuron = np.array([normalized_mass, redness])
w = np.array([0.5, -0.2])
b = 0.10

z = float(np.dot(w, x_neuron) + b)
print("x_display =", x_display, " (kg, redness)")
print("x_neuron  =", x_neuron, " (normalized mass, redness)")
print("same vector?", np.array_equal(x_display, x_neuron))
print("z from x_neuron =", round(z, 12))
assert abs(z - 0.24) < 1e-12
assert abs(normalize_mass(0.40) - 0.6) < 1e-12
assert abs(normalize_mass(0.24) - 0.6) > 0.1
