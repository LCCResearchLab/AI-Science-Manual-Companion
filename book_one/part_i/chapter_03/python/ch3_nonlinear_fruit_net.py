#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Three — complete hand-designed ReLU XOR fruit network."""

POINTS = [
    ((0.0, 0.0), 0),
    ((0.0, 1.0), 1),
    ((1.0, 0.0), 1),
    ((1.0, 1.0), 0),
]

# Architecture (weights and biases explicit):
# h1 = ReLU(1*s + 1*r + 0)
# h2 = ReLU(1*s + 1*r + (-1))
# y  = 1*h1 + (-2)*h2 + 0
W1 = [[1.0, 1.0], [1.0, 1.0]]
b1 = [0.0, -1.0]
W2 = [1.0, -2.0]
b2 = 0.0

def relu(t):
    return max(0.0, t)

def network(s, r):
    h1 = relu(W1[0][0] * s + W1[0][1] * r + b1[0])
    h2 = relu(W1[1][0] * s + W1[1][1] * r + b1[1])
    y = W2[0] * h1 + W2[1] * h2 + b2
    return h1, h2, y

print("W1 =", W1)
print("b1 =", b1)
print("W2 =", W2)
print("b2 =", b2)
print("s r | h1 h2 y | pred label")
ok = True
for (s, r), label in POINTS:
    h1, h2, y = network(s, r)
    pred = 1 if y >= 0.5 else 0
    ok = ok and (pred == label)
    print(f"{s:g} {r:g} | {h1:g} {h2:g} {y:g} | {pred} {label}")
print("all_four_correct =", ok)

if __name__ == "__main__":
    assert ok
