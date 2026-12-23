#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Ch2 §7.4 perceptron training — NOT sealed
"""

import numpy as np

# Illustrative binary training set, in this fixed order (not measured data).
names = ["Apple", "Banana", "Orange", "Another apple"]
X = np.array([[0.6, 0.8],
              [0.5, 0.0],
              [0.4, 0.1],
              [0.4, 0.9]])
y_star = np.array([1, 0, 0, 1])

def predict(x, w, b):
    z = float(np.dot(w, x) + b)
    if z > 0:
        return 1
    return 0

eta = 0.5                  # learning rate
w = np.array([0.0, 0.0])   # initial weights
b = 0.0                    # initial bias
presentations = 0
updates = 0

for epoch in range(1, 8):
    mistakes = 0
    for name, x, y in zip(names, X, y_star):
        presentations += 1
        z = float(np.dot(w, x) + b)
        y_hat = predict(x, w, b)
        error = int(y) - y_hat
        print(f"{presentations:2d} {name:13s} z = {z:+.3f}  y_hat = {y_hat}  y* = {y}  e = {error:2d}")
        if error != 0:
            mistakes += 1
            updates += 1
            w = w + eta * error * x
            b = b + eta * error
            print(f"     update -> w = {np.round(w, 3)}, b = {round(b, 3)}")
    print(f"epoch {epoch}: mistakes = {mistakes}, w = {np.round(w, 3)}, b = {round(b, 3)}")
    if mistakes == 0:
        break

print("total sample presentations =", presentations)
print("total parameter updates    =", updates)
