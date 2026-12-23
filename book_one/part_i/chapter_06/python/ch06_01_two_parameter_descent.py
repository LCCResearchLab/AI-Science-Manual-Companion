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
# Section: Complete two-parameter program
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch06_01_two_parameter_descent.py

def bowl_loss(w1, w2):
    return (w1 - 3.0)**2 + (w2 + 1.0)**2

def bowl_gradient(w1, w2):
    return 2.0*(w1 - 3.0), 2.0*(w2 + 1.0)

w1, w2 = 1.0, 1.0
learning_rate = 0.1

for step in range(6):
    g1, g2 = bowl_gradient(w1, w2)
    print(step, f"w=({w1:.4f},{w2:.4f})",
          f"L={bowl_loss(w1, w2):.4f}", f"gradient=({g1:+.4f},{g2:+.4f})")
    w1 = w1 - learning_rate*g1
    w2 = w2 - learning_rate*g2
