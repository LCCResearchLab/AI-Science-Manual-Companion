#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter Four WD V11 — PROVISIONAL educational demonstration (NOT a sealed experiment).

Coordinate descent (Algorithm A) versus simultaneous gradient descent (Algorithm B)
on the identical continuity apple objective

    L(w1, w2, b) = (sigmoid(w1*0.6 + w2*0.8 + b) - 1)^2

Status:
  - ILLUSTRATIVE / PROVISIONAL educational demonstration for WD V11.
  - NOT one of the thirteen sealed V10 Track-A scripts in the historical laboratory set.
  - Lives in the chapter laboratory folder so the Exercise 15 runner
    (non-recursive glob "ch4_*.py" in the historical laboratory set) never counts it.
  - Its final line deliberately does NOT end with "-> PASS".
  - Promotion to a sealed experiment requires a separate Author experimental GO
    (see AI_SCIENCE_MANUAL_CHAPTER_FOUR_WD_V11_PROPOSED_EXPERIMENT_PROTOCOL_COORDINATE_VS_GRADIENT.md).

Usage:
  python ch4_coord_vs_grad_descent_demo.py            # tables only (standard library)
  python ch4_coord_vs_grad_descent_demo.py --figure   # also writes Figure 4.11 (needs Matplotlib)

Counting conventions (identical for both algorithms):
  forward evaluation  = one computation of z, a = sigmoid(z), and L at the current parameters
  partial evaluation  = one scalar partial derivative dL/dtheta_j
  full gradient       = all three partials computed from ONE forward evaluation
  parameter update    = one scalar assignment theta_j <- theta_j - eta * partial
  round               = one gradient-descent iteration, or one coordinate-descent sweep
                        over (w1, w2, b) in that fixed order
  stopping rule       = stop as soon as L <= threshold, checked at the start and after
                        every round; otherwise stop after max_rounds rounds
Wall-clock timings are machine-dependent and are reported as medians over repeats.
"""

from __future__ import annotations

import math
import statistics
import sys
import time
from pathlib import Path

X1, X2, Y_STAR = 0.6, 0.8, 1.0
FEATURES = (X1, X2, 1.0)  # dz/dw1, dz/dw2, dz/db
NAMES = ("w1", "w2", "b")

STARTS = {
    "continuity": (0.5, -0.2, 0.10),
    "zero": (0.0, 0.0, 0.0),
    "moderate": (0.5, -0.2, -2.0),
    "saturated": (0.5, -0.2, -6.0),
}

PRIMARY = {"eta": 1.0, "threshold": 0.01, "max_rounds": 1000}
TARGET_0995 = {"eta": 1.0, "threshold": 2.5e-5, "max_rounds": 20000}
ETA_SENSITIVITY = (0.25, 1.0, 4.0)
TIMING_REPEATS = 200


def sigmoid(z: float) -> float:
    return 1.0 / (1.0 + math.exp(-z))


def new_counter() -> dict:
    return {"forward": 0, "partials": 0, "full_gradients": 0, "updates": 0}


def forward(params, counter):
    counter["forward"] += 1
    w1, w2, b = params
    z = w1 * X1 + w2 * X2 + b
    a = sigmoid(z)
    return z, a, (a - Y_STAR) ** 2


def upstream(a: float) -> float:
    """dL/dz = 2(a - y*) * a(1 - a)."""
    return 2.0 * (a - Y_STAR) * a * (1.0 - a)


def gradient_descent(start, eta, threshold, max_rounds):
    """Algorithm B: all three partials from the same point, then update all together."""
    params = list(start)
    c = new_counter()
    z, a, loss = forward(params, c)
    history = [loss]
    rounds = 0
    while loss > threshold and rounds < max_rounds:
        dL_dz = upstream(a)
        gradient = [dL_dz * f for f in FEATURES]
        c["full_gradients"] += 1
        c["partials"] += 3
        for j in range(3):
            params[j] -= eta * gradient[j]
            c["updates"] += 1
        z, a, loss = forward(params, c)
        history.append(loss)
        rounds += 1
    return {"params": params, "z": z, "a": a, "loss": loss, "rounds": rounds,
            "history": history, "counts": c}


def coordinate_descent(start, eta, threshold, max_rounds):
    """Algorithm A: update w1, then w2, then b, each using the partial at the newest point."""
    params = list(start)
    c = new_counter()
    z, a, loss = forward(params, c)
    history = [loss]
    rounds = 0
    while loss > threshold and rounds < max_rounds:
        for j in range(3):
            if j > 0:
                z, a, loss = forward(params, c)
            partial = upstream(a) * FEATURES[j]
            c["partials"] += 1
            params[j] -= eta * partial
            c["updates"] += 1
        z, a, loss = forward(params, c)
        history.append(loss)
        rounds += 1
    return {"params": params, "z": z, "a": a, "loss": loss, "rounds": rounds,
            "history": history, "counts": c}


ALGORITHMS = (("A coordinate", coordinate_descent), ("B gradient", gradient_descent))


def median_time_us(fn, start, cfg, repeats=TIMING_REPEATS):
    samples = []
    for _ in range(repeats):
        t0 = time.perf_counter()
        fn(start, cfg["eta"], cfg["threshold"], cfg["max_rounds"])
        samples.append(time.perf_counter() - t0)
    return 1e6 * statistics.median(samples)


def run_table(cfg, title, timing=True):
    print(title)
    print(f"eta={cfg['eta']}  stop when L <= {cfg['threshold']:g}  or after {cfg['max_rounds']} rounds")
    print("start       algorithm     rounds  final_L      final_a   updates  forward  partials  full_grads")
    results = {}
    for start_name, start in STARTS.items():
        for alg_name, fn in ALGORITHMS:
            r = fn(start, cfg["eta"], cfg["threshold"], cfg["max_rounds"])
            c = r["counts"]
            results[(start_name, alg_name)] = r
            print(f"{start_name:<11} {alg_name:<12} {r['rounds']:>7}  {r['loss']:.6e}  {r['a']:.6f}"
                  f"  {c['updates']:>7}  {c['forward']:>7}  {c['partials']:>8}  {c['full_gradients']:>10}")
    if timing:
        print(f"median wall-clock time per complete run, microseconds ({TIMING_REPEATS} repeats; machine-dependent)")
        for start_name, start in STARTS.items():
            row = [f"{start_name:<11}"]
            for alg_name, fn in ALGORITHMS:
                row.append(f"{alg_name}={median_time_us(fn, start, cfg):8.1f}")
            print("  ".join(row))
    print()
    return results


def self_checks(primary, target):
    ok = True
    for (start_name, alg_name), r in list(primary.items()) + list(target.items()):
        c = r["counts"]
        expected_forward = 1 + (3 if alg_name.startswith("A") else 1) * r["rounds"]
        ok &= c["forward"] == expected_forward
        ok &= c["updates"] == 3 * r["rounds"]
        ok &= all(later <= earlier for earlier, later in zip(r["history"], r["history"][1:]))
    cont = primary[("continuity", "B gradient")]
    ok &= abs(cont["history"][0] - 0.193852070642) < 1e-11
    section_11_losses = (0.193852, 0.113974, 0.074905, 0.054109, 0.041734, 0.033688)
    ok &= all(abs(cont["history"][k] - section_11_losses[k]) < 5e-7 for k in range(6))
    return ok


def make_figure(primary):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    BG, INK, ACCENT, WARN, GRID = "#F7F5F0", "#2C3E50", "#1F5D51", "#8B6914", "#D5D0C8"
    root = Path(__file__).resolve().parents[1]
    out = root / "outputs" / "ch4_fig11_coord_vs_grad_loss_curves.png"
    out.parent.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(2, 2, figsize=(11.0, 7.6))
    for col, start_name in enumerate(("continuity", "saturated")):
        A = primary[(start_name, "A coordinate")]
        B = primary[(start_name, "B gradient")]
        for row in range(2):
            ax = axes[row][col]
            ax.set_facecolor(BG)
            for spine in ax.spines.values():
                spine.set_color(INK)
            ax.tick_params(colors=INK, labelsize=9)
            if row == 0:
                xa = range(len(A["history"]))
                xb = range(len(B["history"]))
                ax.set_xlabel("rounds (A: sweeps over w1, w2, b; B: iterations)", color=INK)
            else:
                xa = [1 + 3 * k for k in range(len(A["history"]))]
                xb = [1 + k for k in range(len(B["history"]))]
                ax.set_xlabel("cumulative forward evaluations (cost axis)", color=INK)
            ax.plot(list(xa), A["history"], color=WARN, lw=2.2, marker="o", ms=3,
                    label=f"A coordinate descent ({A['rounds']} sweeps)")
            ax.plot(list(xb), B["history"], color=ACCENT, lw=2.2, ls="--", marker="s", ms=3,
                    label=f"B gradient descent ({B['rounds']} iterations)")
            ax.axhline(PRIMARY["threshold"], color=INK, lw=1.0, ls=":", label="stop threshold L = 0.01")
            ax.set_yscale("log")
            ax.set_ylabel("loss L (log scale)", color=INK)
            ax.grid(True, color=GRID, lw=0.6)
            ax.legend(fontsize=8, loc="upper right" if start_name == "continuity" else "lower left")
        z0 = sum(p * f for p, f in zip(STARTS[start_name], FEATURES))
        axes[0][col].set_title(f"{start_name} start (z0 = {z0:.2f}) — loss per round", color=INK, fontsize=10)
        axes[1][col].set_title(f"{start_name} start — loss per forward evaluation", color=INK, fontsize=10)
    fig.suptitle("Figure 4.11 (PROVISIONAL educational demonstration): coordinate vs gradient descent, "
                 "eta = 1.0, identical objective and stopping rule", color=INK, fontsize=10.5)
    fig.patch.set_facecolor(BG)
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(out, dpi=180, facecolor=fig.get_facecolor(), metadata={"Software": None})
    plt.close(fig)
    print("wrote", out.relative_to(root))


def main():
    print("PROVISIONAL EDUCATIONAL DEMONSTRATION — Chapter Four WD V11 (not a sealed Track-A experiment)")
    print("objective L = (sigmoid(w1*0.6 + w2*0.8 + b) - 1)^2 ; same objective, same stopping rule for A and B")
    print()
    primary = run_table(PRIMARY, "EXPERIMENT 1 — primary comparison")
    target = run_table(TARGET_0995, "EXPERIMENT 2 — reach the inverse-problem target a >= 0.995 (L <= 2.5e-5)")

    print("EXPERIMENT 3 — learning-rate sensitivity (rounds to L <= 0.01; max 1000)")
    print("eta    " + "  ".join(f"{s:>21}" for s in STARTS))
    for eta in ETA_SENSITIVITY:
        cfg = {"eta": eta, "threshold": 0.01, "max_rounds": 1000}
        cells = []
        for start in STARTS.values():
            ra = coordinate_descent(start, **cfg)["rounds"]
            rb = gradient_descent(start, **cfg)["rounds"]
            cells.append(f"A={ra:>4} / B={rb:>4}")
        print(f"{eta:<5}  " + "  ".join(f"{cell:>21}" for cell in cells))
    print()

    print("FINAL PARAMETERS, continuity start, Experiment 1 (different points, similar loss)")
    for alg_name, _ in ALGORITHMS:
        r = primary[("continuity", alg_name)]
        p = r["params"]
        print(f"{alg_name:<12} w1={p[0]:.6f} w2={p[1]:.6f} b={p[2]:.6f} z={r['z']:.6f}")
    print()

    start = STARTS["continuity"]
    z_star = math.log(0.995 / 0.005)
    norm2 = sum(f * f for f in FEATURES)
    t_star = (z_star - sum(p * f for p, f in zip(start, FEATURES))) / norm2
    nearest = [p + t_star * f for p, f in zip(start, FEATURES)]
    print("FINAL PARAMETERS, continuity start, Experiment 2, versus the exact solution nearest the start")
    print(f"{'nearest exact':<12} w1={nearest[0]:.6f} w2={nearest[1]:.6f} b={nearest[2]:.6f} z={z_star:.6f}")
    for alg_name, _ in ALGORITHMS:
        r = target[("continuity", alg_name)]
        p = r["params"]
        steps = "  ".join(f"{(p[j] - start[j]) / FEATURES[j]:.6f}" for j in range(3))
        print(f"{alg_name:<12} w1={p[0]:.6f} w2={p[1]:.6f} b={p[2]:.6f} z={r['z']:.6f}"
              f"  (theta - start)_j / x_j = {steps}")
    print()

    if "--figure" in sys.argv:
        make_figure(primary)

    ok = self_checks(primary, target)
    print("SELF-CHECK (counting identities, monotone loss, L0 and Section 11 five-update losses):",
          "OK" if ok else "FAILED")
    print("STATUS: provisional educational demonstration pending Author experimental GO — not counted as sealed PASS")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
