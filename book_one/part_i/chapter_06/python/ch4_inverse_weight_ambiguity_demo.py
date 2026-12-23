#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four WD V11 — PROVISIONAL educational demonstration (NOT a sealed experiment).

Inverse problem for the continuity apple neuron:
  desired output a* = 0.995  ->  z* = ln(a* / (1 - a*)) = ln(199) ~ 5.293304824724491

Shows that many (w1, w2, b) give the same z* on x_neuron = [0.6, 0.8], that additional
labeled examples constrain the solution, and that a fourth inconsistent example leaves no
exact solution (so a loss and an optimizer are needed). Backpropagation is NOT this inversion.

Status:
  - ILLUSTRATIVE / PROVISIONAL educational demonstration for WD V11.
  - Examples B, C, D are hypothetical feature vectors invented for linear algebra only.
    They are not fruit measurements and carry no Chapter Two or Chapter Three meaning.
  - Final line deliberately does NOT end with "-> PASS"; not counted by the Exercise 15 runner.

Usage:
  python ch4_inverse_weight_ambiguity_demo.py            # tables only (standard library)
  python ch4_inverse_weight_ambiguity_demo.py --figure   # also writes Figure 4.12 (needs Matplotlib)
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

X_APPLE = (0.6, 0.8)
START = (0.5, -0.2, 0.10)
A_TARGET = 0.995


def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))


def logit(p):
    return math.log(p / (1.0 - p))


def output(params, x):
    w1, w2, b = params
    return sigmoid(w1 * x[0] + w2 * x[1] + b)


def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def solve3(rows, rhs):
    """Cramer's rule for three equations w1*x1 + w2*x2 + b = z."""
    m = [[x1, x2, 1.0] for x1, x2 in rows]
    d = det3(m)
    if abs(d) < 1e-12:
        raise ValueError("examples are linearly dependent; no unique solution")
    solution = []
    for col in range(3):
        mc = [row[:] for row in m]
        for r in range(3):
            mc[r][col] = rhs[r]
        solution.append(det3(mc) / d)
    return tuple(solution)


def solve2_with_b(xa, za, xb, zb, b):
    """With b fixed, solve w1*x1 + w2*x2 = z - b for two examples (2x2 Cramer's rule)."""
    d = xa[0] * xb[1] - xa[1] * xb[0]
    ra, rb = za - b, zb - b
    return ((ra * xb[1] - xa[1] * rb) / d, (xa[0] * rb - ra * xb[0]) / d, b)


def candidates(z_star):
    x1, x2 = X_APPLE
    w1, w2, b = START
    norm2 = x1 * x1 + x2 * x2 + 1.0
    z0 = w1 * x1 + w2 * x2 + b
    t = (z_star - z0) / norm2
    return {
        "C1 adjust b only": (w1, w2, z_star - w1 * x1 - w2 * x2),
        "C2 adjust w1 only": ((z_star - w2 * x2 - b) / x1, w2, b),
        "C3 adjust w2 only": (w1, (z_star - w1 * x1 - b) / x2, b),
        "C4 minimum norm": (z_star * x1 / norm2, z_star * x2 / norm2, z_star / norm2),
        "C5 nearest to start": (w1 + t * x1, w2 + t * x2, b + t),
    }


EXAMPLE_B = ((0.9, 0.1), 0.005)
EXAMPLE_C = ((0.2, 0.3), 0.5)
EXAMPLE_D = ((0.5, 0.5), 0.9)


def make_figure(z_star, cands, x_b):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    BG, INK, ACCENT, WARN, GRID, ALERT = "#F7F5F0", "#2C3E50", "#1F5D51", "#8B6914", "#D5D0C8", "#C0392B"
    root = Path(__file__).resolve().parents[1]
    out = root / "outputs" / "ch4_fig12_inverse_weight_ambiguity.png"
    out.parent.mkdir(parents=True, exist_ok=True)

    def style(ax):
        ax.set_facecolor(BG)
        for spine in ax.spines.values():
            spine.set_color(INK)
        ax.tick_params(colors=INK, labelsize=9)
        ax.grid(True, color=GRID, lw=0.6)

    fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.8))

    ax = axes[0]
    style(ax)
    zs = [-8 + 16 * k / 400 for k in range(401)]
    ax.plot(zs, [sigmoid(z) for z in zs], color=ACCENT, lw=2.4, label="a = sigmoid(z)")
    ax.axhline(A_TARGET, color=WARN, lw=1.4, ls="--", label="desired a* = 0.995")
    ax.axvline(z_star, color=WARN, lw=1.4, ls=":", label=f"z* = ln(199) = {z_star:.4f}")
    ax.scatter([0.24], [sigmoid(0.24)], color=INK, zorder=5, s=40, label="continuity z = 0.24, a = 0.5597")
    ax.scatter([z_star], [A_TARGET], color=ALERT, zorder=6, s=46)
    ax.annotate("invert: z* = ln(a*/(1-a*))", xy=(z_star, A_TARGET), xytext=(-7.5, 0.80),
                arrowprops=dict(arrowstyle="->", color=INK), color=INK, fontsize=9)
    ax.set_xlabel("score z", color=INK)
    ax.set_ylabel("activation a", color=INK)
    ax.set_title("(a) Reverse the sigmoid: one target output, one score", color=INK, fontsize=10)
    ax.legend(fontsize=8, loc="lower right")

    ax = axes[1]
    style(ax)
    x1, x2 = X_APPLE
    w1s = [-2.0 + 13.0 * k / 200 for k in range(201)]
    for b_val, colour, ls in ((START[2], ACCENT, "-"), (cands["C5 nearest to start"][2], ALERT, "-."),
                              (cands["C4 minimum norm"][2], WARN, "--"), (cands["C1 adjust b only"][2], INK, ":")):
        ax.plot(w1s, [(z_star - b_val - x1 * w1) / x2 for w1 in w1s], color=colour, lw=2.0, ls=ls,
                label=f"all (w1, w2) giving a* when b = {b_val:.4f}")
    markers = {"C1 adjust b only": "o", "C2 adjust w1 only": "s", "C3 adjust w2 only": "^",
               "C4 minimum norm": "D", "C5 nearest to start": "P"}
    for name, p in cands.items():
        ax.scatter([p[0]], [p[1]], marker=markers[name], s=60, zorder=6, color=ALERT,
                   edgecolor=INK, label=f"{name.split()[0]} b = {p[2]:.3f}")
    ax.scatter([START[0]], [START[1]], marker="x", s=70, color=INK, zorder=7, label="continuity start (0.5, -0.2)")
    ax.set_xlim(-2.0, 11.0)
    ax.set_ylim(-4.0, 8.0)
    ax.set_xlabel("w1", color=INK)
    ax.set_ylabel("w2", color=INK)
    ax.set_title("(b) Infinitely many (w1, w2, b) reach z* on the apple", color=INK, fontsize=10)
    ax.legend(fontsize=7, loc="upper right")

    ax = axes[2]
    style(ax)
    names = list(cands)
    idx = range(len(names))
    width = 0.38
    apple_out = [output(cands[n], X_APPLE) for n in names]
    b_out = [output(cands[n], x_b) for n in names]
    ax.bar([i - width / 2 for i in idx], apple_out, width, color=ACCENT, label="output on apple x = (0.6, 0.8)")
    ax.bar([i + width / 2 for i in idx], b_out, width, color=WARN, label="output on hypothetical x_B = (0.9, 0.1)")
    ax.axhline(A_TARGET, color=ACCENT, lw=1.0, ls="--")
    ax.axhline(EXAMPLE_B[1], color=WARN, lw=1.0, ls="--", label="label for x_B: a* = 0.005")
    ax.set_xticks(list(idx))
    ax.set_xticklabels([n.split()[0] for n in names], color=INK)
    ax.set_ylim(0, 1.5)
    ax.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_ylabel("neuron output a", color=INK)
    ax.set_title("(c) Same apple output, different behaviour elsewhere", color=INK, fontsize=10)
    ax.legend(fontsize=8, loc="upper center", ncol=1, framealpha=0.95)

    fig.suptitle("Figure 4.12 (PROVISIONAL educational demonstration): the inverse problem has many solutions "
                 "until more labeled examples constrain it", color=INK, fontsize=10.5)
    fig.patch.set_facecolor(BG)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(out, dpi=180, facecolor=fig.get_facecolor(), metadata={"Software": None})
    plt.close(fig)
    print("wrote", out.relative_to(root))


def main():
    print("PROVISIONAL EDUCATIONAL DEMONSTRATION — Chapter Four WD V11 (not a sealed Track-A experiment)")
    z_star = logit(A_TARGET)
    print(f"a*={A_TARGET}  z*=ln(a*/(1-a*))={z_star:.15f}  check sigmoid(z*)={sigmoid(z_star):.12f}")
    print()

    cands = candidates(z_star)
    x_b = EXAMPLE_B[0]
    print("ONE LABELED EXAMPLE (apple x=(0.6,0.8), a*=0.995): many exact solutions")
    print("candidate             w1          w2          b           z_apple     a_apple   a_on_x_B")
    for name, p in cands.items():
        z = p[0] * X_APPLE[0] + p[1] * X_APPLE[1] + p[2]
        print(f"{name:<20} {p[0]:+.6f}  {p[1]:+.6f}  {p[2]:+.6f}  {z:.6f}  {output(p, X_APPLE):.6f}  "
              f"{output(p, x_b):.6f}")
    print()

    rows = [X_APPLE, EXAMPLE_B[0], EXAMPLE_C[0]]
    targets = [A_TARGET, EXAMPLE_B[1], EXAMPLE_C[1]]
    rhs = [logit(t) for t in targets]
    print("TWO LABELED EXAMPLES (apple + x_B, a*_B=0.005): none of C1-C5 fits x_B; a line of solutions remains")
    print("free b      w1          w2          a_apple   a_B       a_on_x_C")
    two_example = []
    for b_free in (-3.0, 0.0, 3.0):
        p = solve2_with_b(X_APPLE, rhs[0], x_b, rhs[1], b_free)
        two_example.append(p)
        print(f"{b_free:+.1f}  {p[0]:+.6f}  {p[1]:+.6f}  {output(p, X_APPLE):.6f}  {output(p, x_b):.6f}  "
              f"{output(p, EXAMPLE_C[0]):.6f}")
    print()

    sol = solve3(rows, rhs)
    print("THREE LABELED EXAMPLES (apple, x_B, x_C): unique exact solution")
    print(f"w1={sol[0]:+.6f}  w2={sol[1]:+.6f}  b={sol[2]:+.6f}")
    for (x, t) in zip(rows, targets):
        print(f"  x={x}  desired={t}  output={output(sol, x):.6f}")
    print()

    x_d, t_d = EXAMPLE_D
    a_d = output(sol, x_d)
    print("FOUR LABELED EXAMPLES (add x_D): overdetermined")
    print(f"  x_D={x_d}  desired={t_d}  output of 3-example solution={a_d:.6f}")
    print("  No exact solution satisfies all four labels; a loss must be minimised instead.")
    print()

    ok = True
    ok &= abs(z_star - 5.293304824724491) < 1e-12
    ok &= all(abs(output(p, X_APPLE) - A_TARGET) < 1e-12 for p in cands.values())
    ok &= len({tuple(round(v, 9) for v in p) for p in cands.values()}) == len(cands)
    ok &= all(abs(output(p, X_APPLE) - A_TARGET) < 1e-12 and abs(output(p, x_b) - EXAMPLE_B[1]) < 1e-12
              for p in two_example)
    ok &= all(abs(output(sol, x) - t) < 1e-9 for x, t in zip(rows, targets))
    ok &= abs(a_d - t_d) > 1e-3

    if "--figure" in sys.argv:
        make_figure(z_star, cands, x_b)

    print("SELF-CHECK (z* anchor, five distinct exact solutions, unique 3-example solve, inconsistent 4th):",
          "OK" if ok else "FAILED")
    print("STATUS: provisional educational demonstration pending Author experimental GO — not counted as sealed PASS")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
