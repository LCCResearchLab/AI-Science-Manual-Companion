#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Three — saturation via equal +1 increments."""

import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

pairs = [(0.0, 1.0), (3.0, 4.0), (6.0, 7.0)]
print("input_change | sigmoid_output_change")
deltas = []
for a, b in pairs:
    d = sigmoid(b) - sigmoid(a)
    deltas.append(d)
    print(f"{a:g} -> {b:g} | {d:.6f}")

if __name__ == "__main__":
    assert abs(deltas[0] - 0.231058578) < 1e-6 or abs(deltas[0] - 0.231059) < 5e-6
    assert abs(deltas[1] - 0.029440) < 5e-5
    assert abs(deltas[2] - 0.001562) < 5e-5
    assert deltas[0] > deltas[1] > deltas[2]
