#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Wilson 95% intervals on the previously recorded Book Six confirmation counts."""
from __future__ import annotations

import math


def wilson_interval(k, n, z=1.959963984540054):
    """Nominal 95% Wilson score interval for a binomial proportion."""
    p = k / n
    den = 1 + z * z / n
    center = (p + z * z / (2 * n)) / den
    half = (z / den) * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return p, center - half, center + half


print("=== Previously recorded Book Six Chapter Four confirmation ===")
for label, k, n in [("A ATOMIC", 60, 100), ("B natural English", 62, 100), ("Sol matched", 64, 70)]:
    p, lo, hi = wilson_interval(k, n)
    print(f"{label}: {k}/{n}  p-hat={p:.6f}  Wilson95=[{lo:.6f}, {hi:.6f}]")

print("\n=== Same observed rate 60%, changing n (clarification C) ===")
for n, k in [(5, 3), (20, 12), (100, 60), (1000, 600)]:
    p, lo, hi = wilson_interval(k, n)
    print(f"n={n:4d} k={k:4d}  p-hat={p:.3f}  Wilson95=[{lo:.4f}, {hi:.4f}]  width={hi-lo:.4f}")

print("\nNote: '95%' is the nominal level; actual coverage varies for discrete binomial n,k.")
print("STATUS: educational demonstration — Chapter Eight")
