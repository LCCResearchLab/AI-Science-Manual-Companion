#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four — analytical (hand) vs numerical (finite difference) vs automatic (PyTorch autograd).

Tolerances (float64 unless stated):
  hand vs autograd           <= 1e-12  (both exact rules; only rounding differs, ~1e-16 relative)
  hand vs central difference <= 1e-8   (truncation ~h^2 plus rounding ~1e-16/h with h = 1e-5)
  autograd float32 vs hand   <= 1e-6   (float32 machine epsilon ~1.2e-7)
"""

import math

import torch

H = 1e-5
TOL_AUTO = 1e-12
TOL_FD = 1e-8
TOL_F32 = 1e-6


def central(f, x, h=H):
    return (f(x + h) - f(x - h)) / (2.0 * h)


def sigmoid(t):
    return 1.0 / (1.0 + math.exp(-t))


def autograd_scalar(fn_torch, x, dtype=torch.float64):
    t = torch.tensor(x, dtype=dtype, requires_grad=True)
    out = fn_torch(t)
    out.backward()
    return t.grad.item()


rows = []

# 1. Tiny loss L(w) = (w - 3)^2 at w = 1
rows.append(("L(w)=(w-3)^2, dL/dw at w=1",
             2 * (1.0 - 3.0),
             central(lambda w: (w - 3) ** 2, 1.0),
             autograd_scalar(lambda w: (w - 3) ** 2, 1.0),
             autograd_scalar(lambda w: (w - 3) ** 2, 1.0, torch.float32)))

# 2. Composition y = (2x + 1)^2 at x = 0.24
rows.append(("y=(2x+1)^2, dy/dx at x=0.24",
             2 * (2 * 0.24 + 1) * 2,
             central(lambda x: (2 * x + 1) ** 2, 0.24),
             autograd_scalar(lambda x: (2 * x + 1) ** 2, 0.24),
             autograd_scalar(lambda x: (2 * x + 1) ** 2, 0.24, torch.float32)))

# 3. Sigmoid slope at z = 0.24 and z = 6
for zv in [0.24, 6.0]:
    s = sigmoid(zv)
    rows.append((f"sigmoid'(z) at z={zv:g}",
                 s * (1 - s),
                 central(sigmoid, zv),
                 autograd_scalar(torch.sigmoid, zv),
                 autograd_scalar(torch.sigmoid, zv, torch.float32)))

# 4. Continuity neuron with squared error, target y = 1
x1, x2, target = 0.6, 0.8, 1.0
P = {"w1": 0.5, "w2": -0.2, "b": 0.10}


def neuron_loss(w1, w2, b):
    a = sigmoid(w1 * x1 + w2 * x2 + b)
    return (a - target) ** 2


z = P["w1"] * x1 + P["w2"] * x2 + P["b"]
a = sigmoid(z)
dL_dz = 2 * (a - target) * a * (1 - a)
hand_neuron = {"w1": dL_dz * x1, "w2": dL_dz * x2, "b": dL_dz}


def torch_neuron(dtype):
    w = torch.tensor([P["w1"], P["w2"]], dtype=dtype, requires_grad=True)
    b = torch.tensor(P["b"], dtype=dtype, requires_grad=True)
    x = torch.tensor([x1, x2], dtype=dtype)
    L = (torch.sigmoid(w @ x + b) - target) ** 2
    L.backward()
    return {"w1": w.grad[0].item(), "w2": w.grad[1].item(), "b": b.grad.item()}


auto64 = torch_neuron(torch.float64)
auto32 = torch_neuron(torch.float32)
for name in ["w1", "w2", "b"]:
    def f(v, name=name):
        q = dict(P)
        q[name] = v
        return neuron_loss(**q)
    rows.append((f"neuron loss, dL/d{name}", hand_neuron[name], central(f, P[name]), auto64[name], auto32[name]))

# 5. Two-parameter bowl at (1, 1)
wb = torch.tensor([1.0, 1.0], dtype=torch.float64, requires_grad=True)
Lb = (wb[0] - 3) ** 2 + (wb[1] + 1) ** 2
Lb.backward()
bowl = lambda a_, b_: (a_ - 3) ** 2 + (b_ + 1) ** 2
rows.append(("bowl, dL/dw1 at (1,1)", -4.0, central(lambda v: bowl(v, 1.0), 1.0), wb.grad[0].item(), wb.grad[0].item()))
rows.append(("bowl, dL/dw2 at (1,1)", 4.0, central(lambda v: bowl(1.0, v), 1.0), wb.grad[1].item(), wb.grad[1].item()))

print("quantity | hand | finite difference | autograd float64 | autograd float32")
max_auto = max_fd = max_fd_auto = max_f32 = 0.0
for name, hand, fd, ag, ag32 in rows:
    max_auto = max(max_auto, abs(hand - ag))
    max_fd = max(max_fd, abs(hand - fd))
    max_fd_auto = max(max_fd_auto, abs(fd - ag))
    max_f32 = max(max_f32, abs(hand - ag32))
    print(f"{name} | {hand:+.12f} | {fd:+.12f} | {ag:+.12f} | {ag32:+.8f}")

print()
print(f"max |hand - autograd64|        = {max_auto:.1e}  (tolerance {TOL_AUTO:g})")
print(f"max |hand - finite difference| = {max_fd:.1e}  (tolerance {TOL_FD:g})")
print(f"max |fd - autograd64|          = {max_fd_auto:.1e}  (tolerance {TOL_FD:g})")
print(f"max |hand - autograd32|        = {max_f32:.1e}  (tolerance {TOL_F32:g})")

r = torch.tensor(0.0, requires_grad=True)
torch.relu(r).backward()
print()
print(f"ReLU corner: PyTorch reports d ReLU/dz at z = 0 as {r.grad.item():g} (a convention, not a true slope)")
print(f"torch version {torch.__version__}")

if __name__ == "__main__":
    assert max_auto <= TOL_AUTO
    assert max_fd <= TOL_FD
    assert max_fd_auto <= TOL_FD
    assert max_f32 <= TOL_F32
    print("CHECK: hand = finite difference ~ autograd within stated tolerances -> PASS")
