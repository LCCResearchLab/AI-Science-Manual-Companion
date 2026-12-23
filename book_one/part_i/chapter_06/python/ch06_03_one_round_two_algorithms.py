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
# Section: One complete round — side-by-side
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch06_03_one_round_two_algorithms.py

import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def state(p):
    z = p[0]*0.6 + p[1]*0.8 + p[2]
    a = sigmoid(z)
    loss = (a - 1.0)**2
    dL_dz = 2.0*(a - 1.0)*a*(1.0 - a)
    return z, loss, dL_dz

dz_dparam = [0.6, 0.8, 1.0]          # dz/dw1, dz/dw2, dz/db
names = ["w1", "w2", "b"]
eta = 1.0

for start_name, start in [("continuity", [0.5, -0.2, 0.10]),
                          ("saturated", [0.5, -0.2, -6.0])]:
    print(f"{start_name} start, L={state(start)[1]:.6f}")

    # Algorithm B: every partial is taken at the SAME starting point.
    z, loss, dL_dz = state(start)
    params = [start[j] - eta*dL_dz*dz_dparam[j] for j in range(3)]
    print(f"  B one iteration: w1={params[0]:+.6f} w2={params[1]:+.6f} "
          f"b={params[2]:+.6f} L={state(params)[1]:.6f}")

    # Algorithm A: each partial is taken at the NEWEST point.
    params = start[:]
    for j in range(3):
        z, loss, dL_dz = state(params)
        partial = dL_dz*dz_dparam[j]
        params[j] = params[j] - eta*partial
        print(f"    A updates {names[j]:<2} at z={z:+.6f} using partial {partial:+.6f}")
    print(f"  A one sweep:     w1={params[0]:+.6f} w2={params[1]:+.6f} "
          f"b={params[2]:+.6f} L={state(params)[1]:.6f}")
