#!/usr/bin/env python3
"""Chapter Three — strictly linear f(x)=ax vs affine g(x)=ax+b."""

a = 0.8
b = 0.5
xs = [0.0, 1.0, -1.0]
print("x | linear 0.8x | affine 0.8x+0.5")
for x in xs:
    lin = a * x
    aff = a * x + b
    print(f"{x:g} | {lin} | {aff}")

if __name__ == "__main__":
    assert abs(0.8 * 0.0 - 0.0) < 1e-12
    assert abs(0.8 * 0.0 + 0.5 - 0.5) < 1e-12
    assert abs(0.8 * 1.0 + 0.5 - 1.3) < 1e-12
