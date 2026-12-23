#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Ch2 §4.2 three multiplications — NOT sealed
"""

import math
import numpy as np

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

# Illustrative binary teaching set. Not measured data.
objects = ["Apple", "Banana", "Orange", "Another apple"]
X = np.array([[0.6, 0.8],   # apple
              [0.5, 0.0],   # banana
              [0.4, 0.1],   # orange
              [0.4, 0.9]])  # another apple
y_binary = np.array([1, 0, 0, 1])  # 1 = apple, 0 = not-apple

print("Binary teaching set (features only; labels separate):")
for name, x, y in zip(objects, X, y_binary):
    print(f"  {name:14s} x={x}  label={y}")

# Continuity apple neuron - locked untrained weights (not educated yet).
w_apple = np.array([0.5, -0.2])
b_apple = 0.10
z_apple = float(np.dot(w_apple, X[0]) + b_apple)
z_banana = float(np.dot(w_apple, X[1]) + b_apple)
print("untrained continuity apple neuron:")
print(f"  apple  z={z_apple:.2f}  apple score={100*sigmoid(z_apple):.2f}%")
print(f"  banana z={z_banana:.2f}  apple score={100*sigmoid(z_banana):.2f}%")
print("  banana scores HIGHER than apple - untrained neuron fails recognition")

# Untrained three-class layer (illustrative). Row 0 = continuity apple neuron.
W = np.array([[ 0.5, -0.2],
              [-0.3,  0.4],
              [ 0.2,  0.1]])
b = np.array([0.10, 0.05, -0.05])
classes = ["apple", "banana", "orange"]   # fixed category order
for label, x in [("first apple", X[0]), ("banana", X[1])]:
    z = W @ x + b
    print(f"multiclass scores on {label} (untrained):")
    for name, score in zip(classes, z):
        print(f"  z_{name} = {round(float(score), 12)}")
    print("  largest score ->", classes[int(np.argmax(z))])
print("one-hot labels: apple", np.array([1, 0, 0]), " banana", np.array([0, 1, 0]))
