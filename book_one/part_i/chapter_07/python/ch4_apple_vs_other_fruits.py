#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — reducing apple loss does not prove general fruit competence.

Reuses:
- Continuity apple-like sample x=[0.6,0.8] with target 1
- Chapter Three XOR fruit baskets (sweet, red) in {0,1}^2 with keep labels
  POINTS from frozen Ch3: ((0,0),0), ((0,1),1), ((1,0),1), ((1,1),0)

After a few apple-focused updates, evaluate XOR baskets with the same weights.
"""

import math

# Continuity apple-like features / initial weights
w1, w2, b = 0.5, -0.2, 0.10
x_apple = (0.6, 0.8)
y_apple = 1.0

# Frozen Chapter Three XOR teaching baskets (original dataset)
XOR_BASKETS = [
    ((0.0, 0.0), 0),
    ((0.0, 1.0), 1),
    ((1.0, 0.0), 1),
    ((1.0, 1.0), 0),
]


def sigmoid(z: float) -> float:
    return 1.0 / (1.0 + math.exp(-z))


def predict(w1, w2, b, x):
    z = w1 * x[0] + w2 * x[1] + b
    a = sigmoid(z)
    return z, a


def apple_loss(w1, w2, b):
    _, a = predict(w1, w2, b, x_apple)
    return a, (a - y_apple) ** 2


def xor_table(w1, w2, b):
    rows = []
    correct = 0
    for x, y in XOR_BASKETS:
        z, a = predict(w1, w2, b, x)
        pred = 1 if a >= 0.5 else 0
        correct += int(pred == y)
        rows.append((x[0], x[1], y, a, pred))
    return rows, correct


print("BEFORE apple-focused learning")
a0, L0 = apple_loss(w1, w2, b)
print(f"  apple a={a0:.6f}, L={L0:.6f}")
rows0, c0 = xor_table(w1, w2, b)
print("  XOR baskets (sweet, red, true, a, pred):")
for r in rows0:
    print(f"    {r}")
print(f"  XOR accuracy = {c0}/4")

# A few gradient steps on APPLE ONLY
eta = 0.5
for step in range(5):
    z, a = predict(w1, w2, b, x_apple)
    da_dz = a * (1 - a)
    dL_da = 2 * (a - y_apple)
    # grads
    g_w1 = dL_da * da_dz * x_apple[0]
    g_w2 = dL_da * da_dz * x_apple[1]
    g_b = dL_da * da_dz * 1.0
    w1 -= eta * g_w1
    w2 -= eta * g_w2
    b -= eta * g_b

print()
print("AFTER 5 apple-only learning steps")
a1, L1 = apple_loss(w1, w2, b)
print(f"  apple a={a1:.6f}, L={L1:.6f}")
rows1, c1 = xor_table(w1, w2, b)
print("  XOR baskets (sweet, red, true, a, pred):")
for r in rows1:
    print(f"    {r}")
print(f"  XOR accuracy = {c1}/4")
print()
print("Educational conclusion:")
print("  Apple loss fell, but XOR accuracy need not become 4/4.")
print("  Reducing error on one apple does not establish general fruit competence.")

if __name__ == "__main__":
    assert L1 < L0
    # Do not require XOR improvement — the point is independence of claims
    print("CHECK: apple loss decreased; other-fruit competence not assumed -> PASS")
