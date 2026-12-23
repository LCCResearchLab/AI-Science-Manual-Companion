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
# Section: 2.5.5 Mathematical principles versus software implementation
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: PyTorch.
# Run: python ch07_09_four_roles_of_software.py

import torch

def show(label, values):
    print(label, " ".join(f"{v:+.6f}" for v in values))

# Role 1 - tensor calculation: four parameter settings evaluated in one operation.
x_aug = torch.tensor([0.6, 0.8, 1.0], dtype=torch.float64)       # (x1, x2, 1)
settings = torch.tensor([[0.5, -0.2, 0.10],                       # continuity
                         [0.0, 0.0, 0.0],                         # zero
                         [0.5, -0.2, -2.0],                       # moderate
                         [0.5, -0.2, -6.0]],                      # saturated
                        dtype=torch.float64)
z_all = settings @ x_aug                     # one matrix-vector product, four scores
loss_all = (torch.sigmoid(z_all) - 1.0)**2
print("role 1: tensor calculation")
show("  z    =", z_all.tolist())
show("  loss =", loss_all.tolist())

# Role 2 - automatic differentiation: record the forward pass, then backward().
w = torch.tensor([0.5, -0.2], dtype=torch.float64, requires_grad=True)
b = torch.tensor(0.10, dtype=torch.float64, requires_grad=True)
x = torch.tensor([0.6, 0.8], dtype=torch.float64)
loss = (torch.sigmoid(w @ x + b) - 1.0)**2
loss.backward()
print("role 2: automatic differentiation")
show("  dL/dw1, dL/dw2, dL/db =", w.grad.tolist() + [b.grad.item()])

# Role 3 - parameter optimization: an optimizer applies theta <- theta - lr * grad.
optimizer = torch.optim.SGD([w, b], lr=1.0)
optimizer.step()
optimizer.zero_grad()
with torch.no_grad():
    new_loss = (torch.sigmoid(w @ x + b) - 1.0)**2
print("role 3: parameter optimization (one SGD step, lr = 1.0)")
show("  w1, w2, b =", w.tolist() + [b.item()])
print(f"  recomputed loss = {new_loss.item():.6f}")

# Role 4 - parallel (batched) computation: four independent gradients in one backward().
batch = settings.clone().requires_grad_(True)
total = ((torch.sigmoid(batch @ x_aug) - 1.0)**2).sum()
total.backward()
print("role 4: batched gradients, one row per starting setting")
for name, row in zip(["continuity", "zero", "moderate", "saturated"], batch.grad.tolist()):
    show(f"  {name:<10}", row)
