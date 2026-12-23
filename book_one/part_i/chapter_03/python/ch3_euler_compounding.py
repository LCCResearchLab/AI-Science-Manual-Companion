#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Three — discovering e via (1+1/n)^n compounding experiment."""

import math

print("n | (1+1/n)^n")
rows = []
for n in [1, 2, 12, 365, 10000]:
    a = (1 + 1 / n) ** n
    rows.append((n, a))
    print(f"{n} | {a:.10f}")
print("e ≈", math.e)
print("gap_at_10000 =", abs(rows[-1][1] - math.e))

if __name__ == "__main__":
    assert abs(rows[0][1] - 2.0) < 1e-12
    assert abs(rows[1][1] - 2.25) < 1e-12
    assert rows[-1][1] < math.e
    assert abs(rows[-1][1] - math.e) < 1e-3
