# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Six — Gradients, Gradient Descent and the Inverse Problem
# Section: Investigate the strength of the learning signal
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch06_02_learning_signal_strength.py

import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

print("z          a          |g| = 2a(1-a)^2")
for z in [-5.86, -1.86, -0.693147, 0.0, 0.24, 0.674007, 2.0]:
    a = sigmoid(z)
    print(f"{z:+.6f}  {a:.6f}   {2.0*a*(1.0 - a)**2:.6f}")
