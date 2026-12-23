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
# Section: 2.4 What an optimizer does
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: PyTorch.
# Run: python ch07_08_optimizer_update_loop.py

import torch

w = torch.tensor([0.5, -0.2], dtype=torch.float64, requires_grad=True)
b = torch.tensor(0.10, dtype=torch.float64, requires_grad=True)
x = torch.tensor([0.6, 0.8], dtype=torch.float64)
y_star = torch.tensor(1.0, dtype=torch.float64)
optimizer = torch.optim.SGD([w, b], lr=1.0)

def forward():
    a = torch.sigmoid(w @ x + b)
    return a, (a - y_star)**2

print("step a loss")
a, loss = forward()
print(0, f"{a.item():.4f}", f"{loss.item():.6f}")

for step in range(5):
    optimizer.zero_grad()
    a, loss = forward()          # forward calculation
    loss.backward()              # backward calculation
    optimizer.step()             # theta <- theta - lr * gradient
    a, loss = forward()
    print(step + 1, f"{a.item():.4f}", f"{loss.item():.6f}")
