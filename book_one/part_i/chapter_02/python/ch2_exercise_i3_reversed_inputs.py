# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Educational laboratory — Exercise I3 — reversed inputs.

Sealed experimental programs are not modified by this file.
"""
import numpy as np
w = np.array([0.5, -0.2])
b = 0.10
x_neuron = np.array([0.6, 0.8])
x_reversed = x_neuron[::-1]
print("shapes:", x_neuron.shape, x_reversed.shape)
print("z correct  =", round(float(np.dot(w, x_neuron) + b), 12))
print("z reversed =", round(float(np.dot(w, x_reversed) + b), 12))
