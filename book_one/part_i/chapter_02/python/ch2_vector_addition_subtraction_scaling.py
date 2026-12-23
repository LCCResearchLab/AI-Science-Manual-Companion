#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two verified educational laboratory program — NOT sealed.

Manual correspondence: AI Science Manual Chapter Two
Filename: ch2_vector_addition_subtraction_scaling.py
"""


import numpy as np
a = np.array([2.0, 0.5])
b = np.array([0.5, 2.0])
print("a + b      =", a + b)
print("a - b      =", a - b)
print("a + (-1)*b =", a + (-1) * b)
print("3 * a      =", 3 * a)
print("-3 * a     =", -3 * a)
print("0 * a      =", 0 * a)

fruit_monday = np.array([0.24, 0.70])   # [mass_kg, redness]
fruit_friday = np.array([0.26, 0.75])
change = fruit_friday - fruit_monday
print("change Monday -> Friday =", np.round(change, 2))
print("Monday + change         =", np.round(fruit_monday + change, 2))
