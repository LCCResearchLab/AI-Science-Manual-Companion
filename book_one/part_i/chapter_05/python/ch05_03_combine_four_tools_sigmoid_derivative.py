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
# Section: Combine all four mathematical tools
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_03_combine_four_tools_sigmoid_derivative.py

import math

z = 0.24
h = 1e-6

# Tool 1: a negative exponent is a reciprocal, so sigmoid = 1/u with u = 1 + e^(-z).
u = 1.0 + math.exp(-z)
print(f"e^(-z) = {math.exp(-z):.6f}   u = {u:.6f}   1/u = {1.0/u:.6f}   u**-1 = {u**-1:.6f}")

# Tool 2: the slope of 1/u is -1/u^2.
numeric = (1.0/(u + h) - 1.0/(u - h)) / (2.0*h)
print(f"slope of 1/u at u={u:.6f}:  rule {-1.0/u**2:.6f}   numeric {numeric:.6f}")

# Tools 3 and 4: e^z is its own slope; the chain rule multiplies by the inner slope -1.
numeric = (math.exp(-(z + h)) - math.exp(-(z - h))) / (2.0*h)
print(f"slope of e^(-z) at z={z}:   rule {-math.exp(-z):.6f}   numeric {numeric:.6f}")

# Combine the local derivatives (complete sigmoid derivative check).
da_du = -1.0 / u**2
du_dr = 1.0
dr_dv = math.exp(-z)
dv_dz = -1.0
combined = da_du * du_dr * dr_dv * dv_dz

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

numeric = (sigmoid(z+h) - sigmoid(z-h)) / (2.0*h)
print(f"Combined derivative = {combined:.10f}")
print(f"Numerical derivative = {numeric:.10f}")
print(f"Absolute error = {abs(combined-numeric):.3e}")
