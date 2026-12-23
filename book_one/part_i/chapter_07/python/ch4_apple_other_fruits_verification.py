#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four WD V2 — one-apple learning and independent fruit checks.

The continuity neuron is updated only on x=(0.6,0.8), y*=1.  Existing Chapter
Two display vectors and Chapter Three XOR baskets are then reported without
claiming that they share a learned representation.  The experiment demonstrates
why lower loss on one apple is not evidence of general fruit competence.
"""

import math


def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))


def output(w1, w2, b, x):
    return sigmoid(w1*x[0] + w2*x[1] + b)


train_x = (0.6, 0.8)
target = 1.0
w1, w2, b = 0.5, -0.2, 0.10
eta = 1.0

start_a = output(w1, w2, b, train_x)
start_loss = (start_a-target)**2
print("ONE-APPLE UPDATE SERIES")
print("training input x=(0.6,0.8), desired output y*=1.0")
print(f"start: z=0.240000, a={start_a:.6f}, L={start_loss:.6f}")

for _ in range(5):
    a = output(w1, w2, b, train_x)
    dL_dz = 2*(a-target)*a*(1-a)
    w1 -= eta*dL_dz*train_x[0]
    w2 -= eta*dL_dz*train_x[1]
    b -= eta*dL_dz

end_a = output(w1, w2, b, train_x)
end_loss = (end_a-target)**2
print(f"after 5 steps: a={end_a:.6f}, L={end_loss:.6f}")
print(f"learned parameters: w1={w1:.6f}, w2={w2:.6f}, b={b:.6f}")

print()
print("CHAPTER TWO REPRESENTATION PROBES (existing values, no labels supplied)")
display_apple = (0.24, 0.70)
changed_redness = (0.24, 0.20)
for name, x in [
    ("apple display vector", display_apple),
    ("same display with redness changed", changed_redness),
]:
    print(f"{name}: x={x}, model output={output(w1, w2, b, x):.6f}")
print("No correctness or accuracy can be computed without compatible labels and evaluation conditions.")

print()
print("CHAPTER THREE LABELED XOR BASKETS (independent hand-designed verifier)")


def xor_network(sweet, red):
    h1 = max(0.0, sweet + red)
    h2 = max(0.0, sweet + red - 1.0)
    score = h1 - 2.0*h2
    return 1 if score >= 0.5 else 0


baskets = [
    ((0, 0), 0),
    ((0, 1), 1),
    ((1, 0), 1),
    ((1, 1), 0),
]
correct = 0
for x, label in baskets:
    pred = xor_network(*x)
    correct += pred == label
    print(f"(sweet,red)={x} -> prediction={pred}, label={label}")
print(f"hand-designed XOR verifier: {correct}/4 correct")
print("This verifier uses different feature meanings and hand-designed weights; it does not validate the one-apple learner.")

if __name__ == "__main__":
    assert abs(start_a - 0.5597136492671929) < 1e-12
    assert end_loss < start_loss
    assert display_apple == (0.24, 0.70)
    assert changed_redness == (0.24, 0.20)
    assert correct == 4
    print("CHECK: apple loss falls, but independent evidence is still required -> PASS")
