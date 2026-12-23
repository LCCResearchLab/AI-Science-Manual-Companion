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
# Section: 2.1 Complete PyTorch apple example
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: PyTorch.
# Run: python ch07_03_pytorch_apple_example.py

import torch

w = torch.tensor([0.5, -0.2], dtype=torch.float64, requires_grad=True)
b = torch.tensor(0.10, dtype=torch.float64, requires_grad=True)
x = torch.tensor([0.6, 0.8], dtype=torch.float64)
y_star = torch.tensor(1.0, dtype=torch.float64)

z = w @ x + b
a = torch.sigmoid(z)
loss = (a - y_star)**2
loss.backward()

print(f"z={z.item():.6f}")
print(f"a={a.item():.6f}")
print(f"loss={loss.item():.6f}")
print("w.grad =", w.grad)
print("b.grad =", b.grad)
