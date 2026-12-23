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
# Section: Inline teaching slope table
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch07_10_sigmoid_slope_table.py

import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def sigmoid_slope(z):
    activation = sigmoid(z)
    return activation*(1.0 - activation)

for z in [-6.0, -3.0, 0.0, 0.24, 1.0, 3.0, 6.0, 7.0]:
    print(f"{z:g} {sigmoid(z):.6f} {sigmoid_slope(z):.6f}")

print("ratio", sigmoid_slope(0.0) / sigmoid_slope(6.0))
