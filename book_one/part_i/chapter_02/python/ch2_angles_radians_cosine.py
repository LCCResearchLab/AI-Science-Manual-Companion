#!/usr/bin/env python3
"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §2.3
Corrections: C2-32, C2-33, C2-34, C2-35
"""

import math
for degrees in [0, 45, 90, 180, 360]:
    radians = math.radians(degrees)
    print(f"{degrees:3d} degrees = {radians:.4f} radians, cos = {math.cos(radians):+.4f}")
print("raw cos(90 degrees) =", math.cos(math.radians(90)))
