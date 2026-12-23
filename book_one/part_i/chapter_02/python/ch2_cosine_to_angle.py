#!/usr/bin/env python3
"""Chapter Two educational laboratory program (verified; NOT sealed).

Manual: AI Science Manual Chapter Two §6.4
Corrections: C2-118
"""

import math
for c in [1.0, 0.8, 0.7071067811865475, 0.5, 0.0, -1.0]:
    angle = math.degrees(math.acos(c))
    print(f"cosine {c:+.4f} -> angle {angle:6.2f} degrees")
