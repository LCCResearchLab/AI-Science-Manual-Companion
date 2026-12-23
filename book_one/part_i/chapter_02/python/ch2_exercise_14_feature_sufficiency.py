# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise 14 — feature sufficiency.

Sealed experimental programs are not modified by this file.
"""
import numpy as np

# [mass_kg, redness, sweetness_index] - illustrative, not measured.
objects = [
    ("red apple",      np.array([0.24, 0.70, 0.60]), 1),
    ("tomato",         np.array([0.24, 0.70, 0.15]), 0),
    ("sweeter tomato", np.array([0.24, 0.70, 0.55]), 0),
    ("greener apple",  np.array([0.20, 0.30, 0.55]), 1),
]

def rule_redness_only(v):
    if v[1] > 0.5:
        return 1
    return 0

def rule_redness_and_sweetness(v):
    if v[1] > 0.5 and v[2] > 0.4:
        return 1
    return 0

correct_one = 0
correct_two = 0
print("object           label  redness-only  redness+sweetness")
for name, v, label in objects:
    one = rule_redness_only(v)
    two = rule_redness_and_sweetness(v)
    if one == label:
        correct_one += 1
    if two == label:
        correct_two += 1
    print(f"{name:16s} {label:5d}  {one:12d}  {two:17d}")
print(f"correct answers: redness-only {correct_one} of 4, redness+sweetness {correct_two} of 4")
