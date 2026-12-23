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
# Section: Determinants and Cramer's rule for the same system
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch06_06_determinants_and_cramer_rule.py

import math

def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2] - m[1][2]*m[2][1])
            - m[0][1]*(m[1][0]*m[2][2] - m[1][2]*m[2][0])
            + m[0][2]*(m[1][0]*m[2][1] - m[1][1]*m[2][0]))

z_star = math.log(199.0)
rows = [[0.6, 0.8, 1.0], [0.5, 0.0, 1.0], [0.4, 0.1, 1.0]]   # apple, banana, orange
rhs = [z_star, -z_star, -z_star]

d = det3(rows)
solution = []
for col in range(3):
    replaced = [row[:] for row in rows]
    for r in range(3):
        replaced[r][col] = rhs[r]
    solution.append(det3(replaced) / d)
print(f"determinant = {d:+.6f}")
print("Cramer: w1={:+.6f} w2={:+.6f} b={:+.6f}".format(*solution))
