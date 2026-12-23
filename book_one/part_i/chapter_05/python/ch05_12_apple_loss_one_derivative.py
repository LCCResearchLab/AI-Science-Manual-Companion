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
# Section: Complete apple-loss program
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_12_apple_loss_one_derivative.py

import math

def sigmoid(value):
    return 1.0 / (1.0 + math.exp(-value))

w1, w2, b = 0.5, -0.2, 0.10
x1, x2 = 0.6, 0.8
y_star = 1.0

z = w1*x1 + w2*x2 + b
a = sigmoid(z)
loss = (a - y_star)**2

da_dz = a*(1.0 - a)
dz_dw1 = x1
dL_da = 2.0*(a - y_star)
dL_dw1 = dL_da*da_dz*dz_dw1

print(f"z={z:.4f}")
print(f"a={a:.6f}")
print(f"L={loss:.6f}")
print(f"dL/dw1={dL_dw1:.6f}")
