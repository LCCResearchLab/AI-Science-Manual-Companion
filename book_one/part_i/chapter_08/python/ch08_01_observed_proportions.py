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
# Complete Python program: Calculating observed proportions from success counts
# Requirements: standard library only.
# Run: python ch08_01_observed_proportions.py

experiments = [(3, 5), (12, 20), (60, 100), (600, 1000)]

for successes, trials in experiments:
    print(successes, trials, successes / trials)
