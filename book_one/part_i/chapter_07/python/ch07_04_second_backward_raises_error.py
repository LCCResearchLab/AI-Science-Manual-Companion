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
# Section: 2.2 Correct gradient accumulation patterns
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: PyTorch.
# Run: python ch07_04_second_backward_raises_error.py

import torch

w = torch.tensor(1.0, dtype=torch.float64, requires_grad=True)
loss = (w - 3.0)**2
loss.backward()
try:
    loss.backward()          # the same freed graph cannot normally be reused
except RuntimeError:
    print("second backward() on the same graph raised RuntimeError")
