# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise 16 — sigmoid behaviour.

Sealed experimental programs are not modified by this file.
"""
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

z = 0.24
e_neg = math.exp(-z)            # e raised to the power -z
denominator = 1.0 + e_neg
a = 1.0 / denominator           # a = sigma(z)
print("e =", round(math.e, 5))
print("e^(-0.24) =", round(e_neg, 4))
print("1 + e^(-0.24) =", round(denominator, 4))
print("sigma(0.24) =", round(a, 6), "=", f"{100 * a:.2f}%")
print("sigma(0) =", sigmoid(0.0))
for value in [-10, -6, -4, -2, 0, 2, 4, 6, 10]:
    print(f"  z = {value:+3d}   sigma = {sigmoid(value):.6f}")
print("sigma(10) < 1 ?", sigmoid(10) < 1.0)
print("sigma(40) as stored =", sigmoid(40))
assert abs(a - 0.5597136492671929) < 1e-12
