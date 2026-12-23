#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — hand (analytical) derivatives checked by finite differences.

Forward difference:  (f(x + h) - f(x)) / h
Central difference:  (f(x + h) - f(x - h)) / (2 h)
"""

import math


def forward_diff(f, x, h):
    return (f(x + h) - f(x)) / h


def central_diff(f, x, h):
    return (f(x + h) - f(x - h)) / (2.0 * h)


CASES = [
    ("x^2", lambda x: x ** 2, lambda x: 2 * x, 3.0),
    ("x^3", lambda x: x ** 3, lambda x: 3 * x ** 2, 2.0),
    ("3x^2 + 2x + 1", lambda x: 3 * x ** 2 + 2 * x + 1, lambda x: 6 * x + 2, 1.0),
    ("e^x", math.exp, math.exp, 0.0),
    ("e^x", math.exp, math.exp, 0.24),
    ("ln x", math.log, lambda x: 1.0 / x, 2.0),
]

H = 1e-5
TOL = 1e-8

print(f"Analytical vs finite difference (h = {H:g}, tolerance {TOL:g})")
print("function | x | hand | forward | central | |central - hand|")
worst = 0.0
for name, f, df, x in CASES:
    hand = df(x)
    fwd = forward_diff(f, x, H)
    cen = central_diff(f, x, H)
    err = abs(cen - hand)
    worst = max(worst, err)
    print(f"{name} | {x:g} | {hand:.10f} | {fwd:.10f} | {cen:.10f} | {err:.2e}")

print(f"largest central-difference error = {worst:.2e}")

print()
print("Step-size experiment: derivative of e^x at x = 1 (true value e)")
print("h | forward error | central error")
fwd_errors = {}
cen_errors = {}
for k in range(1, 13):
    h = 10.0 ** (-k)
    fe = abs(forward_diff(math.exp, 1.0, h) - math.e)
    ce = abs(central_diff(math.exp, 1.0, h) - math.e)
    fwd_errors[k] = fe
    cen_errors[k] = ce
    print(f"1e-{k:02d} | {fe:.2e} | {ce:.2e}")

best_fwd = min(fwd_errors, key=fwd_errors.get)
best_cen = min(cen_errors, key=cen_errors.get)
print(f"best forward step ~ 1e-{best_fwd:02d}; best central step ~ 1e-{best_cen:02d}")

if __name__ == "__main__":
    assert worst < TOL
    assert fwd_errors[1] > fwd_errors[4]
    assert cen_errors[1] > cen_errors[4]
    assert fwd_errors[12] > fwd_errors[best_fwd] * 10
    assert cen_errors[12] > cen_errors[best_cen] * 10
    assert 6 <= best_fwd <= 9 and 4 <= best_cen <= 7
    print("CHECK: hand derivatives match central differences within 1e-8 -> PASS")
    print("CHECK: too-small steps lose accuracy to rounding -> PASS")
