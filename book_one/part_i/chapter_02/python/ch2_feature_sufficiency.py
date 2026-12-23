#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — feature sufficiency toy rules (verified educational).

Manual correspondence: AI Science Manual Chapter Two, Section 1.4
Correction IDs: C2-24, C2-25
Class: verified educational demonstration — NOT sealed.
Do not overwrite sealed ch2_feature_scaling.py.
"""

import numpy as np

# Illustrative samples: [mass_kg, redness, sweetness_index]. Not measured data.
samples = [
    ("red apple",     np.array([0.24, 0.70, 0.60]), 1),
    ("tomato",        np.array([0.24, 0.70, 0.15]), 0),
    ("greener apple", np.array([0.20, 0.30, 0.55]), 1),
]

def toy_rule_two_features(v):
    """Receives [mass, redness]; uses only redness."""
    if v[1] > 0.5:
        return 1
    return 0

def toy_rule_three_features(v):
    """Receives [mass, redness, sweetness]; uses only redness and sweetness."""
    if v[1] > 0.5 and v[2] > 0.4:
        return 1
    return 0

red_apple = samples[0][1]
tomato = samples[1][1]
print("first two features equal (red apple vs tomato)?",
      np.array_equal(red_apple[:2], tomato[:2]))
print("object         label  two-feature  three-feature")
for name, v, label in samples:
    two = toy_rule_two_features(v[:2])
    three = toy_rule_three_features(v)
    print(f"{name:14s} {label:5d}  {two:11d}  {three:13d}")
print("same input twice gives same output?",
      toy_rule_two_features(red_apple[:2]) == toy_rule_two_features(red_apple[:2]))
