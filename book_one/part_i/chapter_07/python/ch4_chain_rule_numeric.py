#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — chain rule for compositions, checked numerically.

Example 1: inner u = 2x + 1 (Chapter Three), outer y = u^2.
Example 2: continuity neuron z = w1*x1 + w2*x2 + b, activation a = sigmoid(z).
"""

import math

H = 1e-5
TOL = 1e-8


def central_diff(f, x, h=H):
    return (f(x + h) - f(x - h)) / (2.0 * h)


# Example 1
x = 0.24
u = 2 * x + 1
y = u ** 2
dy_du = 2 * u
du_dx = 2.0
chain = dy_du * du_dx
expanded = 8 * x + 4
numeric1 = central_diff(lambda t: (2 * t + 1) ** 2, x)

print("Example 1: y = (2x + 1)^2 at x = 0.24")
print(f"  inner  u = 2x + 1      = {u:.4f}   du/dx = {du_dx:.4f}")
print(f"  outer  y = u^2         = {y:.4f}   dy/du = 2u = {dy_du:.4f}")
print(f"  chain rule dy/dx = dy/du * du/dx = {dy_du:.4f} * {du_dx:.4f} = {chain:.4f}")
print(f"  expand first: y = 4x^2 + 4x + 1, dy/dx = 8x + 4 = {expanded:.4f}")
print(f"  central difference = {numeric1:.10f}")


# Example 2
w1, w2, b = 0.5, -0.2, 0.10
x1, x2 = 0.6, 0.8


def sigmoid(t):
    return 1.0 / (1.0 + math.exp(-t))


def activation_of_w1(v):
    return sigmoid(v * x1 + w2 * x2 + b)


z = w1 * x1 + w2 * x2 + b
a = sigmoid(z)
da_dz = a * (1 - a)
dz_dw1 = x1
chain2 = da_dz * dz_dw1
numeric2 = central_diff(activation_of_w1, w1)

print()
print("Example 2: a = sigmoid(w1*x1 + w2*x2 + b), slope with respect to w1")
print(f"  z = {z:.4f}, a = sigmoid(z) = {a:.6f}")
print(f"  da/dz = a(1 - a) = {da_dz:.6f}")
print(f"  dz/dw1 = x1 = {dz_dw1:.4f}")
print(f"  chain rule da/dw1 = {da_dz:.6f} * {dz_dw1:.4f} = {chain2:.6f}")
print(f"  central difference = {numeric2:.10f}")

err1 = abs(chain - numeric1)
err2 = abs(chain2 - numeric2)
print()
print(f"|chain - numeric| example 1 = {err1:.2e}; example 2 = {err2:.2e} (tolerance {TOL:g})")

if __name__ == "__main__":
    assert abs(chain - 5.92) < 1e-12 and abs(expanded - 5.92) < 1e-12
    assert err1 < TOL and err2 < TOL
    assert abs(chain2 - 0.147861) < 1e-6
    print("CHECK: chain rule matches expansion and finite differences -> PASS")
