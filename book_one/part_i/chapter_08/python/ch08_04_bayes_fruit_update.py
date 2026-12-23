# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
#
# Book One, Part I — Chapter Eight — Probability and Statistics
# Complete Python program: Calculating a Bayes update from fruit probabilities
# Requirements: standard library only.
# Run: python ch08_04_bayes_fruit_update.py

p_apple = 0.10
p_red_given_apple = 0.80
p_red_given_not_apple = 0.30

p_red = (
    p_red_given_apple * p_apple
    + p_red_given_not_apple * (1 - p_apple)
)
p_apple_given_red = p_red_given_apple * p_apple / p_red

print(f"prior={p_apple:.4f}")
print(f"evidence P(red)={p_red:.4f}")
print(f"posterior={p_apple_given_red:.4f}")
