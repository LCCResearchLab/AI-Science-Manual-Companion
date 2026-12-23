#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — preview: repeated gradient steps on one sigmoid neuron and one example.

Not a training procedure on data (Chapters Seven and Twelve). It shows how each
weight change, chosen by the derivative, lowers the error, and how a saturated
neuron (Chapter Three) learns slowly because its slope is tiny.
"""

import math

x1, x2, y = 0.6, 0.8, 1.0
ETA = 1.0
STEPS = 5


def sigmoid(t):
    return 1.0 / (1.0 + math.exp(-t))


def run(w1, w2, b, label):
    print(label)
    print("step | w1 | w2 | b | z | a | L")
    losses = []
    for step in range(STEPS + 1):
        z = w1 * x1 + w2 * x2 + b
        a = sigmoid(z)
        L = (a - y) ** 2
        losses.append(L)
        print(f"{step} | {w1:.4f} | {w2:.4f} | {b:.4f} | {z:.4f} | {a:.4f} | {L:.6f}")
        dL_dz = 2 * (a - y) * a * (1 - a)
        w1, w2, b = w1 - ETA * dL_dz * x1, w2 - ETA * dL_dz * x2, b - ETA * dL_dz
    return losses


healthy = run(0.5, -0.2, 0.10, "Neuron starting at z = 0.24 (steep part of sigmoid)")
print()
saturated = run(0.5, -0.2, -6.0, "Same neuron with b = -6.0, so z = -5.86 (flat part of sigmoid)")

drop_h = healthy[0] - healthy[-1]
drop_s = saturated[0] - saturated[-1]
print()
print(f"loss reduction after {STEPS} steps: healthy {drop_h:.6f}, saturated {drop_s:.6f}")

if __name__ == "__main__":
    assert all(a > b for a, b in zip(healthy, healthy[1:]))
    assert all(a > b for a, b in zip(saturated, saturated[1:]))
    assert drop_h > 10 * drop_s
    print("CHECK: loss falls every step; saturated neuron learns far more slowly -> PASS")
