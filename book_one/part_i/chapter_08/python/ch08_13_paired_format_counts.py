#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Continuity-corrected McNemar on the previously recorded Book Six confirmation mosaic."""
from __future__ import annotations

import math


# Recorded mosaic: A+/B+ 43, A+/B- 17, A-/B+ 19, A-/B- 21
a_only, b_only = 17, 19  # discordant
n = 100
delta = (b_only - a_only) / n
# Wald SE for paired difference using discordant counts
se = math.sqrt((a_only + b_only) / n**2)  # under H0-style crude form used pedagogically
# Better: SE = sqrt((b+c - (b-c)^2/n)/n^2)
se = math.sqrt((a_only + b_only - (b_only - a_only) ** 2 / n) / n**2)
z = 1.959963984540054
ci_lo, ci_hi = delta - z * se, delta + z * se

# Continuity-corrected McNemar chi-square
chi2 = (abs(a_only - b_only) - 1) ** 2 / (a_only + b_only)
pval = math.erfc(math.sqrt(chi2) / math.sqrt(2))

print("Mosaic: A+/B+=43  A+/B-=17  A-/B+=19  A-/B-=21")
print(f"Discordant: A-only-correct={a_only}  B-only-correct={b_only}")
print(f"Delta-hat(B-A)={delta:+.4f}")
print(f"Wald 95% CI for paired difference=[{ci_lo:.4f}, {ci_hi:.4f}]  includes_zero={ci_lo <= 0 <= ci_hi}")
print(f"Continuity-corrected McNemar chi2={chi2:.6f}  two-sided p≈{pval:.4f}")
print("Conclusion: the experiment did not establish a statistically significant format difference.")
print("This does not prove the two formats are equivalent.")
print("STATUS: educational demonstration — Chapter Eight")
