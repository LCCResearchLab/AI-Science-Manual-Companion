#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — a two-parameter gradient by hand and in code.

Bowl-shaped loss: L(w1, w2) = (w1 - 3)^2 + (w2 + 1)^2, minimum at (3, -1).
Partials: dL/dw1 = 2 (w1 - 3), dL/dw2 = 2 (w2 + 1).
"""

import math


def loss(w1, w2):
    return (w1 - 3.0) ** 2 + (w2 + 1.0) ** 2


def grad_hand(w1, w2):
    return 2.0 * (w1 - 3.0), 2.0 * (w2 + 1.0)


def grad_numeric(w1, w2, h=1e-5):
    g1 = (loss(w1 + h, w2) - loss(w1 - h, w2)) / (2 * h)
    g2 = (loss(w1, w2 + h) - loss(w1, w2 - h)) / (2 * h)
    return g1, g2


w1, w2 = 1.0, 1.0
L0 = loss(w1, w2)
print(f"start (w1, w2) = ({w1}, {w2}), L = {L0:.4f}")

print()
print("Explicit nudges of size 0.001, one parameter at a time")
fwd1 = (loss(w1 + 0.001, w2) - L0) / 0.001
fwd2 = (loss(w1, w2 + 0.001) - L0) / 0.001
print(f"  nudge w1: L(1.001, 1) = {loss(1.001, 1.0):.6f}, rate = {fwd1:.4f}")
print(f"  nudge w2: L(1, 1.001) = {loss(1.0, 1.001):.6f}, rate = {fwd2:.4f}")

g_hand = grad_hand(w1, w2)
g_num = grad_numeric(w1, w2)
print()
print(f"hand gradient    = ({g_hand[0]:.4f}, {g_hand[1]:.4f})")
print(f"central gradient = ({g_num[0]:.10f}, {g_num[1]:.10f})")
norm = math.hypot(*g_hand)
print(f"gradient length  = sqrt(4^2 + 4^2) = {norm:.4f}")
print(f"downhill direction (negative gradient) = ({-g_hand[0]:.4f}, {-g_hand[1]:.4f})")

ETA = 0.1
print()
print(f"Gradient descent on two weights, eta = {ETA}")
print("step | w1 | w2 | L | dL/dw1 | dL/dw2")
trace = []
for step in range(6):
    g1, g2 = grad_hand(w1, w2)
    trace.append((w1, w2, loss(w1, w2)))
    print(f"{step} | {w1:.4f} | {w2:.4f} | {loss(w1, w2):.4f} | {g1:+.4f} | {g2:+.4f}")
    w1, w2 = w1 - ETA * g1, w2 - ETA * g2

if __name__ == "__main__":
    assert abs(L0 - 8.0) < 1e-12
    assert g_hand == (-4.0, 4.0)
    assert abs(g_num[0] - g_hand[0]) < 1e-8 and abs(g_num[1] - g_hand[1]) < 1e-8
    assert abs(trace[1][0] - 1.4) < 1e-12 and abs(trace[1][1] - 0.6) < 1e-12
    assert abs(trace[1][2] - 5.12) < 1e-12 and abs(trace[2][2] - 3.2768) < 1e-12
    assert all(a[2] > b[2] for a, b in zip(trace, trace[1:]))
    print("CHECK: hand gradient = numeric gradient; loss falls every step -> PASS")
