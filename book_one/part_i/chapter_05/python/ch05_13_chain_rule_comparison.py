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
# Section: Complete chain-rule comparison
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_13_chain_rule_comparison.py

import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def central_difference(function, x, h=1e-5):
    return (function(x + h) - function(x - h)) / (2.0*h)

x = 0.24
u = 2.0*x + 1.0
hand_composition = (2.0*u)*2.0
numeric_composition = central_difference(lambda q: (2.0*q + 1.0)**2, x)

w1, w2, b = 0.5, -0.2, 0.10
x1, x2 = 0.6, 0.8
z = w1*x1 + w2*x2 + b
a = sigmoid(z)
hand_neuron = a*(1.0 - a)*x1
numeric_neuron = central_difference(
    lambda q: sigmoid(q*x1 + w2*x2 + b), w1
)

print(f"composition hand={hand_composition:.10f} numeric={numeric_composition:.10f}")
print(f"neuron hand={hand_neuron:.10f} numeric={numeric_neuron:.10f}")
