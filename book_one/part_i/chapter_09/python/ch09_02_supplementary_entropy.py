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
# Complete Python program: Supplementary entropy calculations
# Requirements: standard library only.
# Run: python ch09_02_supplementary_entropy.py

"""Supplementary entropy calculations — Chapter Nine educational program."""
from __future__ import annotations

import math

ln2 = math.log(2)


def H_bits(ps: list[float]) -> float:
    return -sum(p * math.log2(p) for p in ps if p > 0)


def H_nats(ps: list[float]) -> float:
    return -sum(p * math.log(p) for p in ps if p > 0)


for name, ps in [
    ("fair_coin", [0.5, 0.5]),
    ("biased_coin", [0.9, 0.1]),
    ("fair_die", [1 / 6] * 6),
]:
    hb, hn = H_bits(ps), H_nats(ps)
    print(f"{name}: bits={hb:.6f} nats={hn:.6f} bits*ln2={hb * ln2:.6f}")

print(f"deterministic H={abs(H_bits([1.0])):.1f}")
print(f"uniform3 H={H_bits([1 / 3, 1 / 3, 1 / 3]):.3f}")
print(f"fruit_pmf H={H_bits([0.5, 0.25, 0.25]):.1f}")

for vals in ([0, 1], [0, 10]):
    mean = sum(vals) / 2
    var = sum((x - mean) ** 2 for x in vals) / 2
    print(f"values={vals} var={var:.2f} H={H_bits([0.5, 0.5]):.1f}")

print(f"wrong_low_entropy H={H_bits([0.99, 0.01]):.6f}")
