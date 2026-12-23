#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Two — floating-point tolerance pattern used by chapter asserts.

Manual correspondence: AI Science Manual Chapter Two, Section 1.3
Correction ID: C2-21
Class: verified educational demonstration — NOT sealed.

Primary floating-point pedagogy remains in Chapter One / Python for Artificial
Intelligence. This file only demonstrates the tolerance comparison pattern used
by Chapter Two educational asserts (option 2 from Stage-2 C2-21).
"""

print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(abs((0.1 + 0.2) - 0.3) < 1e-12)
