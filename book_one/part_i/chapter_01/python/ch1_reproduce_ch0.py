#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter One continuity — reproduce Chapter Zero fruit-classification evidence.

Runs the frozen Chapter Zero experiment script as a subprocess and checks that
printed accuracies remain:
  rules 95%, NN test 60%, NN train 100%.

Does NOT modify Chapter Zero source or frozen results semantics.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CH0 = ROOT.parent / "chapter_0A" / "python" / "ch0_rules_vs_learning.py"


def main() -> None:
    assert CH0.exists(), f"Missing frozen Chapter Zero script: {CH0}"
    proc = subprocess.run(
        [sys.executable, str(CH0)],
        cwd=str(CH0.parent),
        capture_output=True,
        text=True,
        check=True,
    )
    out = proc.stdout
    print(out, end="")
    # Parse percentage lines from Chapter Zero printer
    rules = re.search(r"Traditional rules accuracy on test set:\s*([0-9.]+)%", out)
    nn_test = re.search(r"Tiny neural network accuracy on test set:\s*([0-9.]+)%", out)
    nn_train = re.search(r"Tiny neural network accuracy on train set:\s*([0-9.]+)%", out)
    assert rules and nn_test and nn_train, out
    assert abs(float(rules.group(1)) - 95.0) < 1e-6
    assert abs(float(nn_test.group(1)) - 60.0) < 1e-6
    assert abs(float(nn_train.group(1)) - 100.0) < 1e-6
    print("Chapter One continuity check: frozen Chapter Zero scores reproduced.")


if __name__ == "__main__":
    main()
