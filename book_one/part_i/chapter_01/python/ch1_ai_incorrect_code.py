#!/usr/bin/env python3
# AI Science Manual — Educational Companion
# Book One · Part I
# Copyright (c) 2026 LCC Research Lab LLC
# Author and Scientific Director: Joseph Fox
# https://lccresearchlab.com
# SPDX-License-Identifier: MIT

"""Chapter One — syntactically valid but scientifically incorrect AI code.

Example A — wrong ordinary mean (divides by n-1):
  values [0.6, 0.8, 0.7]
  incorrect = 2.1 / 2 = 1.05
  correct   = 2.1 / 3 = 0.70

Example B — wrong fruit rule threshold (uses >= 0.50 instead of > 0.60):
  weight_kg=0.24, redness=0.55
  incorrect AI rule -> 1
  Chapter Zero educational rule -> 0
"""

from __future__ import annotations


def mean_incorrect_ai(values: list[float]) -> float:
    return sum(values) / (len(values) - 1)


def mean_corrected(values: list[float]) -> float:
    return sum(values) / len(values)


def rule_incorrect_ai(weight_kg: float, redness: float) -> int:
    return 1 if (0.15 <= weight_kg <= 0.30 and redness >= 0.50) else 0


def rule_chapter_zero(weight_kg: float, redness: float) -> int:
    return 1 if (0.15 <= weight_kg <= 0.30 and redness > 0.60) else 0


def main() -> None:
    values = [0.6, 0.8, 0.7]
    wrong_mean = mean_incorrect_ai(values)
    right_mean = mean_corrected(values)
    print("values =", values)
    print("incorrect AI mean =", wrong_mean)
    print("corrected mean =", right_mean)
    assert abs(wrong_mean - 1.05) < 1e-12
    assert abs(right_mean - 0.7) < 1e-12

    w, r = 0.24, 0.55
    wrong_rule = rule_incorrect_ai(w, r)
    right_rule = rule_chapter_zero(w, r)
    print("sample weight_kg, redness =", w, r)
    print("incorrect AI rule =", wrong_rule)
    print("Chapter Zero rule =", right_rule)
    assert wrong_rule == 1
    assert right_rule == 0
    print("Verification: both AI mistakes caught by hand calculation / known rule.")


if __name__ == "__main__":
    main()
