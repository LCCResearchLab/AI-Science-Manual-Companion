# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Eight — Probability and Statistics
# Complete Python program: Checking a uniform density and an interval probability
# Requirements: standard library only.
# Run: python ch08_05_uniform_density.py

# ILLUSTRATIVE uniform fruit-mass model — not measured data
density = 1 / (200 - 100)  # 0.01 per gram
p_interval = (175 - 125) * density
total_area = (200 - 100) * density

print(f"density={density:.2f} per gram")
print(f"P(125 <= X <= 175)={p_interval:.2f}")
print(f"total area on [100,200]={total_area:.2f}")
