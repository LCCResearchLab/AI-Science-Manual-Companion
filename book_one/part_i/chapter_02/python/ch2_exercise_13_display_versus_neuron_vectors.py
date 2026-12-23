# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise 13 — display versus neuron vectors.

Sealed experimental programs are not modified by this file.
"""
import numpy as np

def normalize_mass(m_kg, m_min=0.10, m_max=0.60):
    return float(np.clip((m_kg - m_min) / (m_max - m_min), 0.0, 1.0))

def shape_check(x):
    return x.shape == (2,)

x_display = np.array([0.24, 0.70])   # [mass in kg, redness] - for humans
x_neuron = np.array([0.6, 0.8])      # [normalized mass, redness] - fed to the neuron
w = np.array([0.5, -0.2])
b = 0.10

print("same vector?", np.array_equal(x_display, x_neuron))
print("shape check passes for x_neuron? ", shape_check(x_neuron))
print("shape check passes for x_display?", shape_check(x_display))
z_right = float(np.dot(w, x_neuron) + b)
z_wrong = float(np.dot(w, x_display) + b)   # the mistake this exercise warns about
print("z from x_neuron  =", round(z_right, 12), "(the continuity score)")
print("z from x_display =", round(z_wrong, 12), "(WRONG input: never done in this Manual)")
print("normalize_mass(0.24) =", round(normalize_mass(0.24), 12), "(not 0.6)")
assert abs(z_right - 0.24) < 1e-12
assert abs(z_wrong - 0.08) < 1e-12
