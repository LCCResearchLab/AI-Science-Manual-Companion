#!/usr/bin/env python3
"""Experimental vs theoretical frequencies — Chapter Eight educational demonstration."""
from __future__ import annotations

import random

random.seed(20261206)
coin = [random.choice(["H", "T"]) for _ in range(100)]
heads = coin.count("H")
print(f"coin 100 flips: heads={heads}  experimental P(H)={heads/100:.2f}  theoretical=0.50")

die = [random.randint(1, 6) for _ in range(600)]
sixes = die.count(6)
print(f"die 600 rolls: sixes={sixes}  experimental P(6)={sixes/600:.3f}  theoretical={1/6:.3f}")
print("STATUS: educational demonstration — Chapter Eight")
