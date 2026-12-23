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
# Run: python ch05_16_exercise_numerical_check_of_gradient.py

import math

def apple_loss(w1, w2=-0.2, b=0.1):
    z = w1*0.6 + w2*0.8 + b
    a = 1.0 / (1.0 + math.exp(-z))
    return (a - 1.0)**2

h = 1e-6
analytic = -0.130201979852
numeric = (apple_loss(0.5 + h) - apple_loss(0.5 - h)) / (2.0*h)
abs_err = abs(numeric - analytic)
tol = 1e-8
print(f"numeric={numeric:.12f}")
print(f"analytic={analytic:.12f}")
print(f"abs_err={abs_err:.3e}")
print("PASS" if abs_err <= tol else "FAIL", "tolerance", tol)
