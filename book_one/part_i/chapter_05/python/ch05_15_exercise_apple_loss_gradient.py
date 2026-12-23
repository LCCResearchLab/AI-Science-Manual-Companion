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
# Section: Answers and Worked Solutions
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_15_exercise_apple_loss_gradient.py

import math

w1, w2, b = 0.5, -0.2, 0.10
x1, x2 = 0.6, 0.8
a = 1.0 / (1.0 + math.exp(-(w1*x1 + w2*x2 + b)))

dL_dz = 2.0*(a - 1.0)*a*(1.0 - a)
gradient = (dL_dz*0.6, dL_dz*0.8, dL_dz)
for g in gradient:
    print(f"{g:.12f}")
