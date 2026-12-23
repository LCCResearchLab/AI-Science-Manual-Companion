#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Ch2 §7.4 eval/inference — NOT sealed
"""

import numpy as np

names = ["Apple", "Banana", "Orange", "Another apple"]
X = np.array([[0.6, 0.8], [0.5, 0.0], [0.4, 0.1], [0.4, 0.9]])
y_star = np.array([1, 0, 0, 1])

def predict(x, w, b):
    z = float(np.dot(w, x) + b)
    if z > 0:
        return 1
    return 0

w = np.array([-0.2, 0.8])   # final parameters from training, now fixed
b = -0.5
w_before = w.copy()
b_before = b

correct = 0
print("fixed-model evaluation on the four training rows:")
for name, x, y in zip(names, X, y_star):
    z = float(np.dot(w, x) + b)
    y_hat = predict(x, w, b)
    if y_hat == y:
        correct += 1
    print(f"  {name:13s} z = {z:+.2f}  prediction = {y_hat}  label = {y}")
print(f"training rows correct: {correct} of {len(X)}")

print("inference on unseen illustrative inputs (no labels exist for them):")
for x_new in [np.array([0.55, 0.85]), np.array([0.45, 0.05])]:
    z = float(np.dot(w, x_new) + b)
    print(f"  x = {x_new}  z = {z:+.2f}  prediction = {predict(x_new, w, b)}")
print("parameters unchanged by evaluation and inference?",
      np.array_equal(w, w_before) and b == b_before)
