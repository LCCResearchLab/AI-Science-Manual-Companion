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
# Complete Python program: Checking expected values for a die, a Bernoulli trial and a binomial count
# Requirements: standard library only.
# Run: python ch08_08_expected_value_checks.py

# Educational expected-value checks — ILLUSTRATIVE models, not new experiments
die_faces = [1, 2, 3, 4, 5, 6]
e_die = sum(x * (1 / 6) for x in die_faces)

p = 0.7
e_bern = 0 * (1 - p) + 1 * p

n, p_bin = 20, 0.5
e_bin = n * p_bin

# Uniform fruit mass on [100, 200]: midpoint / integral result
e_mass = 0.005 * (200**2 - 100**2)

losses = [0.10, 0.20, 0.60]
avg_loss = sum(losses) / len(losses)

print(f"E[die]={e_die:.1f}")
print(f"E[Bernoulli(0.7)]={e_bern:.1f}")
print(f"E[Binomial(20,0.5)]={e_bin:.1f}")
print(f"E[uniform mass]={e_mass:.1f} grams")
print(f"average loss={avg_loss:.2f}")
