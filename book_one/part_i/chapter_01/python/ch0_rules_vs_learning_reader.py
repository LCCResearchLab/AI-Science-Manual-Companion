#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

# Authors: Lisik · Cursik · Chatik
# Project: From Document to Evidence
"""Chapter Zero reader experiment: traditional rules versus a tiny neural network.

This program performs the same Chapter Zero experiment: the same data
generation, seeds, network size, training steps and printed scores.
It writes its results file to the location chosen with --out-path.
If no path is given, it writes ch0_reader_results.json in the current folder.
It refuses to write inside a path that contains a folder named frozen.

Expected default-seed results:
  rule test accuracy = 0.95
  NN test accuracy   = 0.60
  NN train accuracy  = 1.00

Run from the companion folder book_one/part_i/chapter_01/python/:
  python3 ch0_rules_vs_learning_reader.py --out-path /tmp/ch0_reader_results.json
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

HIDDEN = 6
EPOCHS = 600
LR = 0.4
SEED_DATA = 7
SEED_NN = 3


def make_dataset(seed: int = SEED_DATA):
    """Build train/test sets.

    Label-generation method for the independent test set
    ----------------------------------------------------
    A test example is labeled apple-like (1) if and only if:
        0.15 <= weight_kg <= 0.32  AND  redness >= 0.58
    otherwise label 0.

    The human-written rule below is similar but not identical
    (weight upper bound 0.30; redness threshold > 0.60).
    Training labels use the generative process described in-code, not the test rule.
    """
    rng = random.Random(seed)
    train = []
    # Clear apple-like examples
    for _ in range(40):
        train.append((rng.uniform(0.16, 0.28), rng.uniform(0.65, 0.95), 1))
    # Clear non-apple examples
    for _ in range(40):
        train.append((rng.uniform(0.08, 0.40), rng.uniform(0.05, 0.45), 0))
    # Borderline / messy examples
    for _ in range(12):
        w = rng.uniform(0.18, 0.26)
        r = rng.uniform(0.50, 0.62)
        train.append((w, r, 1 if r >= 0.55 else 0))
    # Heavier but still apple-like by construction in training
    for _ in range(8):
        train.append((rng.uniform(0.30, 0.38), rng.uniform(0.70, 0.90), 1))
    # Independent test set — never used to write the rule or train the network
    test = []
    for _ in range(20):
        w = rng.uniform(0.10, 0.38)
        r = rng.uniform(0.10, 0.95)
        y = 1 if (0.15 <= w <= 0.32 and r >= 0.58) else 0
        test.append((w, r, y))
    rng.shuffle(train)
    return train, test


def rule_predict(weight_kg: float, redness: float) -> int:
    """Transparent human-written rule."""
    return 1 if (0.15 <= weight_kg <= 0.30 and redness > 0.60) else 0


def sigmoid(x: float) -> float:
    if x >= 0:
        z = 2.718281828459045 ** (-x)
        return 1.0 / (1.0 + z)
    z = 2.718281828459045 ** x
    return z / (1.0 + z)


def feats(weight_kg: float, redness: float):
    return [weight_kg * 3.0, redness]


def init_params(seed: int = SEED_NN):
    rng = random.Random(seed)
    W1 = [[rng.uniform(-1.0, 1.0) for _ in range(2)] for _ in range(HIDDEN)]
    b1 = [0.0] * HIDDEN
    W2 = [rng.uniform(-1.0, 1.0) for _ in range(HIDDEN)]
    b2 = 0.0
    return W1, b1, W2, b2


def clone_params(params):
    W1, b1, W2, b2 = params
    return (
        [row[:] for row in W1],
        b1[:],
        W2[:],
        b2,
    )


def params_to_json(params):
    W1, b1, W2, b2 = params
    return {
        "W1": [[round(v, 6) for v in row] for row in W1],
        "b1": [round(v, 6) for v in b1],
        "W2": [round(v, 6) for v in W2],
        "b2": round(b2, 6),
    }


def train_nn(train, epochs: int = EPOCHS, lr: float = LR, seed: int = SEED_NN):
    params = init_params(seed)
    initial = clone_params(params)
    W1, b1, W2, b2 = params
    for _ in range(epochs):
        for w, r, y in train:
            x = feats(w, r)
            h = [
                sigmoid(sum(W1[j][i] * x[i] for i in range(2)) + b1[j])
                for j in range(HIDDEN)
            ]
            o = sigmoid(sum(W2[j] * h[j] for j in range(HIDDEN)) + b2)
            do = (o - y) * o * (1.0 - o)
            for j in range(HIDDEN):
                dh = do * W2[j] * h[j] * (1.0 - h[j])
                W2[j] -= lr * do * h[j]
                b1[j] -= lr * dh
                for i in range(2):
                    W1[j][i] -= lr * dh * x[i]
            b2 -= lr * do
    final = (W1, b1, W2, b2)
    return final, initial


def nn_predict(params, weight_kg: float, redness: float):
    W1, b1, W2, b2 = params
    x = feats(weight_kg, redness)
    h = [
        sigmoid(sum(W1[j][i] * x[i] for i in range(2)) + b1[j])
        for j in range(HIDDEN)
    ]
    o = sigmoid(sum(W2[j] * h[j] for j in range(HIDDEN)) + b2)
    return (1 if o >= 0.5 else 0), o


def accuracy(preds, labels) -> float:
    return sum(p == y for p, y in zip(preds, labels)) / len(labels)


DEFAULT_RESULTS_NAME = "ch0_reader_results.json"


def default_out_path() -> Path:
    """Default results file in the current working folder."""
    return Path.cwd() / DEFAULT_RESULTS_NAME


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Chapter Zero reader experiment (same data, seeds and network)."
    )
    parser.add_argument(
        "--out-path",
        type=Path,
        default=None,
        help="Where to write the results JSON "
        f"(default: ./{DEFAULT_RESULTS_NAME}).",
    )
    return parser.parse_args(argv)


def resolve_out_path(requested: Path | None) -> Path:
    out = (requested if requested is not None else default_out_path()).expanduser()
    out = out.resolve()
    if "frozen" in out.parts:
        raise SystemExit(
            f"Refusing to write inside a frozen package: {out}\n"
            "Use --out-path with a working or temporary location."
        )
    out.parent.mkdir(parents=True, exist_ok=True)
    return out


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    OUT = resolve_out_path(args.out_path)
    train, test = make_dataset()
    params, initial = train_nn(train)
    labels = [y for _, _, y in test]
    rule_preds = [rule_predict(w, r) for w, r, _ in test]
    nn_preds = [nn_predict(params, w, r)[0] for w, r, _ in test]
    rule_acc = accuracy(rule_preds, labels)
    nn_acc = accuracy(nn_preds, labels)
    train_nn_preds = [nn_predict(params, w, r)[0] for w, r, _ in train]
    train_labels = [y for _, _, y in train]
    train_acc = accuracy(train_nn_preds, train_labels)

    results = {
        "n_train": len(train),
        "n_test": len(test),
        "training_configuration": {
            "hidden_units": HIDDEN,
            "epochs": EPOCHS,
            "learning_rate": LR,
            "seed_data": SEED_DATA,
            "seed_nn": SEED_NN,
            "activation": "sigmoid",
            "architecture": "2 -> 6 -> 1",
            "feature_scaling": "x = [weight_kg * 3.0, redness]",
            "optimizer": "SGD on full training set each epoch",
        },
        "label_generation_test": (
            "apple-like (1) iff 0.15 <= weight_kg <= 0.32 "
            "AND redness >= 0.58"
        ),
        "rule_definition": (
            "apple-like (1) iff 0.15 <= weight_kg <= 0.30 "
            "AND redness > 0.60"
        ),
        "rule_test_accuracy": round(rule_acc, 4),
        "nn_test_accuracy": round(nn_acc, 4),
        "nn_train_accuracy": round(train_acc, 4),
        "train_test_gap_pp": round((train_acc - nn_acc) * 100, 2),
        "same_independent_test_examples": True,
        "assumption_nn_must_win": False,
        "observed": (
            "NN train accuracy >> NN test accuracy on this run; "
            "rule outperformed NN on the shared test set"
        ),
        "unverified_causal_claim": (
            "Do not treat 'overfitting' as proven mechanism "
            "without further controlled analysis"
        ),
        "initial_parameters": params_to_json(initial),
        "final_parameters": params_to_json(params),
        "training_examples": [
            {
                "id": i + 1,
                "weight_kg": round(w, 6),
                "redness": round(r, 6),
                "label": y,
            }
            for i, (w, r, y) in enumerate(train)
        ],
        "test_examples": [
            {
                "id": i + 1,
                "weight_kg": round(w, 6),
                "redness": round(r, 6),
                "true_label": y,
                "rule_prediction": rule_predict(w, r),
                "nn_prediction": nn_predict(params, w, r)[0],
                "nn_score": round(nn_predict(params, w, r)[1], 4),
                "rule_correct": rule_predict(w, r) == y,
                "nn_correct": nn_predict(params, w, r)[0] == y,
            }
            for i, (w, r, y) in enumerate(test)
        ],
    }
    OUT.write_text(json.dumps(results, indent=2))
    print("Traditional rules accuracy on test set:", f"{rule_acc:.2%}")
    print("Tiny neural network accuracy on test set:", f"{nn_acc:.2%}")
    print("Tiny neural network accuracy on train set:", f"{train_acc:.2%}")
    print("Wrote", OUT)
    assert results["same_independent_test_examples"] is True
    assert abs(rule_acc - 0.95) < 1e-9, rule_acc
    assert abs(nn_acc - 0.60) < 1e-9, nn_acc
    assert abs(train_acc - 1.00) < 1e-9, train_acc


if __name__ == "__main__":
    main()
