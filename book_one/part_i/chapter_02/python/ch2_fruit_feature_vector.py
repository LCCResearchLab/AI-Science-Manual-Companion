#!/usr/bin/env python3
"""Chapter Two — fruit feature vector with weight_kg and shape (verified educational).

Manual correspondence: AI Science Manual Chapter Two, Section 1.2
Correction IDs: C2-11, C2-12, C2-13
Class: verified educational demonstration (illustrative data) — NOT sealed.
Do not mutate sealed ch2_scalars_vectors.py to absorb this demonstration.
"""

import numpy as np

# Illustrative continuity features (not a new measured experiment)
weight_kg = 0.24    # mass in kilograms (everyday name "weight")
redness = 0.70
x = np.array([weight_kg, redness])
print("feature vector x =", x)
print("shape =", x.shape)
