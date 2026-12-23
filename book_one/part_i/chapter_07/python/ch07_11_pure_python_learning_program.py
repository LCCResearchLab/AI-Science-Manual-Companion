# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Seven — Automatic Differentiation and Neural-Network Learning
# Section: Complete pure-Python learning program
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch07_11_pure_python_learning_program.py

import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

w1, w2, b = 0.5, -0.2, 0.10
x1, x2, y_star = 0.6, 0.8, 1.0
learning_rate = 1.0

states = []
for step in range(5):
    z = w1*x1 + w2*x2 + b
    a = sigmoid(z)
    loss = (a - y_star)**2
    states.append((step, w1, w2, b, z, a, loss))
    dL_dz = 2.0*(a - y_star)*a*(1.0 - a)
    w1 -= learning_rate*dL_dz*x1
    w2 -= learning_rate*dL_dz*x2
    b -= learning_rate*dL_dz

# Final state after exactly five updates (no sixth update).
z = w1*x1 + w2*x2 + b
a = sigmoid(z)
loss = (a - y_star)**2
states.append((5, w1, w2, b, z, a, loss))

for step, w1s, w2s, bs, zs, acts, losses in states:
    print(step, f"{w1s:.4f}", f"{w2s:.4f}", f"{bs:.4f}",
          f"{zs:.4f}", f"{acts:.4f}", f"{losses:.6f}")
