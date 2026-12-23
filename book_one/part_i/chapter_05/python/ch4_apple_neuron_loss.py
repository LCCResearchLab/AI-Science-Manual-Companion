#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — continuity neuron as illustrative apple classifier.

Continuity (Ch2/Ch3): w=[0.5,-0.2], x=[0.6,0.8], b=0.10 -> z=0.24
Interpret as apple-like sample with desired label y_star = 1.0
Loss L = (a - 1)^2 where a = sigmoid(z)
"""

import math

w1, w2, b = 0.5, -0.2, 0.10
x1, x2 = 0.6, 0.8
y_star = 1.0


def sigmoid(z: float) -> float:
    return 1.0 / (1.0 + math.exp(-z))


def forward(w1, w2, b):
    z = w1 * x1 + w2 * x2 + b
    a = sigmoid(z)
    L = (a - y_star) ** 2
    return z, a, L


z, a, L = forward(w1, w2, b)
print("Illustrative apple sample (continuity features)")
print(f"  x = [{x1}, {x2}]  (reuse Ch2/Ch3 continuity inputs; not a new dataset)")
print(f"  w = [{w1}, {w2}], b = {b}")
print(f"  z = {z:.4f}")
print(f"  a = sigmoid(z) = {a:.6f}")
print(f"  desired apple label y* = {y_star:.4f}")
print(f"  loss L=(a-1)^2 = {L:.6f}")

# Partials of a and L w.r.t. w1
da_dz = a * (1.0 - a)
dz_dw1 = x1
da_dw1 = da_dz * dz_dw1
dL_da = 2.0 * (a - y_star)
dL_dw1 = dL_da * da_dw1
print()
print("Why the apple score must change when w1 changes")
print(f"  partial a / partial w1 = {da_dw1:.6f}")
print(f"  partial L / partial w1 = {dL_dw1:.6f}")
print("  Because dL/dw1 < 0, increasing w1 locally reduces apple loss.")

# One learning step
eta = 0.5
w1_new = w1 - eta * dL_dw1
z2, a2, L2 = forward(w1_new, w2, b)
print()
print(f"One learning step on w1 only, eta = {eta}")
print(f"  w1: {w1:.6f} -> {w1_new:.6f}")
print(f"  a : {a:.6f} -> {a2:.6f}")
print(f"  L : {L:.6f} -> {L2:.6f}")

if __name__ == "__main__":
    assert abs(z - 0.24) < 1e-12
    assert abs(a - 0.5597136492671929) < 1e-12
    assert L2 < L
    print("CHECK: apple continuity neuron loss decreases after a principled step -> PASS")
