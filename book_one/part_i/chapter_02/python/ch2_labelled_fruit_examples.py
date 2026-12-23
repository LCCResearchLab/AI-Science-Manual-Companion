#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — labelled fruit examples (verified educational demonstration).

Manual correspondence: AI Science Manual Chapter Two, Section 1.1
Correction IDs: C2-06, C2-07, C2-08
Class: verified educational demonstration (illustrative data) — NOT sealed.
Not one of the ten sealed experimental scripts in Appendix E.
"""

import numpy as np

# Illustrative labelled examples for the apple question (not measured data).
# Features: [mass_kg, redness]   Label y*: 1 = apple, 0 = not-apple
examples = [
    ("red apple",   np.array([0.24, 0.70]), 1),
    ("green apple", np.array([0.20, 0.15]), 1),
    ("banana",      np.array([0.12, 0.05]), 0),
    ("lemon",       np.array([0.10, 0.02]), 0),
]
for name, features, label in examples:
    print(f"{name:12s} features={features} label y*={label}")
