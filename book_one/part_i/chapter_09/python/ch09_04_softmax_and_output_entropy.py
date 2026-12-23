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
# Complete Python program: Softmax and output entropy
# Requirements: standard library only.
# Run: python ch09_04_softmax_and_output_entropy.py

"""Softmax and output entropy — Chapter Nine educational program."""
from __future__ import annotations

import math


def sigmoid(z: float) -> float:
    return 1.0 / (1.0 + math.exp(-z))


def softmax(logits: list[float]) -> list[float]:
    # Numerically stable: subtract max logit before exp (preserves probabilities)
    m = max(logits)
    exps = [math.exp(z - m) for z in logits]
    s = sum(exps)
    return [e / s for e in exps]


def entropy(ps: list[float]) -> float:
    return -sum(p * math.log2(p) for p in ps if p > 0)


a = sigmoid(0.24)
print(f"binary apple: a={a:.6f} 1-a={1 - a:.6f} sum={a + (1 - a):.1f}")

logits = [2.0, 1.0, 0.0]
p = softmax(logits)
print("softmax (2,1,0):", [round(x, 6) for x in p], "sum=", round(sum(p), 6))

print(f"H_flat={entropy([1 / 3, 1 / 3, 1 / 3]):.6f}")
print(f"H_peaked={entropy([0.90, 0.05, 0.05]):.6f}")
print(f"H_ch3={entropy([0.5349, 0.4651]):.6f}")

for m in (2, 3, 6, 1000, 50000):
    print(f"Hmax(m={m})={math.log2(m):.6f}")
