#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — a tiny computational graph differentiated by hand (no framework).

Graph for the continuity neuron with an illustrative target y = 1:
  p1 = w1 * x1
  p2 = w2 * x2
  s  = p1 + p2
  z  = s + b
  a  = sigmoid(z)
  e  = a - y
  L  = e^2
Forward pass stores every node value; backward pass multiplies local slopes
from L back to each weight (chain rule, applied node by node).
"""

import math

x1, x2, y = 0.6, 0.8, 1.0
params = {"w1": 0.5, "w2": -0.2, "b": 0.10}


def sigmoid(t):
    return 1.0 / (1.0 + math.exp(-t))


def forward(w1, w2, b):
    p1 = w1 * x1
    p2 = w2 * x2
    s = p1 + p2
    z = s + b
    a = sigmoid(z)
    e = a - y
    L = e ** 2
    return {"p1": p1, "p2": p2, "s": s, "z": z, "a": a, "e": e, "L": L}


v = forward(**params)
print("FORWARD PASS (store every node)")
for node in ["p1", "p2", "s", "z", "a", "e", "L"]:
    print(f"  {node:>2} = {v[node]:.6f}")

print()
print("LOCAL SLOPES (each node only knows its own rule)")
local = {
    "dL/de": 2 * v["e"],
    "de/da": 1.0,
    "da/dz": v["a"] * (1 - v["a"]),
    "dz/ds": 1.0,
    "dz/db": 1.0,
    "ds/dp1": 1.0,
    "ds/dp2": 1.0,
    "dp1/dw1": x1,
    "dp2/dw2": x2,
}
for k, val in local.items():
    print(f"  {k:>8} = {val:.6f}")

print()
print("BACKWARD PASS (multiply local slopes from L toward each weight)")
g = {}
g["L"] = 1.0
g["e"] = g["L"] * local["dL/de"]
g["a"] = g["e"] * local["de/da"]
g["z"] = g["a"] * local["da/dz"]
g["b"] = g["z"] * local["dz/db"]
g["s"] = g["z"] * local["dz/ds"]
g["p1"] = g["s"] * local["ds/dp1"]
g["p2"] = g["s"] * local["ds/dp2"]
g["w1"] = g["p1"] * local["dp1/dw1"]
g["w2"] = g["p2"] * local["dp2/dw2"]
for node in ["L", "e", "a", "z", "s", "b", "p1", "p2", "w1", "w2"]:
    print(f"  dL/d{node:<2} = {g[node]:+.6f}")

print()
print("CHECK against central finite differences (h = 1e-6)")
h = 1e-6
fd = {}
for name in ["w1", "w2", "b"]:
    plus = dict(params)
    minus = dict(params)
    plus[name] += h
    minus[name] -= h
    fd[name] = (forward(**plus)["L"] - forward(**minus)["L"]) / (2 * h)
    print(f"  dL/d{name}: graph = {g[name]:+.10f}, finite difference = {fd[name]:+.10f}, "
          f"|diff| = {abs(g[name] - fd[name]):.1e}")

ETA = 1.0
new = {k: params[k] - ETA * g[k] for k in params}
v_new = forward(**new)
print()
print(f"PREVIEW: one update with eta = {ETA} (w <- w - eta * dL/dw)")
print(f"  w1: {params['w1']:.6f} -> {new['w1']:.6f}")
print(f"  w2: {params['w2']:.6f} -> {new['w2']:.6f}")
print(f"  b : {params['b']:.6f} -> {new['b']:.6f}")
print(f"  z : {v['z']:.6f} -> {v_new['z']:.6f}")
print(f"  a : {v['a']:.6f} -> {v_new['a']:.6f}")
print(f"  L : {v['L']:.6f} -> {v_new['L']:.6f}")

if __name__ == "__main__":
    assert abs(v["z"] - 0.24) < 1e-12
    for name in fd:
        assert abs(g[name] - fd[name]) < 1e-8
    assert abs(g["w1"] / g["b"] - x1) < 1e-12 and abs(g["w2"] / g["b"] - x2) < 1e-12
    assert v_new["L"] < v["L"]
    print("CHECK: hand graph gradients match finite differences; loss decreased -> PASS")
