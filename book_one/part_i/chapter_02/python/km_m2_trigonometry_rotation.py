#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""KM M2 — unit circle, radians, frequency idea, rotation length preservation."""
import math
import numpy as np

assert abs(math.cos(math.pi/4) - math.sqrt(2)/2) < 1e-12
assert abs(math.sin(math.pi/4) - math.sqrt(2)/2) < 1e-12
# 135 degrees: cos negative, sin positive
th = math.radians(135)
assert math.cos(th) < 0 and math.sin(th) > 0
# identity at 35 degrees
th35 = math.radians(35)
assert abs(math.cos(th35)**2 + math.sin(th35)**2 - 1) < 1e-12
# rotation 90 deg preserves length
theta = math.pi/2
R = np.array([[math.cos(theta), -math.sin(theta)],[math.sin(theta), math.cos(theta)]])
v = np.array([2., 1.])
vout = R @ v
assert np.allclose(vout, [-1., 2.])
assert abs(np.linalg.norm(v) - np.linalg.norm(vout)) < 1e-12
# periodicity sample: cos(theta+2pi)=cos(theta)
assert abs(math.cos(0.7) - math.cos(0.7 + 2*math.pi)) < 1e-12
print("P(45deg) =", (math.cos(math.pi/4), math.sin(math.pi/4)))
print("P(135deg) cos,sin =", (math.cos(th), math.sin(th)))
print("R(90deg)@[2,1] =", vout.tolist(), "length_in,length_out =", float(np.linalg.norm(v)), float(np.linalg.norm(vout)))
print("km_m2_trigonometry_rotation = PASS")
