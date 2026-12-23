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
# Section: 2.2 Complete Python implementation of both algorithms
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch06_04_coordinate_versus_gradient_descent.py
# Note: the last column (time_us) is a timing measurement and differs from machine to machine.

import math
import statistics
import time

DZ_DPARAM = (0.6, 0.8, 1.0)          # dz/dw1 = x1, dz/dw2 = x2, dz/db = 1

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def forward(params, counts):
    counts["forward"] += 1
    z = params[0]*0.6 + params[1]*0.8 + params[2]
    a = sigmoid(z)
    return a, (a - 1.0)**2

def dL_dz(a):
    return 2.0*(a - 1.0)*a*(1.0 - a)

def new_counts():
    return {"forward": 0, "partials": 0, "updates": 0}

def gradient_descent(start, eta, threshold, max_rounds):
    """Algorithm B: compute all three partials at one point, then update together."""
    params, counts = list(start), new_counts()
    a, loss = forward(params, counts)
    history = [loss]
    while loss > threshold and len(history) - 1 < max_rounds:
        upstream = dL_dz(a)
        gradient = [upstream*d for d in DZ_DPARAM]
        counts["partials"] += 3
        for j in range(3):
            params[j] -= eta*gradient[j]
            counts["updates"] += 1
        a, loss = forward(params, counts)
        history.append(loss)
    return params, history, counts

def coordinate_descent(start, eta, threshold, max_rounds):
    """Algorithm A: update w1, then w2, then b, each at the newest point."""
    params, counts = list(start), new_counts()
    a, loss = forward(params, counts)
    history = [loss]
    while loss > threshold and len(history) - 1 < max_rounds:
        for j in range(3):
            if j > 0:
                a, loss = forward(params, counts)
            partial = dL_dz(a)*DZ_DPARAM[j]
            counts["partials"] += 1
            params[j] -= eta*partial
            counts["updates"] += 1
        a, loss = forward(params, counts)
        history.append(loss)
    return params, history, counts

def median_microseconds(algorithm, start, settings, repeats=200):
    times = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        algorithm(start, *settings)
        times.append(time.perf_counter() - t0)
    return 1e6*statistics.median(times)

starts = {
    "continuity": (0.5, -0.2, 0.10),
    "zero": (0.0, 0.0, 0.0),
    "moderate": (0.5, -0.2, -2.0),
    "saturated": (0.5, -0.2, -6.0),
}
algorithms = {"A coord": coordinate_descent, "B grad": gradient_descent}

for settings in [(1.0, 0.01, 1000), (1.0, 2.5e-5, 20000)]:
    eta, threshold, max_rounds = settings
    print(f"eta={eta}, stop when L <= {threshold:g} or after {max_rounds} rounds")
    print("start       alg      rounds  final_L   updates  forward  partials  time_us")
    for start_name, start in starts.items():
        for alg_name, algorithm in algorithms.items():
            params, history, counts = algorithm(start, *settings)
            t_us = median_microseconds(algorithm, start, settings)
            print(f"{start_name:<11} {alg_name:<8} {len(history) - 1:>6}  "
                  f"{history[-1]:.2e}  {counts['updates']:>7}  "
                  f"{counts['forward']:>7}  {counts['partials']:>8}  {t_us:>7.1f}")
