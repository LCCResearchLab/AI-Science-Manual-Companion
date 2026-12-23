#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Three — affine 3/4 achievable; 4/4 impossible (proof support + demo)."""

POINTS = [
    ((0.0, 0.0), 0),
    ((0.0, 1.0), 1),
    ((1.0, 0.0), 1),
    ((1.0, 1.0), 0),
]

def predict(w1, w2, b, x):
    return 1 if (w1 * x[0] + w2 * x[1] + b) >= 0 else 0

def accuracy(w1, w2, b):
    return sum(predict(w1, w2, b, x) == y for x, y in POINTS)

# Explicit 3/4 example
w1, w2, b = 1.0, 1.0, -0.5
acc34 = accuracy(w1, w2, b)
print("example_3of4_params w1,w2,b =", w1, w2, b)
print("example_3of4_accuracy =", acc34, "/ 4")
for x, y in POINTS:
    z = w1 * x[0] + w2 * x[1] + b
    print(f"  x={x} z={z} pred={predict(w1,w2,b,x)} true={y}")

# Grid search (illustration only — not a proof)
import itertools
best = 0
for W1, W2, B in itertools.product([-2, -1, -0.5, 0, 0.5, 1, 2], repeat=3):
    best = max(best, accuracy(W1, W2, B))
print("grid_best_accuracy =", best, "/ 4  (illustration only)")

if __name__ == "__main__":
    assert acc34 == 3
    assert best == 3
