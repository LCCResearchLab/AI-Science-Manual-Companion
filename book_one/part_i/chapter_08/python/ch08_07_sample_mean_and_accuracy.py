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
# Complete Python program: Calculating a sample mean and an observed accuracy
# Requirements: standard library only.
# Run: python ch08_07_sample_mean_and_accuracy.py

values = [1, 2, 3, 4, 5]
correct = [1, 1, 0, 1, 0]

print("mean 1..5 =", sum(values) / len(values))
print("observed accuracy =", sum(correct) / len(correct))
