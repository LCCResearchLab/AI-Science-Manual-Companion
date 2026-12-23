# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Five — Loss Functions and the Chain Rule
# Section: Complete one-weight training program
#
# Complete Python program for the illustration printed in the textbook.
# Requirements: standard library only.
# Run: python ch05_01_one_weight_training.py

def loss(weight):
    return (weight - 3.0)**2

def slope(weight):
    return 2.0*(weight - 3.0)

weight = 1.0
learning_rate = 0.1

for step in range(6):
    current_loss = loss(weight)
    current_slope = slope(weight)
    next_weight = weight - learning_rate*current_slope
    print(step, f"{weight:.6f}", f"{current_loss:.6f}",
          f"{current_slope:+.6f}", f"{next_weight:.6f}")
    weight = next_weight
