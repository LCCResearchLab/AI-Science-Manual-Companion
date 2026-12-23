#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — distance and speed: average rate (secant) versus instantaneous rate (tangent).

Illustrative falling-stone model: distance s(t) = 5 * t**2 metres after t seconds
(air resistance ignored; gravity rounded to 10 m/s^2 for teaching).
"""


def distance(t: float) -> float:
    return 5.0 * t ** 2


def average_speed(t_start: float, t_end: float) -> float:
    return (distance(t_end) - distance(t_start)) / (t_end - t_start)


print("Distance table s(t) = 5 t^2")
print("t (s) | s(t) (m)")
for t in [0.0, 1.0, 2.0, 3.0]:
    print(f"{t:g} | {distance(t):g}")

print()
print("Average speed from t = 1 to t = 3:")
avg_1_3 = average_speed(1.0, 3.0)
print(f"  (s(3) - s(1)) / (3 - 1) = ({distance(3.0):g} - {distance(1.0):g}) / 2 = {avg_1_3:g} m/s")

print()
print("Shrinking the interval that starts at t = 2 (secant slopes):")
print("h | interval | average speed (m/s)")
secants = []
for h in [1.0, 0.1, 0.01, 0.001]:
    v = average_speed(2.0, 2.0 + h)
    secants.append(v)
    print(f"{h:g} | [2, {2.0 + h:g}] | {v:.4f}")

print()
print("Intervals that end at t = 2 (approach from the left):")
left = []
for h in [1.0, 0.1, 0.01, 0.001]:
    v = average_speed(2.0 - h, 2.0)
    left.append(v)
    print(f"{h:g} | [{2.0 - h:g}, 2] | {v:.4f}")

instantaneous = 10.0 * 2.0
print()
print("Instantaneous speed at t = 2 (tangent slope, rule 10 t):", f"{instantaneous:g} m/s")

if __name__ == "__main__":
    assert abs(avg_1_3 - 20.0) < 1e-12
    assert abs(secants[0] - 25.0) < 1e-9
    assert abs(secants[1] - 20.5) < 1e-9
    assert abs(secants[2] - 20.05) < 1e-8
    assert abs(secants[3] - 20.005) < 1e-7
    assert abs(left[3] - 19.995) < 1e-7
    assert all(abs(a - instantaneous) > abs(b - instantaneous) for a, b in zip(secants, secants[1:]))
    print("CHECK: secant slopes approach 20 m/s from both sides -> PASS")
