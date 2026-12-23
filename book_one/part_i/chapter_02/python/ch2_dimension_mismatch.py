#!/usr/bin/env python3
"""Chapter Two — demonstrate actual NumPy ValueError on bad shapes.

Expected: catch ValueError whose message mentions 'matmul' / shapes.
Also show a corrected multiplication.
"""

import numpy as np

W = np.array([[0.5, -0.2], [0.1, 0.3]])  # shape (2, 2)
bad = np.array([0.6, 0.8, 0.1])  # shape (3,) — wrong

try:
    _ = W @ bad
    raise SystemExit("ERROR: expected ValueError was not raised")
except ValueError as exc:
    msg = str(exc)
    print("ValueError:", msg)

# Corrected: use a length-2 feature vector
x = np.array([0.6, 0.8])
print("corrected W @ x =", W @ x)

if __name__ == "__main__":
    assert "matmul" in msg.lower() or "shape" in msg.lower()
    assert np.allclose(W @ x, [0.14, 0.30])
