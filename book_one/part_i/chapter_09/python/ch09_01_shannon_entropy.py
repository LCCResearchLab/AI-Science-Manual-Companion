# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Nine — Information, Entropy and Probability Distributions
# Complete Python program: Calculating Shannon entropy for a discrete probability distribution
# Requirements: standard library only.
# Run: python ch09_01_shannon_entropy.py

"""Calculating Shannon entropy for a discrete probability distribution — Chapter Nine educational program."""
from __future__ import annotations

import math


def self_information(p: float) -> float:
    return -math.log2(p)


def entropy(ps) -> float:
    return -sum(p * math.log2(p) for p in ps if p > 0)


print("Self-information I(p) = -log2(p) ")
for p in (0.5, 0.25, 0.125):
    print(f"  p={p:.3f}  I={self_information(p):.3f} bits")

print("Binary entropy h2(p):")
for p in (0.5, 0.9, 0.62):
    h = entropy([p, 1 - p])
    print(f"  p={p:.2f}  h2={h:.6f} bits")

print("Fair die H =", entropy([1 / 6] * 6), "bits  (= log2(6))")
print("Ch3 soft scores 0.5349/0.4651  H =", round(entropy([0.5349, 0.4651]), 6), "bits")
print("Entropy measures uncertainty in a distribution — not knowledge in network weights.")
print("STATUS: educational demonstration — Chapter Nine")
