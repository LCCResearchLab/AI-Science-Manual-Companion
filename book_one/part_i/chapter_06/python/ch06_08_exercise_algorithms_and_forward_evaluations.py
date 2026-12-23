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
# Run: python ch06_08_exercise_algorithms_and_forward_evaluations.py

import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def dL_dz(params):
    a = sigmoid(params[0]*0.6 + params[1]*0.8 + params[2])
    return 2.0*(a - 1.0)*a*(1.0 - a)

def loss(params):
    return (sigmoid(params[0]*0.6 + params[1]*0.8 + params[2]) - 1.0)**2

dz = [0.6, 0.8, 1.0]
start = [0.0, 0.0, 0.0]

g = dL_dz(start)                                   # one forward evaluation
B = [start[j] - 1.0*g*dz[j] for j in range(3)]
print(f"B: g={g:+.6f}  params=({B[0]:.6f}, {B[1]:.6f}, {B[2]:.6f})  L={loss(B):.6f}  forward evaluations=1")

A = start[:]
for j in range(3):                                 # three forward evaluations
    g = dL_dz(A)
    A[j] = A[j] - 1.0*g*dz[j]
    print(f"   A step {j + 1}: g={g:+.6f}")
print(f"A: params=({A[0]:.6f}, {A[1]:.6f}, {A[2]:.6f})  L={loss(A):.6f}  forward evaluations=3")
