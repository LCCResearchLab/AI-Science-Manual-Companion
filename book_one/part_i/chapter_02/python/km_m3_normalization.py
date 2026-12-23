#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""KM M3 — z-score, RMSNorm sketch with epsilon; LayerNorm vs RMSNorm note."""
import math
import numpy as np
x = np.array([2., 4., 6.])
mu = float(x.mean())
var = float(((x - mu) ** 2).mean())
sd = math.sqrt(var)
xt = (x - mu) / sd
eps = 1e-5
rms = math.sqrt(float((x ** 2).mean()) + eps)
x_rms = x / rms
# LayerNorm-style toy: mean sub + sd
x_ln = (x - mu) / math.sqrt(var + eps)
assert abs(mu - 4) < 1e-12
assert abs(float(xt.mean())) < 1e-12
print("mu, sd =", mu, sd)
print("z-scored =", xt.tolist())
print("rms_eps, x/rms =", rms, x_rms.tolist())
print("layernorm_style =", x_ln.tolist())
print("note: SmolLM2 uses RMSNorm (config), not LayerNorm")
print("km_m3_normalization = PASS")
