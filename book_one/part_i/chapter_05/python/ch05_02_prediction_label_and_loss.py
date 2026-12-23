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
# Section: Python as a scientific instrument
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_02_prediction_label_and_loss.py

import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def predict(w1, w2, b, x1, x2):
    return sigmoid(w1*x1 + w2*x2 + b)

def squared_loss(a, y_star):
    return (a - y_star)**2

# Part 1: prediction a, label y*, and loss L are three different numbers.
a = predict(0.5, -0.2, 0.10, 0.6, 0.8)
print("part 1: continuity apple")
print(f"  prediction a = {a:.6f}   label y* = 1   loss L = {squared_loss(a, 1.0):.6f}")
print(f"  same a, if the label were 0:          loss L = {squared_loss(a, 0.0):.6f}")

print("part 2: the same rule for several predictions")
print("  a         L if y*=1   L if y*=0")
for a_value in [0.10, 0.50, 0.90, 0.995]:
    print(f"  {a_value:<8}  {squared_loss(a_value, 1.0):.6f}    {squared_loss(a_value, 0.0):.6f}")

print("part 3: losses are not probabilities")
print(f"  one-weight bowl (w-3)^2 at w=1: L = {(1.0 - 3.0)**2:.1f}")
print(f"  two-parameter bowl at (1,1):    L = {(1.0 - 3.0)**2 + (1.0 + 1.0)**2:.1f}")

# Part 4: train ONLY on the apple (five updates, eta = 1.0, as in Chapter Seven, Section 4).
apple = (0.6, 0.8)
banana = (0.5, 0.0)      # Chapter Two banana: normalized mass 0.5, redness 0.0, label 0
w1, w2, b = 0.5, -0.2, 0.10
before = predict(w1, w2, b, *banana)
for step in range(5):
    a = predict(w1, w2, b, *apple)
    dL_dz = 2.0*(a - 1.0)*a*(1.0 - a)
    w1, w2, b = w1 - dL_dz*apple[0], w2 - dL_dz*apple[1], b - dL_dz
after = predict(w1, w2, b, *banana)
print("part 4: apple-only training")
print(f"  apple output after 5 updates  = {predict(w1, w2, b, *apple):.6f}")
print(f"  banana output before / after  = {before:.6f} / {after:.6f}")

# Part 5: a model that ignores its inputs also fits an all-apple training set.
constant = (0.0, 0.0, 10.0)
print("part 5: 'always say apple' model w=[0,0], b=10")
print(f"  apple:  a = {predict(*constant, *apple):.6f}  L(y*=1) = {squared_loss(predict(*constant, *apple), 1.0):.2e}")
print(f"  banana: a = {predict(*constant, *banana):.6f}  L(y*=0) = {squared_loss(predict(*constant, *banana), 0.0):.6f}")
