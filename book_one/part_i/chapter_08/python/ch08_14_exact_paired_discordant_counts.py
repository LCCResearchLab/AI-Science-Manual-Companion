# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

from math import comb

b, c = 17, 19
m = b + c
lower_tail = sum(
    comb(m, k) * 0.5**m
    for k in range(min(b, c) + 1)
)
p_exact = min(1.0, 2 * lower_tail)
print(f"Exact McNemar p-value = {p_exact:.7f}")
