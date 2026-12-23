#!/usr/bin/env python3
"""Chapter Two — hypothetical redness measurement recipe (verified educational).

Manual correspondence: AI Science Manual Chapter Two, Section 1.3
Correction ID: C2-14
Class: verified educational demonstration — NOT sealed.
"""

# Hypothetical redness recipe: red fruit pixels / total fruit pixels.
total_pixels = 100
for red_pixels in [0, 30, 70, 100]:
    redness = red_pixels / total_pixels
    print(f"{red_pixels} red pixels out of {total_pixels} -> redness = {redness:.2f}")
