# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Five — Loss Functions and the Chain Rule
# Section: Loss-gradient verification for all three parameters
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_14_apple_loss_gradient_verification.py

import math

H = 1e-5
TOL = 1e-8

def sigmoid(value):
    return 1.0 / (1.0 + math.exp(-value))

def apple_loss(w1, w2, b, x1, x2, y_star):
    z = w1*x1 + w2*x2 + b
    a = sigmoid(z)
    err = a - y_star
    return err*err

def central_difference(function, x, h=H):
    return (function(x + h) - function(x - h)) / (2.0*h)

w1, w2, b = 0.5, -0.2, 0.10
x1, x2 = 0.6, 0.8
y_star = 1.0

z = w1*x1 + w2*x2 + b
a = sigmoid(z)
err = a - y_star
da_dz = a*(1.0 - a)
dL_derr = 2.0*err
dL_dz = dL_derr*1.0*da_dz

analytical = {
    "w1": dL_dz*x1,
    "w2": dL_dz*x2,
    "b": dL_dz*1.0,
}
numerical = {
    "w1": central_difference(lambda q: apple_loss(q, w2, b, x1, x2, y_star), w1),
    "w2": central_difference(lambda q: apple_loss(w1, q, b, x1, x2, y_star), w2),
    "b": central_difference(lambda q: apple_loss(w1, w2, q, x1, x2, y_star), b),
}

print("Apple loss-gradient check (analytical vs central difference)")
print(f"z={z:.4f} a={a:.6f} L={(err*err):.6f} dL/dz={dL_dz:.6f}")
print(f"h={H:g}  tolerance={TOL:g}")
print()
print(f"{'param':<6}{'analytical':>16}{'numerical':>16}{'|diff|':>14}{'pass':>8}")
for name in ("w1", "w2", "b"):
    diff = abs(analytical[name] - numerical[name])
    print(
        f"{name:<6}{analytical[name]:16.10f}{numerical[name]:16.10f}"
        f"{diff:14.2e}{'PASS' if diff < TOL else 'FAIL':>8}"
    )
print()
print("Note: this verifies loss derivatives ∂L/∂θ, not activation derivatives ∂a/∂θ.")
print("CHECK:", "PASS" if all(abs(analytical[n]-numerical[n]) < TOL for n in ("w1","w2","b")) else "FAIL")
