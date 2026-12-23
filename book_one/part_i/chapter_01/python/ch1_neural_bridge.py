#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
"""Chapter One — continuity neuron bridge.

Chapter Zero continuity neuron carried by a list, a dictionary and a function:

  inputs       x = [0.6, 0.8]
  weights      w = [0.5, -0.2]
  bias         b = 0.10
  weighted sum z = 0.6*0.5 + 0.8*(-0.2) + 0.10 = 0.24

Change-input check: x = [0.6, 1.0] gives
  z = 0.30 - 0.20 + 0.10 = 0.20
  The parameters stay unchanged. Nothing is learned.

Changed-weight check: w = [0.5, 0.2] gives
  z = 0.30 + 0.16 + 0.10 = 0.56
  Changing a weight by hand is not learning.

No activation function and no learning. Standard library only.

Run from the companion folder book_one/part_i/chapter_01/python/:
  python3 ch1_neural_bridge.py
"""

import math


def weighted_sum(x, w, b):
    return x[0] * w[0] + x[1] * w[1] + b


parameters = {"w": [0.5, -0.2], "b": 0.10}

x = [0.6, 0.8]
z = weighted_sum(x, parameters["w"], parameters["b"])
metrics = {"z": z, "z_rounded": round(z, 2)}
print(metrics)
print("z =", z)
print(math.isclose(z, 0.24))

x_changed = [0.6, 1.0]
z_changed = weighted_sum(x_changed, parameters["w"], parameters["b"])
print("changed input z =", z_changed)
print("rounded:", round(z_changed, 2))
print(math.isclose(z_changed, 0.20))

z_modified = weighted_sum(x, [0.5, 0.2], 0.10)
print("modified weight z =", round(z_modified, 2))

if __name__ == "__main__":
    assert math.isclose(z, 0.24)
    assert metrics["z_rounded"] == 0.24
    assert math.isclose(z_changed, 0.20)
    assert math.isclose(z_modified, 0.56)
    assert parameters == {"w": [0.5, -0.2], "b": 0.10}
    print(
        "Bridge check: continuity z = 0.24, changed input z = 0.20, "
        "modified weight z = 0.56; parameters unchanged."
    )
