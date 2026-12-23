#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter One — loop iteration trace (matches Figure 1.6).

Hand calculation:
  start total = 0.0
  + 0.60 -> 0.60
  + 0.80 -> 1.40
  + 0.70 -> 2.10
"""

redness_scores = [0.60, 0.80, 0.70]
total = 0.0
print("start total =", total)
for i, r in enumerate(redness_scores, start=1):
    before = total
    total = total + r
    print(f"iteration {i}: r = {r}, {before} + {r} = {total}")
print("final total =", total)

if __name__ == "__main__":
    assert abs(total - 2.10) < 1e-12
