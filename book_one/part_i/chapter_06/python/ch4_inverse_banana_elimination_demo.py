#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four WD V12 — PROVISIONAL educational demonstration (NOT a sealed experiment).

Section 7.6 inverse problem, WD V12 continuity revision:
  desired apple output a* = 0.995  ->  z* = ln(199) ~ 5.293304824724491

WD V12 replaces the WD V11 hypothetical vectors x_B, x_C, x_D with the rows of the
Chapter Two illustrative binary teaching table (normalized mass, redness):
  apple (0.6, 0.8) label 1, banana (0.5, 0.0) label 0, orange (0.4, 0.1) label 0,
  another apple (0.4, 0.9) label 1.
Labels 1 and 0 have infinite logits, so the desired outputs 0.995 and 0.005 stand in for them.

The three-example system is solved by HAND ELIMINATION (Main Chapter); Cramer's rule is
printed only as an Advanced cross-check.

Status:
  - ILLUSTRATIVE / PROVISIONAL educational demonstration for WD V12; not measured data.
  - The WD V11 script ch4_inverse_weight_ambiguity_demo.py and its figure are preserved unchanged.
  - Final line deliberately does NOT end with "-> PASS"; not counted by the Exercise 15 runner.

Usage:
  python ch4_inverse_banana_elimination_demo.py            # tables only (standard library)
  python ch4_inverse_banana_elimination_demo.py --figure   # also writes Figure 4.12 (WD V12 rebuild)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

APPLE = (0.6, 0.8)
BANANA = (0.5, 0.0)
ORANGE = (0.4, 0.1)
ANOTHER_APPLE = (0.4, 0.9)
START = (0.5, -0.2, 0.10)
A_YES, A_NO = 0.995, 0.005


def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))


def logit(p):
    return math.log(p / (1.0 - p))


def output(params, x):
    w1, w2, b = params
    return sigmoid(w1 * x[0] + w2 * x[1] + b)


def candidates(z_star):
    x1, x2 = APPLE
    w1, w2, b = START
    norm2 = x1 * x1 + x2 * x2 + 1.0
    t = (z_star - (w1 * x1 + w2 * x2 + b)) / norm2
    return {
        "C1 change b only": (w1, w2, z_star - w1 * x1 - w2 * x2),
        "C2 change w1 only": ((z_star - w2 * x2 - b) / x1, w2, b),
        "C3 change w2 only": (w1, (z_star - w1 * x1 - b) / x2, b),
        "C4 minimum norm": (z_star * x1 / norm2, z_star * x2 / norm2, z_star / norm2),
        "C5 nearest to start": (w1 + t * x1, w2 + t * x2, b + t),
    }


def apple_and_banana_with_b(z_star, b):
    """Banana row 0.5*w1 + 0*w2 + b = -z* gives w1; the apple row then gives w2."""
    w1 = (-z_star - b) / 0.5
    w2 = (z_star - 0.6 * w1 - b) / 0.8
    return (w1, w2, b)


def eliminate(z_star):
    """Hand elimination for apple, banana, orange (the Main Chapter steps)."""
    # E1: 0.6 w1 + 0.8 w2 + b =  z*
    # E2: 0.5 w1 + 0.0 w2 + b = -z*
    # E3: 0.4 w1 + 0.1 w2 + b = -z*
    # E2 - E3: 0.1 w1 - 0.1 w2 = 0          ->  w2 = w1
    # E1 - E2: 0.1 w1 + 0.8 w2 = 2 z*       ->  0.9 w1 = 2 z*
    w1 = 2.0 * z_star / 0.9
    w2 = w1
    b = -z_star - 0.5 * w1
    return (w1, w2, b)


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def cramer(rows, rhs):
    m = [[x[0], x[1], 1.0] for x in rows]
    d = det3(m)
    sol = []
    for col in range(3):
        mc = [r[:] for r in m]
        for r in range(3):
            mc[r][col] = rhs[r]
        sol.append(det3(mc) / d)
    return tuple(sol), d


def make_figure(z_star, cands, sol):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    BG, INK, ACCENT, WARN, GRID, ALERT = "#F7F5F0", "#2C3E50", "#1F5D51", "#8B6914", "#D5D0C8", "#C0392B"
    root = Path(__file__).resolve().parents[1]
    out = root / "outputs" / "ch4_fig12_inverse_weight_ambiguity_v12.png"

    def style(ax):
        ax.set_facecolor(BG)
        for spine in ax.spines.values():
            spine.set_color(INK)
        ax.tick_params(colors=INK, labelsize=11)
        ax.grid(True, color=GRID, lw=0.6)

    fig = plt.figure(figsize=(12.0, 11.0))
    gs = fig.add_gridspec(2, 2, height_ratios=(1.0, 1.0), hspace=0.42, wspace=0.26)
    ax_a, ax_b, ax_c = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1]), fig.add_subplot(gs[1, :])

    style(ax_a)
    zs = [-8 + 16 * k / 400 for k in range(401)]
    ax_a.plot(zs, [sigmoid(z) for z in zs], color=ACCENT, lw=2.6, label="a = sigmoid(z)")
    ax_a.axhline(A_YES, color=WARN, lw=1.4, ls="--", label="desired a* = 0.995")
    ax_a.axvline(z_star, color=WARN, lw=1.4, ls=":", label=f"z* = ln 199 ≈ {z_star:.4f}")
    ax_a.scatter([0.24], [sigmoid(0.24)], color=INK, zorder=5, s=50, label="continuity z = 0.24")
    ax_a.scatter([z_star], [A_YES], color=ALERT, zorder=6, s=56)
    ax_a.set_xlabel("score z", color=INK, fontsize=12)
    ax_a.set_ylabel("activation a", color=INK, fontsize=12)
    ax_a.set_title("(a) Reverse the sigmoid:\none desired output → one score", color=INK, fontsize=13)
    ax_a.legend(fontsize=10, loc="upper left", framealpha=0.95)

    style(ax_b)
    x1, x2 = APPLE
    w1s = [-2.0 + 13.0 * k / 200 for k in range(201)]
    line_specs = ((START[2], ACCENT, "-", "b = 0.10 (C2, C3)"),
                  (cands["C4 minimum norm"][2], WARN, "--", "b = 2.65 (C4)"),
                  (cands["C5 nearest to start"][2], ALERT, "-.", "b = 2.63 (C5)"),
                  (cands["C1 change b only"][2], INK, ":", "b = 5.15 (C1)"))
    for b_val, colour, ls, lab in line_specs:
        ax_b.plot(w1s, [(z_star - b_val - x1 * w1) / x2 for w1 in w1s], color=colour, lw=1.8, ls=ls,
                  label=lab)
    markers = {"C1": "o", "C2": "s", "C3": "^", "C4": "D", "C5": "P"}
    offsets = {"C1": (10, -4), "C2": (-26, 8), "C3": (8, 4), "C4": (-28, 6), "C5": (8, -2)}
    for name, p in cands.items():
        tag = name.split()[0]
        ax_b.scatter([p[0]], [p[1]], marker=markers[tag], s=80, zorder=6, color=ALERT, edgecolor=INK)
        ax_b.annotate(tag, (p[0], p[1]), textcoords="offset points", xytext=offsets[tag],
                      fontsize=11, color=INK, fontweight="bold")
    ax_b.scatter([START[0]], [START[1]], marker="x", s=80, color=INK, zorder=7)
    ax_b.annotate("start (b = 0.10)", (START[0], START[1]), textcoords="offset points", xytext=(-92, -16),
                  fontsize=10, color=INK)
    ax_b.set_xlim(-2.0, 11.0)
    ax_b.set_ylim(-4.0, 8.0)
    ax_b.set_xlabel("w1", color=INK, fontsize=12)
    ax_b.set_ylabel("w2", color=INK, fontsize=12)
    ax_b.set_title("(b) For each bias b, a whole line of (w1, w2)\nreaches z* on the apple", color=INK, fontsize=13)
    ax_b.legend(title="solution line when", fontsize=10, title_fontsize=10, loc="upper right", framealpha=0.95)

    style(ax_c)
    names = [n.split()[0] for n in cands] + ["3-ex."]
    params = list(cands.values()) + [sol]
    idx = list(range(len(names)))
    width = 0.38
    apple_out = [output(p, APPLE) for p in params]
    banana_out = [output(p, BANANA) for p in params]
    ax_c.bar([i - width / 2 for i in idx], apple_out, width, color=ACCENT, label="output on apple (0.6, 0.8)")
    ax_c.bar([i + width / 2 for i in idx], banana_out, width, color=WARN,
             label="output on Chapter Two banana (0.5, 0.0)")
    for i, v in enumerate(banana_out):
        ax_c.text(i + width / 2, v + 0.02, f"{v:.3f}", ha="center", fontsize=10, color=INK)
    ax_c.axhline(A_NO, color=ALERT, lw=1.4, ls="--", label="desired banana output 0.005")
    ax_c.set_xticks(idx)
    ax_c.set_xticklabels(names, color=INK, fontsize=12)
    ax_c.set_ylim(0, 1.12)
    ax_c.set_ylabel("neuron output a", color=INK, fontsize=12)
    ax_c.set_title("(c) C1–C5 give the same apple output but fail the banana; the three-example solution fits both",
                   color=INK, fontsize=13)
    ax_c.legend(fontsize=10.5, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3, framealpha=0.95)

    fig.suptitle("Figure 4.12 (WD V12, provisional educational demonstration)", color=INK, fontsize=14, y=0.985)
    fig.patch.set_facecolor(BG)
    fig.savefig(out, dpi=170, bbox_inches="tight", facecolor=fig.get_facecolor(), metadata={"Software": None})
    plt.close(fig)
    print("wrote", out.relative_to(root))


def main():
    print("PROVISIONAL EDUCATIONAL DEMONSTRATION — Chapter Four WD V12 Section 7.6 (not a sealed Track-A experiment)")
    z_star = logit(A_YES)
    print(f"z* = ln(0.995/0.005) = ln 199 = {z_star:.15f}   sigmoid(z*) = {sigmoid(z_star):.6f}")
    print()

    cands = candidates(z_star)
    print("ONE LABELED EXAMPLE (apple): many exact solutions")
    print("candidate             w1          w2          b           a_apple   a_banana")
    for name, p in cands.items():
        print(f"{name:<20} {p[0]:+.6f}  {p[1]:+.6f}  {p[2]:+.6f}  {output(p, APPLE):.6f}  {output(p, BANANA):.6f}")
    print()

    print("TWO LABELED EXAMPLES (apple 0.995, banana 0.005): a line of solutions remains")
    print("free b      w1           w2           a_apple   a_banana  a_orange")
    two = []
    for b in (-3.0, 0.0, 3.0):
        p = apple_and_banana_with_b(z_star, b)
        two.append(p)
        print(f"{b:+.1f}   {p[0]:+.6f}  {p[1]:+.6f}  {output(p, APPLE):.6f}  {output(p, BANANA):.6f}  "
              f"{output(p, ORANGE):.6f}")
    print()

    sol = eliminate(z_star)
    print("THREE LABELED EXAMPLES (apple, banana, orange) by hand elimination")
    print("  E2 - E3: 0.1 w1 - 0.1 w2 = 0           -> w2 = w1")
    print(f"  E1 - E2: 0.1 w1 + 0.8 w2 = 2 z* = {2 * z_star:.6f} -> 0.9 w1 = {2 * z_star:.6f}")
    print(f"  w1 = w2 = {sol[0]:.6f}   b = -z* - 0.5 w1 = {sol[2]:.6f}")
    rows = [APPLE, BANANA, ORANGE]
    targets = [A_YES, A_NO, A_NO]
    for x, t in zip(rows, targets):
        print(f"  x={x}  desired={t}  output={output(sol, x):.6f}")
    print()

    x4_out = output(sol, ANOTHER_APPLE)
    z4 = sol[0] * ANOTHER_APPLE[0] + sol[1] * ANOTHER_APPLE[1] + sol[2]
    print("FOURTH LABELED EXAMPLE (Chapter Two 'another apple' (0.4, 0.9), desired 0.995)")
    print(f"  three-example solution gives z = {z4:.6f}, output = {x4_out:.6f} (not 0.995): no exact four-example solution")
    print()

    sol_c, d = cramer(rows, [logit(t) for t in targets])
    diff = max(abs(a - b) for a, b in zip(sol, sol_c))
    print("ADVANCED CROSS-CHECK (Cramer's rule)")
    print(f"  determinant = {d:+.6f}   solution = ({sol_c[0]:+.6f}, {sol_c[1]:+.6f}, {sol_c[2]:+.6f})   "
          f"max |elimination - Cramer| = {diff:.1e}")
    print()

    ok = abs(z_star - 5.293304824724491) < 1e-12
    ok &= all(abs(output(p, APPLE) - A_YES) < 1e-12 for p in cands.values())
    ok &= all(abs(output(p, BANANA) - A_NO) < 1e-12 for p in two)
    ok &= all(abs(output(sol, x) - t) < 1e-12 for x, t in zip(rows, targets))
    ok &= abs(x4_out - A_YES) > 1e-3
    ok &= diff < 1e-9 and abs(d) > 1e-9

    if "--figure" in sys.argv:
        make_figure(z_star, cands, sol)

    print("SELF-CHECK (z* anchor, five exact apple solutions, two-example line, unique elimination solve, "
          "inconsistent 4th, Cramer agreement):", "OK" if ok else "FAILED")
    print("STATUS: provisional educational demonstration pending Author experimental GO — not counted as sealed PASS")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
