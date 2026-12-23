# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise 18 — final integrative laboratory.

Sealed experimental programs are not modified by this file.
"""
import math
import numpy as np

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def predict(x, w, b):
    z = float(np.dot(w, x) + b)
    if z > 0:
        return 1
    return 0

names = ["Apple", "Banana", "Orange", "Another apple"]
X = np.array([[0.6, 0.8], [0.5, 0.0], [0.4, 0.1], [0.4, 0.9]])
y_star = np.array([1, 0, 0, 1])

# Step 1: features
print("features: normalized mass (range 0.10-0.60 kg, clipped), redness score 0-1")

# Step 2: untrained continuity neuron
w0 = np.array([0.5, -0.2])
b0 = 0.10
correct = 0
print("untrained continuity neuron (decide apple if score > 50%):")
for name, x, y in zip(names, X, y_star):
    z = float(np.dot(w0, x) + b0)
    score = sigmoid(z)
    decision = 0
    if score > 0.5:
        decision = 1
    if decision == y:
        correct += 1
    print(f"  {name:13s} z = {z:.2f}  apple score = {100 * score:.2f}%  decision = {decision}  label = {y}")
print(f"untrained correct: {correct} of 4")

# Step 3: train the toy perceptron
eta = 0.5
w = np.array([0.0, 0.0])
b = 0.0
for epoch in range(1, 8):
    mistakes = 0
    for x, y in zip(X, y_star):
        error = int(y) - predict(x, w, b)
        if error != 0:
            mistakes += 1
            w = w + eta * error * x
            b = b + eta * error
    if mistakes == 0:
        break
print("training stopped after epoch", epoch)

# Step 4: parameters and boundary  (w1*x1 + w2*x2 + b = 0  ->  x2 = -(w1/w2)*x1 - b/w2)
print("final w =", np.round(w, 3), " b =", round(b, 3))
print(f"boundary: x2 = {-w[0] / w[1]:.3f} * x1 + {-b / w[1]:.3f}")

# Step 5: inference on an unseen point (no label exists)
unseen = np.array([0.55, 0.85])
z_unseen = float(np.dot(w, unseen) + b)
print(f"unseen {unseen}: z = {z_unseen:+.2f} -> prediction {predict(unseen, w, b)}")
