#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — Chapter Three saturation, now measured with derivatives.

sigmoid(z) = 1 / (1 + e^(-z));  sigmoid'(z) = sigmoid(z) * (1 - sigmoid(z)).
"""

import math


def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))


def sigmoid_slope(z):
    s = sigmoid(z)
    return s * (1.0 - s)


def central_diff(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2.0 * h)


print("z | sigmoid(z) | slope sigmoid'(z) | central difference")
worst = 0.0
slopes = {}
for z in [-6.0, -3.0, 0.0, 0.24, 1.0, 3.0, 4.0, 6.0, 7.0]:
    d = sigmoid_slope(z)
    n = central_diff(sigmoid, z)
    worst = max(worst, abs(d - n))
    slopes[z] = d
    print(f"{z:g} | {sigmoid(z):.6f} | {d:.6f} | {n:.6f}")
print(f"largest |hand - numeric| = {worst:.1e}")

print()
print("Chapter Three equal +1 steps, explained by slopes")
print("interval | output change (Ch3) | slope at start | slope at end")
for a, b in [(0.0, 1.0), (3.0, 4.0), (6.0, 7.0)]:
    print(f"{a:g} -> {b:g} | {sigmoid(b) - sigmoid(a):.6f} | {sigmoid_slope(a):.6f} | {sigmoid_slope(b):.6f}")

print()
print("Ratio of slopes: centre versus saturated")
print(f"  sigmoid'(0) / sigmoid'(6) = {slopes[0.0] / slopes[6.0]:.1f}")

print()
print("Effect on learning a weight: da/dw1 = sigmoid'(z) * x1 with x1 = 0.6")
for z in [0.24, 6.0]:
    print(f"  z = {z:g}: da/dw1 = {sigmoid_slope(z) * 0.6:.6f}")

print()
print("Other activations at z = 0.24 and z = 6")
for z in [0.24, 6.0]:
    t = math.tanh(z)
    relu_slope = 1.0 if z > 0 else 0.0
    print(f"  z = {z:g}: tanh' = 1 - tanh^2 = {1 - t * t:.6f}; ReLU' = {relu_slope:g}")

if __name__ == "__main__":
    assert worst < 1e-9
    assert abs(slopes[0.0] - 0.25) < 1e-15
    assert abs(slopes[0.24] - 0.246434) < 1e-6
    assert slopes[0.0] > slopes[3.0] > slopes[6.0]
    assert abs(slopes[6.0] - 0.002467) < 1e-6
    print("CHECK: slope peaks at 0.25 and collapses in the flat region -> PASS")
