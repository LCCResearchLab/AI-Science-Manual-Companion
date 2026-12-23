#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §2.1
Corrections: C2-27, C2-28
"""

position_a = -3
position_b = 2
displacement_a_to_b = position_b - position_a   # end minus start
displacement_b_to_a = position_a - position_b
print("displacement from A to B =", displacement_a_to_b)
print("displacement from B to A =", displacement_b_to_a)
print("distance A to B =", abs(displacement_a_to_b))
print("distance B to A =", abs(displacement_b_to_a))
