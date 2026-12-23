#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — learning one weight on the tiny loss L(w) = (w - 3)^2.

Derivative: L'(w) = 2 (w - 3).  Update: w_new = w - eta * L'(w).
"""


def loss(w: float) -> float:
    return (w - 3.0) ** 2


def slope(w: float) -> float:
    return 2.0 * (w - 3.0)


def advice(d: float) -> str:
    if d < 0:
        return "Increase"
    if d > 0:
        return "Decrease"
    return "Stay (minimum)"


print("Reading the slope: what should the weight do?")
print("w | L(w) | L'(w) | weight should")
for w in [1.0, 2.0, 3.0, 4.0, 5.0]:
    print(f"{w:.1f} | {loss(w):.2f} | {slope(w):+.2f} | {advice(slope(w))}")

ETA = 0.1
w = 1.0
print()
print(f"Gradient descent from w = 1.0 with learning rate eta = {ETA}")
print("step | w | L(w) | L'(w) | eta * L'(w) | next w")
history = []
for step in range(6):
    L, d = loss(w), slope(w)
    w_next = w - ETA * d
    history.append((step, w, L, d))
    print(f"{step} | {w:.6f} | {L:.6f} | {d:+.6f} | {ETA * d:+.6f} | {w_next:.6f}")
    w = w_next

for _ in range(6, 30):
    w = w - ETA * slope(w)
print(f"after 30 steps: w = {w:.6f}, L = {loss(w):.2e}")

print()
print("Learning-rate experiment (10 steps from w = 1.0)")
print("eta | w after 10 steps | L after 10 steps | behaviour")
results = {}
for eta in [0.01, 0.1, 0.5, 1.0, 1.1]:
    v = 1.0
    for _ in range(10):
        v = v - eta * slope(v)
    factor = 1 - 2 * eta
    if abs(factor) < 1e-12:
        kind = "lands on minimum in one step"
    elif abs(factor) < 1:
        kind = "converges" if factor > 0 else "converges with zig-zag"
    elif abs(factor) == 1:
        kind = "bounces forever (1 <-> 5)"
    else:
        kind = "diverges"
    results[eta] = v
    print(f"{eta:g} | {v:.6f} | {loss(v):.6f} | {kind}")

if __name__ == "__main__":
    expected = [(1.0, 4.0, -4.0), (1.4, 2.56, -3.2), (1.72, 1.6384, -2.56),
                (1.976, 1.048576, -2.048), (2.1808, 0.67108864, -1.6384),
                (2.34464, 0.4294967296, -1.31072)]
    for (_, wv, Lv, dv), (we, Le, de) in zip(history, expected):
        assert abs(wv - we) < 1e-12 and abs(Lv - Le) < 1e-12 and abs(dv - de) < 1e-12
    for k, (_, wv, _, _) in enumerate(history):
        assert abs((wv - 3.0) - (-2.0 * 0.8 ** k)) < 1e-12
    assert abs(results[0.5] - 3.0) < 1e-12
    assert abs(results[1.0] - 1.0) < 1e-12
    assert abs(results[1.1] - 3.0) > 2.0
    print("CHECK: hand table and code agree; distance to minimum shrinks by 0.8 per step -> PASS")
