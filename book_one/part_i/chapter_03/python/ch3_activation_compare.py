#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Three — ReLU, sigmoid, tanh on shared inputs."""

import math

def relu(z):
    return max(0.0, z)

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def tanh_act(z):
    return math.tanh(z)

zs = [-2.0, -1.0, 0.0, 0.24, 1.0, 2.0]
print("z | ReLU | sigmoid | tanh")
rows = []
for z in zs:
    r, s, t = relu(z), sigmoid(z), tanh_act(z)
    rows.append((z, r, s, t))
    print(f"{z:g} | {r:.4f} | {s:.4f} | {t:.4f}")

if __name__ == "__main__":
    # Author teaching table targets (4 d.p.)
    expect = {
        -2.0: (0.0, 0.1192, -0.9640),
        -1.0: (0.0, 0.2689, -0.7616),
        0.0: (0.0, 0.5000, 0.0),
        0.24: (0.24, 0.5597, 0.2355),
        1.0: (1.0, 0.7311, 0.7616),
        2.0: (2.0, 0.8808, 0.9640),
    }
    for z, (er, es, et) in expect.items():
        r, s, t = relu(z), sigmoid(z), tanh_act(z)
        assert abs(r - er) < 5e-4
        assert abs(round(s, 4) - es) < 5e-4 or abs(s - es) < 5e-4
        assert abs(round(t, 4) - et) < 5e-4 or abs(t - et) < 5e-4
