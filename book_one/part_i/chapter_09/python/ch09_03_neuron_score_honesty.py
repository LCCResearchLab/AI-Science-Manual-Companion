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
# Complete Python program: Neuron score and calibration check
# Requirements: standard library only.
# Run: python ch09_03_neuron_score_honesty.py

"""Neuron score and calibration check — Chapter Nine educational program."""
from __future__ import annotations

import math


def sigmoid(z: float) -> float:
    return 1.0 / (1.0 + math.exp(-z))


w, b = [0.5, -0.2], 0.10
apple = [0.6, 0.8]
banana = [0.5, 0.0]


def z_of(x):
    return w[0] * x[0] + w[1] * x[1] + b


za, zb = z_of(apple), z_of(banana)
sa, sb = sigmoid(za), sigmoid(zb)
print(f"continuity w={w} b={b}")
print(f"apple  x={apple}  z={za:.2f}  sigma={sa:.6f}")
print(f"banana x={banana}  z={zb:.2f}  sigma={sb:.6f}")
print(f"untrained: banana sigma > apple sigma? {sb > sa}")
print("Honesty: sigma(z) is a smooth score in (0,1), not automatically a calibrated")
print("real-world probability that the fruit is an apple.")
print("STATUS: educational demonstration — Chapter Nine")
