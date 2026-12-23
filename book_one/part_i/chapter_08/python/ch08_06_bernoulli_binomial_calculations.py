#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Bernoulli / binomial mean and variance — Chapter Eight educational demonstration."""
from __future__ import annotations

import math
from math import comb


def binom_pmf(k, n, p):
    return comb(n, k) * (p**k) * ((1 - p) ** (n - k))


def binom_cdf_le(k, n, p):
    return sum(binom_pmf(i, n, p) for i in range(k + 1))


p = 0.7
print(f"Bernoulli(p={p}): mean={p}  variance={p*(1-p):.4f}  sd={math.sqrt(p*(1-p)):.4f}")

n, p85 = 100, 0.85
# Clarification F: lower tail — 60 or fewer under assumed p=0.85
tail = binom_cdf_le(60, n, p85)
print(f"Binomial(n=100, p=0.85): P(X <= 60) = {tail:.6e}")
print("Interpretation: 60/100 is extremely unlikely if true p were 85%.")
print("STATUS: educational demonstration — Chapter Eight")
