# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Seven — Automatic Differentiation and Neural-Network Learning
# Section: 2.3 Correct manual update loop
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: PyTorch.
# Run: python ch07_07_manual_update_loop.py

import torch

w = torch.tensor([0.5, -0.2], dtype=torch.float64, requires_grad=True)
b = torch.tensor(0.10, dtype=torch.float64, requires_grad=True)
x = torch.tensor([0.6, 0.8], dtype=torch.float64)
y_star = torch.tensor(1.0, dtype=torch.float64)
learning_rate = 1.0

print("step a loss")
# Record the starting state before any update (step 0).
z0 = w @ x + b
a0 = torch.sigmoid(z0)
loss0 = (a0 - y_star)**2
print(0, f"{a0.item():.4f}", f"{loss0.item():.6f}")

for step in range(5):
    z = w @ x + b
    a = torch.sigmoid(z)
    loss = (a - y_star)**2
    loss.backward()

    with torch.no_grad():
        w -= learning_rate*w.grad
        b -= learning_rate*b.grad

    w.grad = None
    b.grad = None
    z = w @ x + b
    a = torch.sigmoid(z)
    loss = (a - y_star)**2
    print(step + 1, f"{a.item():.4f}", f"{loss.item():.6f}")
