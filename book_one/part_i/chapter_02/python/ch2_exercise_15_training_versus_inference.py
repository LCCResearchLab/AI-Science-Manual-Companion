# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise 15 — training versus inference.

Sealed experimental programs are not modified by this file.
"""
import numpy as np

# Same illustrative binary table as Sections 7.3 and 7.4 (not measured data).
X = np.array([[0.6, 0.8], [0.5, 0.0], [0.4, 0.1], [0.4, 0.9]])
y_star = np.array([1, 0, 0, 1])

def predict(x, w, b):
    z = float(np.dot(w, x) + b)
    if z > 0:
        return 1
    return 0

def train(X, y_star, eta=0.5, max_epochs=7):
    w = np.array([0.0, 0.0])
    b = 0.0
    for epoch in range(max_epochs):
        mistakes = 0
        for x, y in zip(X, y_star):
            error = int(y) - predict(x, w, b)
            if error != 0:
                mistakes += 1
                w = w + eta * error * x
                b = b + eta * error
        if mistakes == 0:
            break
    return w, b

X_before = X.copy()
y_before = y_star.copy()
w, b = train(X, y_star)                       # TRAINING changes w and b
print("after training: w =", np.round(w, 3), " b =", round(float(b), 3))
print("training data unchanged by training?",
      np.array_equal(X, X_before) and np.array_equal(y_star, y_before))

w_fixed = w.copy()
b_fixed = b
print("before inference: w =", np.round(w, 3), " b =", round(float(b), 3))
for name, x_new in [("unseen A", np.array([0.55, 0.85])), ("unseen B", np.array([0.45, 0.05]))]:
    z = float(np.dot(w, x_new) + b)
    print(f"inference {name} {x_new}: z = {z:+.2f} -> prediction {predict(x_new, w, b)}")
print("after inference:  w =", np.round(w, 3), " b =", round(float(b), 3))
print("parameters unchanged by inference?",
      np.array_equal(w, w_fixed) and b == b_fixed)
