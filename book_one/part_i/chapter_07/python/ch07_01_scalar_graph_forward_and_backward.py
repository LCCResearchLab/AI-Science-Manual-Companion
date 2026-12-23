# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Seven — Automatic Differentiation and Neural-Network Learning
# Section: Complete scalar graph program
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch07_01_scalar_graph_forward_and_backward.py

import math

w1, w2, b = 0.5, -0.2, 0.10
x1, x2, y_star = 0.6, 0.8, 1.0

p1 = w1*x1
p2 = w2*x2
s = p1 + p2
z = s + b
a = 1.0 / (1.0 + math.exp(-z))
err = a - y_star
loss = err**2

dL_derr = 2.0*err
derr_da = 1.0
da_dz = a*(1.0 - a)
dL_dz = dL_derr*derr_da*da_dz
dL_dw1 = dL_dz*x1
dL_dw2 = dL_dz*x2
dL_db = dL_dz

print(
    "forward",
    f"p1={p1:.6f}", f"p2={p2:.6f}", f"s={s:.6f}", f"z={z:.6f}",
    f"a={a:.10f}", f"err={err:.10f}", f"loss={loss:.12f}",
)
print(
    "backward",
    f"dL/dw1={dL_dw1:.12f}",
    f"dL/dw2={dL_dw2:.12f}",
    f"dL/db={dL_db:.12f}",
)
