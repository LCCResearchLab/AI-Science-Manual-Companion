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
# Section: Answers and Worked Solutions
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch06_07_exercise_one_update.py

import math

w1, w2, b = 0.5, -0.2, 0.1
g1, g2, gb = -0.130201979852, -0.173602639803, -0.217003299754
eta = 1.0
w1 -= eta*g1
w2 -= eta*g2
b -= eta*gb
z = w1*0.6 + w2*0.8 + b
a = 1.0 / (1.0 + math.exp(-z))
loss = (a - 1.0)**2
print(f"{w1:.6f} {w2:.6f} {b:.6f}")
print(f"z={z:.6f} a={a:.6f} L={loss:.6f}")
