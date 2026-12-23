#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Three — logits → exp → probabilities → neg-log penalty."""

import math

s_apple, s_orange = 0.24, 0.10
e_a, e_o = math.exp(s_apple), math.exp(s_orange)
Z = e_a + e_o
p_a, p_o = e_a / Z, e_o / Z
nll = -math.log(p_a)
print("Apple score =", s_apple)
print("Orange score =", s_orange)
print("Apple exponential =", round(e_a, 4))
print("Orange exponential =", round(e_o, 4))
print("Apple probability =", f"{100*p_a:.2f}%")
print("Orange probability =", f"{100*p_o:.2f}%")
print("Neg-log penalty if apple correct =", round(nll, 4))

if __name__ == "__main__":
    assert abs(p_a + p_o - 1) < 1e-12
    assert abs(round(100 * p_a, 2) - 53.49) < 0.02
    assert abs(round(nll, 4) - 0.6256) < 5e-4
