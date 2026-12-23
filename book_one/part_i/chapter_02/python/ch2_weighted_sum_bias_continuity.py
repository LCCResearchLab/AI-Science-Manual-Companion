#!/usr/bin/env python3
"""Chapter Two verified educational laboratory program — NOT sealed.

Manual correspondence: AI Science Manual Chapter Two
Filename: ch2_weighted_sum_bias_continuity.py
"""


import numpy as np
w = np.array([0.5, -0.2])
x = np.array([0.6, 0.8])
b = 0.10
weighted_sum = float(np.dot(w, x))
z = weighted_sum + b
print("weighted_sum =", round(weighted_sum, 12))
print("z = weighted_sum + bias =", round(z, 12))
