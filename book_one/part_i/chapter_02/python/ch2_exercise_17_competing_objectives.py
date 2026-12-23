# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise 17 — competing objectives.

Sealed experimental programs are not modified by this file.
"""
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def squared_loss(a, y_star):          # the introductory meter L = (a - y*)^2
    return (a - y_star) ** 2

print("bias change   z      a         L(target 1)  L(target 0)  total")
for change in [0.0, -0.24, -0.2, 0.2]:
    z = 0.24 + change
    a = sigmoid(z)
    loss_1 = squared_loss(a, 1.0)
    loss_0 = squared_loss(a, 0.0)
    print(f"{change:+.2f}         {z:.2f}  {a:.6f}  {loss_1:.6f}     {loss_0:.6f}     {loss_1 + loss_0:.6f}")
