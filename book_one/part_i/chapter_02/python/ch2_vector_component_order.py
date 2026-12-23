#!/usr/bin/env python3
"""Ch2 §3.2 component order — NOT sealed
"""

import numpy as np
x = np.array([0.24, 0.70])
print(x)
print(x.shape)
print("first component (mass in kg) =", x[0])
print("second component (redness) =", x[1])

e = np.zeros(768)
print("embedding-sized placeholder shape =", e.shape)
print("number of components =", e.size)
print("smallest and largest entry =", e.min(), e.max())
