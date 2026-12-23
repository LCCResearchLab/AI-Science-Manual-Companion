#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — change one weight at a time on the continuity neuron z = w1*x1 + w2*x2 + b.

Continuity numbers (illustrative, from Chapters Two and Three):
w = [0.5, -0.2], x = [0.6, 0.8], b = 0.10  ->  z = 0.24
"""

w1, w2, b = 0.5, -0.2, 0.10
x1, x2 = 0.6, 0.8


def neuron(w1, w2, b):
    return w1 * x1 + w2 * x2 + b


z0 = neuron(w1, w2, b)
print(f"baseline z = {w1}*{x1} + ({w2})*{x2} + {b} = {z0:.4f}")

STEP = 0.1
print()
print(f"Nudge ONE parameter by +{STEP}, hold the others fixed")
print("parameter | new value | new z | change in z | rate = change / nudge")
rates = {}
for name, args in [
    ("w1", (w1 + STEP, w2, b)),
    ("w2", (w1, w2 + STEP, b)),
    ("b", (w1, w2, b + STEP)),
]:
    new_value = {"w1": args[0], "w2": args[1], "b": args[2]}[name]
    z_new = neuron(*args)
    dz = z_new - z0
    rate = dz / STEP
    rates[name] = rate
    print(f"{name} | {new_value:.2f} | {z_new:.4f} | {dz:+.4f} | {rate:.4f}")

print()
print("Hand partial derivatives: dz/dw1 = x1, dz/dw2 = x2, dz/db = 1")
hand = {"w1": x1, "w2": x2, "b": 1.0}
for name in ["w1", "w2", "b"]:
    print(f"  dz/d{name}: hand = {hand[name]:.4f}, measured = {rates[name]:.4f}")

print()
print("Gradient of z with respect to (w1, w2, b) =", tuple(round(rates[n], 4) for n in ["w1", "w2", "b"]))

print()
print("Same experiment with a tiny nudge (0.001): rate does not change for this affine neuron")
for name, args in [("w1", (w1 + 0.001, w2, b)), ("w2", (w1, w2 + 0.001, b)), ("b", (w1, w2, b + 0.001))]:
    print(f"  {name}: {(neuron(*args) - z0) / 0.001:.4f}")

if __name__ == "__main__":
    assert abs(z0 - 0.24) < 1e-12
    for n in hand:
        assert abs(rates[n] - hand[n]) < 1e-9
    print("CHECK: each measured rate equals its hand partial derivative -> PASS")
