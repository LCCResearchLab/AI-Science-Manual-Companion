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
# Complete Python program: Checking variance and standard deviation of a fair die
# Requirements: standard library only.
# Run: python ch08_10_variance_checks.py

# Educational variance checks — ILLUSTRATIVE models, not new experiments
import math

# Fair die
e_x = 3.5
e_x2 = (1 + 4 + 9 + 16 + 25 + 36) / 6
var_die = e_x2 - e_x**2
sd_die = math.sqrt(var_die)

# Uniform fruit mass on [100, 200]
e_mass = 150.0
e_mass2 = 70000 / 3
var_mass = e_mass2 - e_mass**2
sd_mass = math.sqrt(var_mass)

# Bernoulli / binomial
p = 0.5
var_bern = p * (1 - p)
n = 20
var_bin = n * p * (1 - p)
sd_bin = math.sqrt(var_bin)

# SE of mean from population SD sqrt(2), n=5
se_mean = math.sqrt(2) / math.sqrt(5)

print(f"die Var={var_die:.4f} SD={sd_die:.4f}")
print(f"mass Var={var_mass:.4f} SD={sd_mass:.4f}")
print(f"Bernoulli(0.5) Var={var_bern:.2f}")
print(f"Binomial(20,0.5) Var={var_bin:.1f} SD={sd_bin:.4f}")
print(f"SE(mean), n=5, sigma=sqrt(2)={se_mean:.3f}")
