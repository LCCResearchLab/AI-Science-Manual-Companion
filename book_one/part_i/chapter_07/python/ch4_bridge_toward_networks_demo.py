#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four WD V12 — PROVISIONAL educational demonstration (NOT a sealed experiment).

Section 14 "Bridge toward networks of neurons". Conceptual / illustrative only:

  Part 1  gradient with respect to the INPUT of the continuity neuron (dL/dx = dL/dz * w)
  Part 2  a 2 -> 3 -> 1 network on the continuity apple: forward, backward, dL/dx with
          the three hidden-path contributions added at the merge (fan-in in the backward pass)
  Part 3  activation derivative table: sigmoid, tanh, ReLU (including the continuity z = 0.24)
  Part 4  multi-example training: apple only versus apple AND the Chapter Two banana
  Part 5  multiple outputs: the Chapter Two three-row weight matrix, dL/dW as an outer product
  Part 6  a numerical vanishing-gradient example: 0.25^n and chains of sigmoid / tanh / ReLU

Status:
  - ILLUSTRATIVE / PROVISIONAL educational demonstration for WD V12.
  - Hidden-layer and output weights are arbitrary teaching numbers (hidden rows reuse the
    Chapter Two illustrative three-row layer); nothing here is trained or measured.
  - Apple x = (0.6, 0.8), label 1, and Chapter Two banana x = (0.5, 0.0), label 0, are the
    illustrative Chapter Two teaching-table rows (normalized mass, redness); not measured data.
  - Final line deliberately does NOT end with "-> PASS"; not counted by the Exercise 15 runner.

Usage:
  python ch4_bridge_toward_networks_demo.py            # tables only (standard library)
  python ch4_bridge_toward_networks_demo.py --figure   # also writes Figure 4.13 (needs Matplotlib)
  python ch4_bridge_toward_networks_demo.py --torch    # also cross-checks Part 2 with PyTorch autograd
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

APPLE = ((0.6, 0.8), 1.0)
BANANA = ((0.5, 0.0), 0.0)
START = (0.5, -0.2, 0.10)                      # continuity neuron w1, w2, b

W1 = [[0.5, -0.2], [-0.3, 0.4], [0.2, 0.1]]    # hidden layer (Chapter Two illustrative rows)
B1 = [0.10, 0.05, -0.05]
V = [0.6, -0.4, 0.5]                           # output weights (arbitrary teaching numbers)
B2 = 0.0


def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))


def d_sigmoid(z):
    a = sigmoid(z)
    return a * (1.0 - a)


def d_tanh(z):
    return 1.0 - math.tanh(z) ** 2


def relu(z):
    return z if z > 0.0 else 0.0


def d_relu(z):
    return 1.0 if z > 0.0 else 0.0             # convention at z = 0: slope 0 (as in PyTorch)


# ----------------------------------------------------------------------------------------
# Part 1 — single neuron: dL/dx
# ----------------------------------------------------------------------------------------
def neuron_loss(params, x, y):
    w1, w2, b = params
    return (sigmoid(w1 * x[0] + w2 * x[1] + b) - y) ** 2


def part1():
    (x, y), (w1, w2, b) = APPLE, START
    z = w1 * x[0] + w2 * x[1] + b
    a = sigmoid(z)
    dL_dz = 2.0 * (a - y) * a * (1.0 - a)
    dL_dx = (dL_dz * w1, dL_dz * w2)
    h = 1e-6
    fd = []
    for i in range(2):
        xp, xm = list(x), list(x)
        xp[i] += h
        xm[i] -= h
        fd.append((neuron_loss(START, xp, y) - neuron_loss(START, xm, y)) / (2 * h))
    print("PART 1  gradient with respect to the input (continuity neuron, apple)")
    print(f"  dL/dz = {dL_dz:+.6f}")
    print(f"  dL/dx1 = dL/dz * w1 = {dL_dz:+.6f} * {w1:+.1f} = {dL_dx[0]:+.6f}   (finite difference {fd[0]:+.6f})")
    print(f"  dL/dx2 = dL/dz * w2 = {dL_dz:+.6f} * {w2:+.1f} = {dL_dx[1]:+.6f}   (finite difference {fd[1]:+.6f})")
    print()
    return dL_dx, fd


# ----------------------------------------------------------------------------------------
# Part 2 — 2 -> 3 -> 1 network
# ----------------------------------------------------------------------------------------
def net_forward(x, W1_=W1, B1_=B1, V_=V, B2_=B2):
    zh = [W1_[j][0] * x[0] + W1_[j][1] * x[1] + B1_[j] for j in range(3)]
    h = [sigmoid(z) for z in zh]
    zo = sum(V_[j] * h[j] for j in range(3)) + B2_
    yhat = sigmoid(zo)
    return zh, h, zo, yhat


def net_loss(x, y, W1_=W1, B1_=B1, V_=V, B2_=B2):
    return (net_forward(x, W1_, B1_, V_, B2_)[3] - y) ** 2


def net_backward(x, y):
    zh, h, zo, yhat = net_forward(x)
    dL_dyhat = 2.0 * (yhat - y)
    delta_o = dL_dyhat * yhat * (1.0 - yhat)                   # dL/dz_out
    dL_dV = [delta_o * h[j] for j in range(3)]
    dL_dB2 = delta_o
    dL_dh = [delta_o * V[j] for j in range(3)]                 # what each hidden neuron receives
    delta_h = [dL_dh[j] * h[j] * (1.0 - h[j]) for j in range(3)]
    dL_dW1 = [[delta_h[j] * x[i] for i in range(2)] for j in range(3)]
    dL_dB1 = delta_h[:]
    paths = [[delta_h[j] * W1[j][i] for j in range(3)] for i in range(2)]   # per-path contributions
    dL_dx = [sum(paths[i]) for i in range(2)]                  # merge: ADD the three paths
    return dict(zh=zh, h=h, zo=zo, yhat=yhat, loss=(yhat - y) ** 2, dL_dyhat=dL_dyhat,
                delta_o=delta_o, dL_dV=dL_dV, dL_dB2=dL_dB2, dL_dh=dL_dh, delta_h=delta_h,
                dL_dW1=dL_dW1, dL_dB1=dL_dB1, paths=paths, dL_dx=dL_dx)


def net_fd(x, y, h=1e-6):
    """Central differences for every parameter and both inputs (checks Part 2)."""
    out = {}
    for j in range(3):
        for i in range(2):
            Wp = [r[:] for r in W1]; Wm = [r[:] for r in W1]
            Wp[j][i] += h; Wm[j][i] -= h
            out[f"W1[{j}][{i}]"] = (net_loss(x, y, Wp) - net_loss(x, y, Wm)) / (2 * h)
        Bp, Bm = B1[:], B1[:]
        Bp[j] += h; Bm[j] -= h
        out[f"b1[{j}]"] = (net_loss(x, y, W1, Bp) - net_loss(x, y, W1, Bm)) / (2 * h)
        Vp, Vm = V[:], V[:]
        Vp[j] += h; Vm[j] -= h
        out[f"v[{j}]"] = (net_loss(x, y, W1, B1, Vp) - net_loss(x, y, W1, B1, Vm)) / (2 * h)
    out["b2"] = (net_loss(x, y, W1, B1, V, B2 + h) - net_loss(x, y, W1, B1, V, B2 - h)) / (2 * h)
    for i in range(2):
        xp, xm = list(x), list(x)
        xp[i] += h; xm[i] -= h
        out[f"x[{i}]"] = (net_loss(xp, y) - net_loss(xm, y)) / (2 * h)
    return out


def part2():
    x, y = APPLE
    r = net_backward(x, y)
    print("PART 2  a 2 -> 3 -> 1 network on the continuity apple (illustrative weights)")
    print("  forward")
    for j in range(3):
        print(f"    hidden {j + 1}: z = {r['zh'][j]:+.6f}   h = sigmoid(z) = {r['h'][j]:.6f}")
    print(f"    output:   z = {r['zo']:+.6f}   y_hat = {r['yhat']:.6f}   label 1   L = {r['loss']:.6f}")
    print("  backward")
    print(f"    dL/dy_hat = {r['dL_dyhat']:+.6f}    dL/dz_out = {r['delta_o']:+.6f}")
    print("    output weights dL/dv = " + "  ".join(f"{g:+.6f}" for g in r["dL_dV"]) + f"   dL/db2 = {r['dL_dB2']:+.6f}")
    print("    sent back to hidden dL/dh = " + "  ".join(f"{g:+.6f}" for g in r["dL_dh"]))
    print("    hidden dL/dz_h = " + "  ".join(f"{g:+.6f}" for g in r["delta_h"]))
    for j in range(3):
        print(f"    hidden {j + 1} dL/dW1 row = ({r['dL_dW1'][j][0]:+.6f}, {r['dL_dW1'][j][1]:+.6f})   dL/db1 = {r['dL_dB1'][j]:+.6f}")
    print("  merge at the inputs (each input feeds three hidden neurons; backward contributions ADD)")
    for i in range(2):
        terms = " + ".join(f"({c:+.6f})" for c in r["paths"][i])
        print(f"    dL/dx{i + 1} = {terms} = {r['dL_dx'][i]:+.6f}")
    fd = net_fd(x, y)
    analytic = {}
    for j in range(3):
        for i in range(2):
            analytic[f"W1[{j}][{i}]"] = r["dL_dW1"][j][i]
        analytic[f"b1[{j}]"] = r["dL_dB1"][j]
        analytic[f"v[{j}]"] = r["dL_dV"][j]
    analytic["b2"] = r["dL_dB2"]
    for i in range(2):
        analytic[f"x[{i}]"] = r["dL_dx"][i]
    max_err = max(abs(analytic[k] - fd[k]) for k in fd)
    print(f"  max |backward - finite difference| over 13 parameters + 2 inputs = {max_err:.1e}")
    print()
    return r, max_err


def part2_torch(r):
    import torch

    x = torch.tensor(APPLE[0], dtype=torch.float64, requires_grad=True)
    W = torch.tensor(W1, dtype=torch.float64, requires_grad=True)
    b1 = torch.tensor(B1, dtype=torch.float64, requires_grad=True)
    v = torch.tensor(V, dtype=torch.float64, requires_grad=True)
    b2 = torch.tensor(B2, dtype=torch.float64, requires_grad=True)
    yhat = torch.sigmoid(v @ torch.sigmoid(W @ x + b1) + b2)
    loss = (yhat - APPLE[1]) ** 2
    loss.backward()
    diffs = [abs(W.grad[j][i].item() - r["dL_dW1"][j][i]) for j in range(3) for i in range(2)]
    diffs += [abs(b1.grad[j].item() - r["dL_dB1"][j]) for j in range(3)]
    diffs += [abs(v.grad[j].item() - r["dL_dV"][j]) for j in range(3)]
    diffs += [abs(b2.grad.item() - r["dL_dB2"])]
    diffs += [abs(x.grad[i].item() - r["dL_dx"][i]) for i in range(2)]
    print(f"  PyTorch {torch.__version__} autograd x.grad = ({x.grad[0].item():+.6f}, {x.grad[1].item():+.6f}); "
          f"max |hand - autograd| = {max(diffs):.1e}")
    print()
    return max(diffs)


# ----------------------------------------------------------------------------------------
# Part 3 — activation derivatives
# ----------------------------------------------------------------------------------------
def part3():
    print("PART 3  activation functions and their derivatives")
    print("  z        sigmoid   sigmoid'   tanh       tanh'      ReLU      ReLU'")
    rows = []
    for z in (-5.86, -1.0, 0.0, 0.24, 1.0, 5.86):
        row = (z, sigmoid(z), d_sigmoid(z), math.tanh(z), d_tanh(z), relu(z), d_relu(z))
        rows.append(row)
        print(f"  {z:+.2f}    {row[1]:.6f}  {row[2]:.6f}   {row[3]:+.6f}  {row[4]:.6f}   {row[5]:.4f}    {row[6]:.0f}")
    print("  maxima of the slope: sigmoid 0.25 at z=0; tanh 1 at z=0; ReLU 1 for every z>0 (0 for z<0)")
    print()
    return rows


# ----------------------------------------------------------------------------------------
# Part 4 — multi-example training: apple only versus apple + banana
# ----------------------------------------------------------------------------------------
def neuron_grad(params, x, y):
    w1, w2, b = params
    a = sigmoid(w1 * x[0] + w2 * x[1] + b)
    g = 2.0 * (a - y) * a * (1.0 - a)
    return (g * x[0], g * x[1], g)


def outputs(params):
    w1, w2, b = params
    return tuple(sigmoid(w1 * x[0] + w2 * x[1] + b) for x, _ in (APPLE, BANANA))


def train(examples, steps, eta=1.0):
    p = START
    for _ in range(steps):
        grads = [neuron_grad(p, x, y) for x, y in examples]
        mean = tuple(sum(g[k] for g in grads) / len(grads) for k in range(3))
        p = tuple(p[k] - eta * mean[k] for k in range(3))
    return p


def combined_loss(params):
    return 0.5 * (neuron_loss(params, *APPLE) + neuron_loss(params, *BANANA))


def part4():
    print("PART 4  multi-example training (continuity neuron, eta = 1.0)")
    a0, b0 = outputs(START)
    print(f"  start:            apple a = {a0:.6f} (label 1)   banana a = {b0:.6f} (label 0)   "
          f"combined loss = {combined_loss(START):.6f}")
    ga, gb = neuron_grad(START, *APPLE), neuron_grad(START, *BANANA)
    gm = tuple((ga[k] + gb[k]) / 2 for k in range(3))
    print("  first-step gradients (w1, w2, b):")
    print("    apple  " + "  ".join(f"{v:+.6f}" for v in ga))
    print("    banana " + "  ".join(f"{v:+.6f}" for v in gb))
    print("    mean   " + "  ".join(f"{v:+.6f}" for v in gm))
    results = {}
    for name, examples in (("apple only", [APPLE]), ("apple + banana", [APPLE, BANANA])):
        for steps in (5, 100):
            p = train(examples, steps)
            a, b = outputs(p)
            results[(name, steps)] = (p, a, b)
            print(f"  {name:<15} {steps:>3} steps: w=({p[0]:+.6f}, {p[1]:+.6f}) b={p[2]:+.6f}   "
                  f"apple a = {a:.6f}   banana a = {b:.6f}   combined loss = {combined_loss(p):.6f}")
    print()
    return results, (ga, gb, gm)


# ----------------------------------------------------------------------------------------
# Part 5 — multiple outputs and the weight-matrix view
# ----------------------------------------------------------------------------------------
def part5():
    x, target = APPLE[0], (1.0, 0.0, 0.0)
    names = ("apple", "banana", "orange")
    z = [W1[k][0] * x[0] + W1[k][1] * x[1] + B1[k] for k in range(3)]
    a = [sigmoid(v) for v in z]
    loss = sum((a[k] - target[k]) ** 2 for k in range(3))
    delta = [2.0 * (a[k] - target[k]) * a[k] * (1.0 - a[k]) for k in range(3)]
    dW = [[delta[k] * x[i] for i in range(2)] for k in range(3)]
    dx = [sum(delta[k] * W1[k][i] for k in range(3)) for i in range(2)]
    W_new = [[W1[k][i] - dW[k][i] for i in range(2)] for k in range(3)]
    b_new = [B1[k] - delta[k] for k in range(3)]
    a_new = [sigmoid(W_new[k][0] * x[0] + W_new[k][1] * x[1] + b_new[k]) for k in range(3)]
    loss_new = sum((a_new[k] - target[k]) ** 2 for k in range(3))
    print("PART 5  three outputs: z = W x + b with the Chapter Two three-row layer, one-hot apple label (1, 0, 0)")
    for k in range(3):
        print(f"  {names[k]:<7} z = {z[k]:+.6f}  a = {a[k]:.6f}  target {target[k]:.0f}  "
              f"dL/dz = {delta[k]:+.6f}  dL/dW row = ({dW[k][0]:+.6f}, {dW[k][1]:+.6f})")
    print(f"  loss = sum of three squared gaps = {loss:.6f}")
    print(f"  dL/dW is the outer product (dL/dz) x^T: shape 3 x 2, the same shape as W")
    print(f"  dL/dx = W^T (dL/dz) = ({dx[0]:+.6f}, {dx[1]:+.6f})")
    print("  after one update (eta = 1): a = " + "  ".join(f"{v:.6f}" for v in a_new) + f"   loss = {loss_new:.6f}")
    print()
    return z, a, loss, delta, dW, dx, a_new, loss_new


# ----------------------------------------------------------------------------------------
# Part 6 — vanishing gradients
# ----------------------------------------------------------------------------------------
def chain_slope(n, act, d_act, x0=0.24):
    """d(output)/d(input) for n stacked one-input neurons with weight 1 and bias 0."""
    value, slope = x0, 1.0
    for _ in range(n):
        slope *= d_act(value)
        value = act(value)
    return slope


def part6():
    print("PART 6  vanishing gradient: product of n local slopes")
    print("  n    0.25^n (sigmoid best case)   sigmoid chain   tanh chain    ReLU chain (active)")
    rows = []
    for n in (1, 2, 3, 5, 10, 20):
        row = (n, 0.25 ** n, chain_slope(n, sigmoid, d_sigmoid), chain_slope(n, math.tanh, d_tanh),
               chain_slope(n, relu, d_relu))
        rows.append(row)
        print(f"  {n:<3}  {row[1]:.6e}                 {row[2]:.6e}    {row[3]:.6e}  {row[4]:.6e}")
    print("  chains: n one-input neurons, weight 1, bias 0, input 0.24")
    print()
    return rows


# ----------------------------------------------------------------------------------------
# Figure 4.13
# ----------------------------------------------------------------------------------------
def make_figure(r):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, FancyArrowPatch

    BG, INK, ACCENT, WARN, ALERT = "#F7F5F0", "#2C3E50", "#1F5D51", "#8B6914", "#C0392B"
    root = Path(__file__).resolve().parents[1]
    out = root / "outputs" / "ch4_fig13_bridge_2_3_1_network.png"
    out.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(12.0, 7.6))
    ax.set_facecolor(BG)
    fig.patch.set_facecolor(BG)
    ax.set_xlim(0, 12)
    ax.set_ylim(-0.4, 7.2)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 0.52
    inp = [(1.6, 4.6), (1.6, 2.4)]
    hid = [(6.0, 5.7), (6.0, 3.5), (6.0, 1.3)]
    outp = (10.2, 3.5)

    def node(xy, title, value, fc):
        ax.add_patch(Circle(xy, R, facecolor=fc, edgecolor=INK, lw=1.6, zorder=4))
        ax.text(xy[0], xy[1] + 0.12, title, ha="center", va="center", fontsize=12, color=INK,
                fontweight="bold", zorder=5)
        ax.text(xy[0], xy[1] - 0.2, value, ha="center", va="center", fontsize=8.5, color=INK, zorder=5)

    def arrow(p, q, colour, offset, style, rad):
        dx, dy = q[0] - p[0], q[1] - p[1]
        d = math.hypot(dx, dy)
        ux, uy = dx / d, dy / d
        nx, ny = -uy * offset, ux * offset
        a = (p[0] + ux * (R + 0.05) + nx, p[1] + uy * (R + 0.05) + ny)
        b = (q[0] - ux * (R + 0.08) + nx, q[1] - uy * (R + 0.08) + ny)
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=13, color=colour, lw=1.5,
                                     ls=style, connectionstyle=f"arc3,rad={rad}", zorder=2))

    for i, xy in enumerate(inp):
        node(xy, f"x{i + 1}", f"{APPLE[0][i]:.1f}", "#E8F0ED")
    for j, xy in enumerate(hid):
        node(xy, f"h{j + 1}", f"{r['h'][j]:.4f}", "#E8F0ED")
    node(outp, "ŷ", f"{r['yhat']:.4f}", "#F5E6D3")

    for p in inp:
        for q in hid:
            arrow(p, q, ACCENT, +0.09, "-", 0.0)
            arrow(q, p, ALERT, +0.09, "--", 0.0)
    for q in hid:
        arrow(q, outp, ACCENT, +0.09, "-", 0.0)
        arrow(outp, q, ALERT, +0.09, "--", 0.0)

    ax.text(0.55, 4.6, "mass", ha="center", va="center", fontsize=9, color=INK)
    ax.text(0.55, 2.4, "redness", ha="center", va="center", fontsize=9, color=INK)
    ax.text(11.35, 3.5, f"label 1\nL = {r['loss']:.4f}", ha="center", va="center", fontsize=9, color=INK)

    ax.text(1.6, 0.55, f"∂L/∂x1 = {r['dL_dx'][0]:+.4f}\n∂L/∂x2 = {r['dL_dx'][1]:+.4f}\n(three paths added)",
            ha="center", va="center", fontsize=8.5, color=ALERT)
    ax.text(6.0, 6.75, "hidden layer: 3 sigmoid neurons (rows of W1)", ha="center", fontsize=9.5, color=INK)
    ax.text(10.2, 2.55, f"∂L/∂z_out = {r['delta_o']:+.4f}", ha="center", fontsize=8.5, color=ALERT)

    ax.plot([3.4, 4.1], [0.3, 0.3], color=ACCENT, lw=1.8)
    ax.text(4.2, 0.3, "forward: values (inputs → prediction)", va="center", fontsize=9, color=INK)
    ax.plot([8.0, 8.7], [0.3, 0.3], color=ALERT, lw=1.8, ls="--")
    ax.text(8.8, 0.3, "backward: sensitivities ∂L/∂(·)", va="center", fontsize=9, color=INK)
    ax.text(6.0, -0.25, "Conceptual illustration of the next educational stage, not an experimental result.",
            ha="center", va="center", fontsize=9.5, color=WARN, style="italic")

    fig.suptitle("Figure 4.13 — Conceptual 2 → 3 → 1 network (provisional educational illustration)",
                 color=INK, fontsize=12.5, y=0.97)
    fig.savefig(out, dpi=180, bbox_inches="tight", facecolor=fig.get_facecolor(), metadata={"Software": None})
    plt.close(fig)
    print("wrote", out.relative_to(root))


def main():
    print("PROVISIONAL EDUCATIONAL DEMONSTRATION — Chapter Four WD V12 Section 14 (not a sealed Track-A experiment)")
    print()
    dL_dx, fd1 = part1()
    r, max_err = part2()
    torch_err = 0.0
    if "--torch" in sys.argv:
        torch_err = part2_torch(r)
    rows3 = part3()
    results4, grads4 = part4()
    z5, a5, loss5, delta5, dW5, dx5, a5_new, loss5_new = part5()
    rows6 = part6()

    ok = True
    ok &= abs(dL_dx[0] - (-0.108502)) < 5e-7 and abs(dL_dx[1] - 0.043401) < 5e-7
    ok &= all(abs(dL_dx[i] - fd1[i]) < 1e-8 for i in range(2))
    ok &= max_err < 1e-8 and torch_err < 1e-12
    ok &= abs(sum(r["paths"][0]) - r["dL_dx"][0]) < 1e-15
    ok &= abs(rows3[3][2] - 0.246434) < 5e-7                     # sigmoid'(0.24)
    _, a_apple_only, b_apple_only = results4[("apple only", 5)]
    _, a_comb, b_comb = results4[("apple + banana", 100)]
    ok &= abs(a_apple_only - 0.816458) < 5e-7                    # matches Section 11
    ok &= b_apple_only > outputs(START)[1]                       # apple-only training raises banana
    ok &= a_comb > 0.5 > b_comb                                  # combined training separates them
    ok &= [round(v, 12) for v in z5] == [0.24, 0.19, 0.15]       # Chapter Two multiclass scores
    ok &= loss5_new < loss5
    ok &= abs(rows6[4][1] - 0.25 ** 10) < 1e-18 and rows6[4][2] < rows6[4][1]

    if "--figure" in sys.argv:
        make_figure(r)

    print("SELF-CHECK (dL/dx vs finite difference, 2-3-1 backward vs finite difference, Section 11 anchor, "
          "banana separation, Chapter Two scores, vanishing product):", "OK" if ok else "FAILED")
    print("STATUS: provisional educational demonstration pending Author experimental GO — not counted as sealed PASS")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
