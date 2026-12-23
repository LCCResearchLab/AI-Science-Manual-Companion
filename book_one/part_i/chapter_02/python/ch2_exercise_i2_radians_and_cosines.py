"""Educational laboratory — Exercise I2 — radians and cosines.

Sealed experimental programs are not modified by this file.
"""
import math
for degrees in [30, 60, 120]:
    radians = math.radians(degrees)
    print(f"{degrees:3d} degrees = {radians:.4f} radians, cos = {math.cos(radians):+.4f}")
print("wrong: math.cos(60) =", round(math.cos(60), 4))
