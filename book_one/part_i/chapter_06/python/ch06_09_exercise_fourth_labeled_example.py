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
# Run: python ch06_09_exercise_fourth_labeled_example.py

import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

z_star = math.log(199.0)
# E1 apple (0.6, 0.8) -> z*;  E2 banana (0.5, 0.0) -> -z*;  E4 another apple (0.4, 0.9) -> z*
# E1 - E4: 0.2*w1 - 0.1*w2 = 0           -> w2 = 2*w1
# E1 - E2: 0.1*w1 + 0.8*w2 = 2*z*        -> 1.7*w1 = 2*z*
w1 = 2.0*z_star / 1.7
w2 = 2.0*w1
b = -z_star - 0.5*w1
print(f"w1={w1:.6f}  w2={w2:.6f}  b={b:.6f}")
for name, (x1, x2) in [("apple", (0.6, 0.8)), ("banana", (0.5, 0.0)),
                       ("another apple", (0.4, 0.9)), ("orange", (0.4, 0.1))]:
    print(f"  {name:<14} output={sigmoid(w1*x1 + w2*x2 + b):.6f}")
