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
# Section: Fourth example — inconsistency by failed substitution, not by counting alone
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch06_05_inverse_problem_three_examples.py

import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def logit(p):
    """Inverse of sigmoid: the score z whose sigmoid equals p (0 < p < 1)."""
    return math.log(p / (1.0 - p))

def output(params, x):
    w1, w2, b = params
    return sigmoid(w1*x[0] + w2*x[1] + b)

apple, banana, orange = (0.6, 0.8), (0.5, 0.0), (0.4, 0.1)   # Chapter Two teaching table
z_star = logit(0.995)
print(f"z* = {z_star:.15f}   sigmoid(z*) = {sigmoid(z_star):.6f}")

# Step 1: one labeled example -> many exact solutions of 0.6*w1 + 0.8*w2 + b = z*
candidates = {
    "C1 change b only":   (0.5, -0.2, z_star - 0.5*0.6 - (-0.2)*0.8),
    "C2 change w1 only":  ((z_star - (-0.2)*0.8 - 0.10) / 0.6, -0.2, 0.10),
    "C3 change w2 only":  (0.5, (z_star - 0.5*0.6 - 0.10) / 0.8, 0.10),
    "C4 minimum norm":    (z_star*0.6/2.0, z_star*0.8/2.0, z_star*1.0/2.0),
}
t = (z_star - 0.24) / 2.0         # move from the start along (0.6, 0.8, 1)
candidates["C5 nearest to start"] = (0.5 + 0.6*t, -0.2 + 0.8*t, 0.10 + 1.0*t)
print("candidate           w1         w2         b          a_apple   a_banana")
for name, p in candidates.items():
    print(f"{name:<19} {p[0]:+.5f}  {p[1]:+.5f}  {p[2]:+.5f}  "
          f"{output(p, apple):.6f}  {output(p, banana):.6f}")

# Step 2: three labeled examples -> one exact solution, by hand elimination
#   E1 apple:  0.6*w1 + 0.8*w2 + b =  z*
#   E2 banana: 0.5*w1 + 0.0*w2 + b = -z*
#   E3 orange: 0.4*w1 + 0.1*w2 + b = -z*
#   E2 - E3 gives 0.1*w1 - 0.1*w2 = 0, so w2 = w1
#   E1 - E2 gives 0.1*w1 + 0.8*w2 = 2*z*, so 0.9*w1 = 2*z*
w1 = 2.0*z_star / 0.9
w2 = w1
b = -z_star - 0.5*w1
solution = (w1, w2, b)
print(f"three examples: w1={w1:+.6f} w2={w2:+.6f} b={b:+.6f}")
for name, x, target in [("apple", apple, 0.995), ("banana", banana, 0.005), ("orange", orange, 0.005)]:
    print(f"  {name:<7} x={x} desired={target} output={output(solution, x):.6f}")

# Step 3: a fourth labeled example -> no exact solution in general
another_apple = (0.4, 0.9)
print(f"another apple x={another_apple} desired=0.995 output={output(solution, another_apple):.6f}")
