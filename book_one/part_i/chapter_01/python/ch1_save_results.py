#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter One — JSON save/load of a calculated experimental mean.

The mean is computed from values (not typed as a magic constant).
Both the primary and changed-input experiments perform:
  calculate -> save JSON -> reload JSON -> assert -> print
"""

from __future__ import annotations

import json
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent / "ch1_demo_results.json"
OUT_CHANGED = Path(__file__).resolve().parent / "ch1_demo_results_changed.json"


def save_reload_verify(values: list[float], expected: float, path: Path) -> float:
    mean = sum(values) / len(values)
    results = {
        "chapter": 1,
        "example": "redness_mean",
        "values": values,
        "mean": mean,
    }
    path.write_text(
        json.dumps(results, indent=2) + "\n",
        encoding="utf-8",
    )
    loaded = json.loads(path.read_text(encoding="utf-8"))
    assert math.isclose(loaded["mean"], expected)
    assert loaded["values"] == values
    print("Wrote", path.name)
    print(path.read_text(encoding="utf-8"), end="")
    print("Verified loaded mean:", loaded["mean"])
    return loaded["mean"]


def main() -> None:
    values = [0.6, 0.8, 0.7]
    mean = save_reload_verify(values, 0.7, OUT)
    assert math.isclose(mean, 0.7)

    values2 = [0.5, 0.5, 1.0]
    expected2 = 2.0 / 3.0
    mean2 = save_reload_verify(values2, expected2, OUT_CHANGED)
    assert math.isclose(mean2, expected2)


if __name__ == "__main__":
    main()
